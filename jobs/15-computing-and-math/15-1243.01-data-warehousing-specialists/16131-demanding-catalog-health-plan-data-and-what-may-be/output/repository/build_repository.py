#!/usr/bin/env python3
"""
Build or update the BDW metadata repository (Exhibit D, section D.4).

    python build_repository.py RELEASE_FOLDER [--db FILE] [--review FILE]

Reads every release found in RELEASE_FOLDER and writes one SQLite file. Releases already in
the SQLite file that are not in the folder are kept. Running it again on the same files gives
the same file, byte for byte. Nothing the release files say is typed in here; the judgements
people made (decisions, class rules, proposed definitions) are in review_decisions.xlsx.
See README.md.  Needs Python 3.10+, pandas and openpyxl.
"""
import argparse
import base64
import fnmatch
import hashlib
import json
import os
import re
import shutil
import sqlite3
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
import zlib
from pathlib import Path

import pandas as pd

REL = re.compile(r"(\d\d\.\d\d)")


class BuildError(Exception):
    """A problem that stops the load. The existing repository is left as it was."""


# ======================================================================================
# 1. SQL reader: enough of PostgreSQL to follow a column from a view or a load to its source
# ======================================================================================
TOKEN = re.compile(r"""
    (?P<ws>\s+|--[^\n]*|/\*.*?\*/)
  | (?P<str>'(?:[^']|'')*')
  | (?P<num>\d+(?:\.\d+)?)
  | (?P<id>"[^"]+"|[A-Za-z_][A-Za-z_0-9]*)
  | (?P<op>::|\|\||<=|>=|<>|!=|:=|[-+*/%<>=~(),.;\[\]!:|&@#?^$])
""", re.S | re.X)

KEYWORDS = set("""select distinct on from where group by having order limit union all as and or not in is null
 case when then else end between like ilike interval left right full inner outer cross join lateral using
 with insert into update set exists asc desc filter over partition true false current_date nulls first last
 values conflict do except intersect rows range unbounded preceding following current row both leading trailing
 for extract cast within""".split())
CONSTANT_WORDS = {"current_date", "true", "false", "null"}


class Tok:
    __slots__ = ("kind", "text")

    def __init__(self, kind, text):
        self.kind, self.text = kind, text

    @property
    def low(self):
        return self.text.lower() if self.kind == "id" else self.text


def tokenize(sql):
    out, pos = [], 0
    while pos < len(sql):
        m = TOKEN.match(sql, pos)
        if not m:
            raise BuildError(f"SQL not understood near: {sql[pos:pos + 60]!r}")
        pos = m.end()
        if m.lastgroup != "ws":
            out.append(Tok(m.lastgroup, m.group()))
    return out


def text_of(tokens):
    s = " ".join(t.text for t in tokens)
    s = re.sub(r"\s*\.\s*", ".", s)
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"\s+([),])", r"\1", s)
    s = re.sub(r"\s*::\s*", "::", s)
    return re.sub(r"\b(?!AND\b|OR\b|IN\b|WHEN\b|THEN\b|ELSE\b|WHERE\b|FILTER\b|OVER\b|AS\b|ON\b|NOT\b|BY\b|INTERVAL\b)"
                  r"([A-Za-z_]\w*) \(", r"\1(", s, flags=re.I)


def matching(tokens, i):
    """Index of the bracket that closes the one at i."""
    depth = 0
    for j in range(i, len(tokens)):
        if tokens[j].text == "(":
            depth += 1
        elif tokens[j].text == ")":
            depth -= 1
            if depth == 0:
                return j
    raise BuildError("unbalanced brackets in SQL")


def split_top(tokens, sep):
    parts, cur, depth = [], [], 0
    for t in tokens:
        depth += (t.text == "(") - (t.text == ")")
        if depth == 0 and t.text == sep:
            parts.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur:
        parts.append(cur)
    return parts


class FromItem:
    def __init__(self, alias, table=None, query=None, on=None):
        self.alias, self.table, self.query, self.on = alias, table, query, on or []


class Select:
    def __init__(self):
        self.items, self.sources = [], []           # items: (name, tokens)
        self.clauses = {}                           # where / having / group / order / limit / distinct on


class Query:
    def __init__(self, branches, ctes):
        self.branches, self.ctes = branches, ctes


def parse_query(tokens):
    ctes, i = {}, 0
    if tokens and tokens[0].low == "with":
        i = 1
        while True:
            name = tokens[i].low
            if tokens[i + 1].low != "as":
                raise BuildError("WITH clause not understood")
            j = matching(tokens, i + 2)
            ctes[name] = parse_query(tokens[i + 3:j])
            i = j + 1
            if i < len(tokens) and tokens[i].text == ",":
                i += 1
                continue
            break
    branches, cur, depth = [], [], 0
    k = i
    while k < len(tokens):
        t = tokens[k]
        depth += (t.text == "(") - (t.text == ")")
        if depth == 0 and t.low in ("union", "except", "intersect"):
            branches.append(cur)
            cur = []
            if tokens[k + 1].low == "all":
                k += 1
        else:
            cur.append(t)
        k += 1
    branches.append(cur)
    return Query([parse_select(b) for b in branches], ctes)


def parse_select(tokens):
    if not tokens or tokens[0].low != "select":
        raise BuildError("expected SELECT, found: " + text_of(tokens[:8]))
    marks, depth = [(0, "select")], 0
    for i, t in enumerate(tokens):
        depth += (t.text == "(") - (t.text == ")")
        if depth or i == 0 or t.kind != "id":
            continue
        if t.low == "from" and tokens[i - 1].low == "distinct" and tokens[i - 2].low in ("is", "not"):
            continue                                    # IS [NOT] DISTINCT FROM
        if t.low in ("from", "where", "having", "limit"):
            marks.append((i, t.low))
        elif t.low in ("group", "order") and tokens[i + 1].low == "by":
            marks.append((i, t.low))
    marks.append((len(tokens), "end"))
    sel, parts = Select(), {}
    for (a, name), (b, _) in zip(marks, marks[1:]):
        parts[name] = tokens[a + (2 if name in ("group", "order") else 1):b]
    items = parts["select"]
    if items and items[0].low == "distinct":
        if len(items) > 1 and items[1].low == "on":
            j = matching(items, 2)
            sel.clauses["distinct on"] = items[3:j]
            items = items[j + 1:]
        else:
            sel.clauses["distinct"] = []
            items = items[1:]
    for it in split_top(items, ","):
        sel.items.append(split_alias(it))
    for name in ("where", "group", "having", "order", "limit"):
        if name in parts:
            sel.clauses[name] = parts[name]
    sel.sources = parse_from(parts.get("from", []))
    return sel


def split_alias(tok):
    if len(tok) >= 3 and tok[-2].low == "as" and tok[-1].kind == "id":
        return tok[-1].low, tok[:-2]
    if len(tok) >= 2 and tok[-1].kind == "id" and tok[-1].low not in KEYWORDS \
            and (tok[-2].kind in ("str", "num") or tok[-2].text == ")" or
                 (tok[-2].kind == "id" and (tok[-2].low == "end" or tok[-2].low not in KEYWORDS))):
        return tok[-1].low, tok[:-1]
    if tok[-1].kind == "id":
        return tok[-1].low, tok
    return (tok[-1].text if tok[-1].text == "*" else ""), tok


def parse_from(tokens):
    out, i, n = [], 0, len(tokens)
    while i < n:
        if tokens[i].text == "," or tokens[i].low in ("join", "inner", "outer", "cross", "full", "left", "right"):
            i += 1
            continue
        if tokens[i].low == "lateral":
            i += 1
        if tokens[i].text == "(":
            j = matching(tokens, i)
            item = FromItem(None, query=parse_query(tokens[i + 1:j]))
            i = j + 1
        else:
            name = tokens[i].low
            i += 1
            while i < n and tokens[i].text == ".":
                name += "." + tokens[i + 1].low
                i += 2
            item = FromItem(name.split(".")[-1], table=name)
        if i < n and tokens[i].low == "as":
            i += 1
        if i < n and tokens[i].kind == "id" and tokens[i].low not in KEYWORDS:
            item.alias = tokens[i].low
            i += 1
        if i < n and tokens[i].low == "using":
            j = matching(tokens, i + 1)
            item.on = tokens[i + 2:j]
            i = j + 1
        elif i < n and tokens[i].low == "on":
            i += 1
            start, depth = i, 0
            while i < n:
                depth += (tokens[i].text == "(") - (tokens[i].text == ")")
                if depth == 0 and (tokens[i].text == "," or tokens[i].low in ("join", "inner", "cross", "full") or
                                   (tokens[i].low in ("left", "right") and tokens[i + 1].low in ("join", "outer"))):
                    break
                i += 1
            item.on = tokens[start:i]
        out.append(item)
    return out


class Src:
    """One column that another column is made from."""
    __slots__ = ("table", "column", "role", "chain")

    def __init__(self, table, column, role, chain=()):
        self.table, self.column, self.role, self.chain = table, column, role, tuple(chain)


class Scope:
    def __init__(self, reader, select, ctes, parent=None):
        self.reader, self.select, self.ctes, self.parent = reader, select, ctes, parent
        self.alias = {s.alias: s for s in select.sources}

    def find(self, alias):
        s = self
        while s:
            if alias in s.alias:
                return s, s.alias[alias]
            s = s.parent
        return None, None

    def columns_of(self, item):
        if item.query:
            return self.reader.output_names(item.query, self.ctes, self)
        if item.table in self.ctes:
            return self.reader.output_names(self.ctes[item.table], self.ctes, None)
        return self.reader.table_columns(item.table)

    def item_column(self, item, col):
        """Sources of item.col, plus the text of any inner definition."""
        q = item.query or self.ctes.get(item.table)
        if q is None:
            if col not in self.reader.table_columns(item.table):
                self.reader.problems.append(f"{item.table}.{col} is used in {self.reader.program} "
                                            f"but is not in the catalog")
            srcs, notes = [Src(item.table, col, "value")], []
        else:
            parent = self if item.query else None
            srcs, notes = self.reader.output_column(q, col, self.ctes, parent)
            notes = [f"{item.alias}.{col} = {n}" if k == 0 else n for k, n in enumerate(notes)]
        # A value read from a reference table says the same thing as the code used to look it up.
        if item.on and srcs and all(self.reader.is_lookup(s.table) for s in srcs if s.table):
            for a, c in self.reader.column_refs(item.on, self):
                owner, other = self.find(a)
                if other is not None and other is not item:
                    more, _ = owner.item_column(other, c)
                    srcs = srcs + [Src(s.table, s.column, "lookup key", s.chain) for s in more]
        return srcs, notes


class SqlReader:
    """Reads one release's script. Needs that release's catalog to expand '*'."""

    def __init__(self, catalog, is_lookup):
        self.catalog, self.is_lookup = catalog, is_lookup      # {'schema.table': [columns]}
        self.programs, self.steps, self.rules, self.problems = {}, [], [], []
        self.program, self.params, self.masks = None, set(), {}

    def table_columns(self, table):
        if table not in self.catalog:
            self.problems.append(f"{table} is used in {self.program} but is not in the catalog")
            return []
        return self.catalog[table]

    # ---- expressions -----------------------------------------------------------------
    def column_refs(self, tokens, scope):
        """(alias, column) pairs used directly in an expression; nested SELECTs are left out."""
        refs, i = [], 0
        while i < len(tokens):
            t = tokens[i]
            if t.text == "(" and i + 1 < len(tokens) and tokens[i + 1].low == "select":
                i = matching(tokens, i) + 1
                continue
            if t.kind == "id" and (i == 0 or tokens[i - 1].text != "::"):
                nxt = tokens[i + 1].text if i + 1 < len(tokens) else ""
                if nxt == "." and i + 2 < len(tokens):
                    if not (i + 3 < len(tokens) and tokens[i + 3].text == "("):
                        refs.append((t.low, tokens[i + 2].low))
                    i += 3
                    continue
                before = tokens[i - 1].low if i else ""
                typed = before == "as" or (i + 1 < len(tokens) and tokens[i + 1].kind == "str") or \
                    (before == "(" and i > 1 and tokens[i - 2].low == "extract")        # a type or a date part, not a column
                if nxt != "(" and not typed and t.low not in KEYWORDS and t.low not in self.params:
                    s, hit = scope, None
                    while s and not hit:
                        hit = next((a for a, it in s.alias.items() if t.low in s.columns_of(it)), None)
                        s = s.parent
                    if hit:
                        refs.append((hit, t.low))
                    else:
                        self.problems.append(f"'{t.low}' in {self.program} could not be traced to a column")
            i += 1
        return refs

    def expression(self, tokens, scope):
        """Everything an expression is made from, with the text of each inner step."""
        srcs, notes = [], []
        for a, c in self.column_refs(tokens, scope):
            owner, item = scope.find(a)
            if item is None:
                self.problems.append(f"alias '{a}' in {self.program} not found")
                continue
            s, n = owner.item_column(item, c)
            srcs += s
            notes += [x for x in n if x not in notes]
        i = 0
        while i < len(tokens):
            if tokens[i].text == "(" and i + 1 < len(tokens) and tokens[i + 1].low == "select":
                j = matching(tokens, i)
                q = parse_query(tokens[i + 1:j])
                s, n = self.output_column(q, None, scope.ctes, scope)
                srcs += s
                i = j
            elif tokens[i].low == "count" and [t.text for t in tokens[i + 1:i + 4]] == ["(", "*", ")"]:
                base = self.row_source(scope)
                if base:
                    srcs.append(Src(base, "*", "rows counted"))
            i += 1
        shape = self.shape(tokens, scope)
        return [Src(s.table, s.column, s.role, s.chain + (shape,)) for s in srcs], notes

    def shape(self, tokens, scope):
        """The expression with column names blanked, so a rename alone does not look like a new recipe."""
        out, i = [], 0
        while i < len(tokens):
            t = tokens[i]
            if t.kind == "id" and i + 2 < len(tokens) and tokens[i + 1].text == "." and t.low in scope_names(scope):
                out.append("#")
                i += 3
                continue
            if t.kind == "id" and t.low not in KEYWORDS and (i + 1 >= len(tokens) or tokens[i + 1].text != "(") \
                    and t.low not in self.params:
                out.append("#")
            else:
                out.append(t.text if t.kind in ("str", "num") else t.text.lower())
            i += 1
        s = " ".join(out)
        return "copy" if s == "#" else s

    def row_source(self, scope):
        s = scope.select.sources[0] if scope.select.sources else None
        while s is not None:
            q = s.query or scope.ctes.get(s.table)
            if q is None:
                return s.table
            s = q.branches[0].sources[0] if q.branches[0].sources else None
        return None

    # ---- queries ---------------------------------------------------------------------
    def expand(self, select, ctes, parent):
        scope, out = Scope(self, select, ctes, parent), []
        for name, tok in select.items:
            if name == "*":
                who = [tok[0].low] if len(tok) == 3 else list(scope.alias)
                for a in who:
                    item = scope.alias[a]
                    for c in scope.columns_of(item):
                        out.append((c, [Tok("id", a), Tok("op", "."), Tok("id", c)]))
            else:
                out.append((name, tok))
        return scope, out

    def output_names(self, q, ctes, parent):
        return [n for n, _ in self.expand(q.branches[0], {**ctes, **q.ctes}, parent)[1]]

    def output_column(self, q, col, ctes, parent):
        ctes, srcs, notes = {**ctes, **q.ctes}, [], []
        names = self.output_names(q, ctes, parent)
        pos = 0 if col is None else (names.index(col) if col in names else None)
        if pos is None:
            self.problems.append(f"column {col} not found in an inner query of {self.program}")
            return [], []
        for b in q.branches:
            scope, items = self.expand(b, ctes, parent)
            s, n = self.expression(items[pos][1], scope)
            srcs += s
            notes += [text_of(items[pos][1])] + n
            if parent and "where" in b.clauses and all(self.is_lookup(x.table) for x in s if x.table):
                for a, c in self.column_refs(b.clauses["where"], scope):
                    owner, item = scope.find(a)
                    if owner is not scope and item is not None:
                        more, _ = owner.item_column(item, c)
                        srcs += [Src(x.table, x.column, "lookup key", x.chain) for x in more]
        return srcs, notes

    # ---- statements ------------------------------------------------------------------
    def load_query(self, target, columns, q):
        for bno, b in enumerate(q.branches, 1):
            scope, items = self.expand(b, q.ctes, None)
            if len(items) != len(columns):
                raise BuildError(f"{self.program}: {len(items)} values for {len(columns)} columns of {target}")
            for pos, (name, tok) in zip(range(len(items)), items):
                srcs, notes = self.expression(tok, scope)
                self.add_step(target, columns[pos], bno, text_of(tok), name, notes, srcs,
                              self.shape(tok, scope), self.row_source(scope))
            self.row_rules(target, bno, "main", b)
        for name, c in q.ctes.items():
            for b in c.branches:
                self.row_rules(target, 0, name, b)

    def row_rules(self, target, branch, part, select):
        for kind, tok in select.clauses.items():
            if kind in ("where", "having", "distinct on", "order", "limit"):
                self.rules.append(dict(target=target, program=self.program, branch=branch, query_part=part,
                                       rule_type=kind, rule_text=text_of(tok)))
        for s in select.sources:
            if s.query:
                for b in s.query.branches:
                    self.row_rules(target, branch, f"{part}/{s.alias}", b)

    def add_step(self, target, column, branch, expr, out_name, notes, srcs, shape, rows_from):
        if notes:
            expr += "; where " + "; ".join(dict.fromkeys(notes))
        base = dict(program=self.program, branch=branch, target=target, column=column, how=expr, shape=shape,
                    rows_from=rows_from or "", output_name=out_name)
        seen = set()
        for s in srcs:
            key = (s.table, s.column, s.role, s.chain)
            if key not in seen:
                seen.add(key)
                self.steps.append({**base, "source": s.table, "source_column": s.column, "role": s.role,
                                   "chain": " > ".join(s.chain)})
        if not srcs:
            self.steps.append({**base, "source": "", "source_column": "", "role": "constant", "chain": shape})

    def read(self, script):
        """Split the script into CREATE statements and follow each one."""
        heads = list(re.finditer(r"CREATE\s+(?:OR\s+REPLACE\s+)?(?:MATERIALIZED\s+)?(VIEW|PROCEDURE|FUNCTION)\s+([\w.]+)\s*(\(([^)]*)\))?",
                                 script, re.I))
        for k, m in enumerate(heads):
            kind, name = m.group(1).upper(), m.group(2).lower()
            end = heads[k + 1].start() if k + 1 < len(heads) else len(script)
            body, before = script[m.end():end], script[heads[k - 1].end() if k else 0:m.start()]
            self.program = name
            self.params = {p.split()[0].lower() for p in (m.group(4) or "").split(",") if p.strip()}
            log = []
            for ln in reversed(before.splitlines()):
                if ln.strip() and not ln.startswith("--"):
                    break
                if re.match(r"--\s+[^\s-]", ln):
                    log.insert(0, ln[2:].strip())
            if kind == "VIEW":
                toks = until_semicolon(body)
                sql = text_of(toks)
                try:
                    if toks[0].low != "as":
                        raise BuildError("view not understood")
                    q = parse_query(toks[1:])
                    cols = [p.strip().lower() for p in (m.group(4) or "").split(",") if p.strip()] or self.output_names(q, {}, None)
                    cat = self.table_columns(name)
                    if cat and cols != cat:
                        self.problems.append(f"{name}: columns in the script do not match the catalog")
                    self.load_query(name, cols, q)
                except (BuildError, IndexError, StopIteration) as e:
                    self.problems.append(f"{name} was not read ({e}); its columns have no lineage in this load")
            else:
                d = re.search(r"AS\s+(\$\w*\$)(.*?)\1", body, re.S | re.I)
                sql = d.group(2) if d else ""
                if not d:
                    self.problems.append(f"{name}: program body not found")
                elif kind == "PROCEDURE":
                    head = re.match(r"(.*?)\bBEGIN\b", sql, re.S | re.I)
                    self.params |= {v.lower() for v in re.findall(r"^\s*(\w+)\s+\w", head.group(1) if head else "", re.M)}
                    inner = re.sub(r"\bEND\s*;\s*$", "", sql[head.end() if head else 0:], flags=re.I)
                    for st in split_top(tokenize(inner), ";"):
                        try:
                            self.statement(st)
                        except (BuildError, IndexError, StopIteration) as e:
                            self.problems.append(f"{name}: a statement was not read ({e}); what it loads has no lineage here")
                else:
                    for r, e in re.findall(r"WHEN\s+'(\w+)'\s+THEN\s+(.+)", sql):
                        self.masks[r.upper()] = e.strip()
            self.programs[name] = dict(kind=kind, sql=canonical(sql), log="\n".join(log))

    def statement(self, st):
        if not st:
            return
        # Drop IF ... THEN, ELSE, LOOP in front of the statement that does the work
        while st and st[0].low not in ("with", "insert", "update", "merge"):
            k = next((i for i, t in enumerate(st) if t.low in ("then", "else", "loop", "begin")), None)
            if k is None:
                return                                    # TRUNCATE, DELETE, ANALYZE and the like move no columns
            st = st[k + 1:]
        if not st:
            return
        if st[0].low == "update":
            return self.update(st)
        i, depth = 0, 0
        while i < len(st):
            depth += (st[i].text == "(") - (st[i].text == ")")
            if depth == 0 and st[i].low == "insert":
                break
            i += 1
        if i == len(st):
            raise BuildError(f"{self.program}: statement not understood: {text_of(st[:12])}")
        target, j = st[i + 2].low + "." + st[i + 4].low, i + 5
        close = matching(st, j)
        columns = [p[0].low for p in split_top(st[j + 1:close], ",")]
        for c in columns:
            if c not in self.table_columns(target):
                self.problems.append(f"{self.program} loads {target}.{c}, which is not in the catalog")
        rest, depth = [], 0
        for k in range(close + 1, len(st)):
            depth += (st[k].text == "(") - (st[k].text == ")")
            if depth == 0 and st[k].low == "on" and k + 1 < len(st) and st[k + 1].low == "conflict":
                break
            rest.append(st[k])
        self.load_query(target, columns, parse_query(st[:i] + rest))

    def update(self, st):
        target = st[1].low + "." + st[3].low
        k = next(i for i, t in enumerate(st) if t.low == "set")
        alias = st[k - 1].low
        f = next((i for i, t in enumerate(st) if t.low == "from" and i > k), len(st))
        w = next((i for i, t in enumerate(st) if t.low == "where" and i > k), len(st))
        sel = Select()
        sel.sources = [FromItem(alias, table=target)] + parse_from(st[f + 1:w])
        if w < len(st):
            sel.clauses["where"] = st[w + 1:]
        scope = Scope(self, sel, {}, None)
        for a in split_top(st[k + 1:f], ","):
            srcs, notes = self.expression(a[2:], scope)
            self.add_step(target, a[0].low, 1, text_of(a[2:]), a[0].low, notes, srcs, self.shape(a[2:], scope), "")
        self.row_rules(target, 1, "update", sel)


def until_semicolon(text):
    out, pos = [], 0
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m:
            raise BuildError(f"SQL not understood near: {text[pos:pos + 60]!r}")
        if m.group() == ";":
            break
        pos = m.end()
        if m.lastgroup != "ws":
            out.append(Tok(m.lastgroup, m.group()))
    return out


def scope_names(scope):
    out = set()
    while scope:
        out |= set(scope.alias)
        scope = scope.parent
    return out


def canonical(sql):
    """Program text without comments or spacing, so that only real changes show."""
    try:
        return text_of(tokenize(sql))
    except BuildError:
        return re.sub(r"\s+", " ", sql).strip()


# ======================================================================================
# 2. Readers for the other release files
# ======================================================================================
def read_csv(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8")


def find(folder, *patterns):
    hits = [p for p in sorted(Path(folder).iterdir()) if p.is_file()
            and any(fnmatch.fnmatch(p.name.lower(), x) for x in patterns)]
    return hits


def by_release(paths):
    out = {}
    for p in paths:
        m = REL.search(p.name)
        if m:
            out[m.group(1)] = p
    return out


def latest(d, rel):
    """Newest file that is not newer than this release."""
    ok = [r for r in d if r <= rel]
    return (max(ok), d[max(ok)]) if ok else (None, None)


def read_register(path):
    """Steward register: column list, approvals and notes. Headings are found, not assumed."""
    book = pd.read_excel(path, sheet_name=None, header=None, dtype=object, engine="openpyxl")

    def table(sheet, first):
        df = book[sheet]
        at = next(i for i in range(len(df)) if str(df.iat[i, 0]).strip() == first)
        heads = [str(h).strip() for h in df.iloc[at]]
        rows = []
        for i in range(at + 1, len(df)):
            vals = ["" if pd.isna(v) else (v.strftime("%Y-%m-%d") if hasattr(v, "strftime") else str(v).strip())
                    for v in df.iloc[i]]
            if any(vals):
                rows.append(dict(zip(heads, vals)))
        return rows
    cols, apps = table("Columns", "Schema"), table("Approvals", "No.")
    notes = [str(v).strip() for v in book["Notes"][0] if not pd.isna(v)]
    for r in cols:
        m = re.search(r"[1-4]", r["Class"])
        r["class_no"] = int(m.group()) if m else None
    return cols, apps, notes


def approval_columns(a):
    """'core.dim_member.pers_key; mart.broker_claim.mbr_ref' -> full names. '*' means every column."""
    out, prefix = [], ""
    txt = a["Column"]
    m = re.match(r"([\w.]+),\s*all columns", txt, re.I)
    if m:
        return [m.group(1).lower() + ".*"]
    for part in [p.strip().lower() for p in txt.split(";")]:
        if part.count(".") == 2:
            prefix = part.rsplit(".", 1)[0]
            out.append(part)
        elif part:
            out.append(prefix + "." + part)
    return out


def read_notes_pdf(path):
    """Change table in the release notes. Returns [(ticket, by, what, where)]."""
    data, blocks = path.read_bytes(), []
    for m in re.finditer(rb"<<((?:(?!>>).)*?)>>\s*stream\r?\n(.*?)endstream", data, re.S):
        raw = m.group(2).strip()
        try:
            if b"ASCII85" in m.group(1):
                raw = base64.a85decode(raw[:-2] if raw.endswith(b"~>") else raw)
            if b"Flate" in m.group(1):
                raw = zlib.decompress(raw)
        except (ValueError, zlib.error):
            continue
        text = raw.decode("cp1252", "replace")
        stack, x, y = [], 0.0, 0.0
        for t in re.finditer(r"(?m)^q$|^Q$|1 0 0 1 (\S+) (\S+) cm|BT 1 0 0 1 (\S+) (\S+) Tm(.*?)ET", text, re.S):
            if t.group() == "q":
                stack.append((x, y))
            elif t.group() == "Q":
                x, y = stack.pop() if stack else (0.0, 0.0)
            elif t.group(1):
                x, y = x + float(t.group(1)), y + float(t.group(2))
            else:
                lines = [re.sub(r"\\([()\\])", r"\1", re.sub(r"\\(\d{3})", lambda o: bytes([int(o.group(1), 8)])
                         .decode("cp1252"), s)) for s in re.findall(r"\(((?:\\.|[^\\)])*)\)\s*Tj", t.group(5))]
                blocks.append((len(blocks), round(x + float(t.group(3)), 1), round(y + float(t.group(4)), 1),
                               " ".join(s.strip() for s in lines)))
    rows, heads = [], {}
    for _, x, y, s in blocks:
        if s in ("Ticket", "By", "What changed", "Where"):
            heads[s] = x
    if len(heads) < 4:
        return []
    for _, x, y, s in blocks:
        if x == heads["Ticket"] and re.match(r"CHG-\d+", s):
            cell = {h: next((b[3] for b in blocks if b[1] == hx and abs(b[2] - y) < 0.6), "") for h, hx in heads.items()}
            rows.append((s, cell["By"], cell["What changed"], cell["Where"]))
    return rows


def read_exhibit(path):
    """Table D.7: file, recipient, standing, what the recipient may have."""
    ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    root = ET.fromstring(zipfile.ZipFile(path).read("word/document.xml"))
    for tbl in root.iter(ns + "tbl"):
        rows = [["".join(t.text or "" for t in c.iter(ns + "t")).strip() for c in r.iter(ns + "tc")]
                for r in tbl.iter(ns + "tr")]
        if rows and rows[0][:2] == ["File", "Recipient"]:
            return rows[1:]
    return []


def read_review(path):
    book = pd.read_excel(path, sheet_name=None, dtype=str, keep_default_na=False, engine="openpyxl")
    need = ["class_rules", "sud_values", "source_files", "table_stewards", "definitions", "file_rules",
            "field_decisions", "file_findings", "approval_review", "open_items"]
    for n in need:
        if n not in book:
            raise BuildError(f"{path.name} has no sheet '{n}'")
    return {n: [{k: v.strip() for k, v in r.items()} for r in book[n].to_dict("records")] for n in need}


# ======================================================================================
# 3. Repository layout
# ======================================================================================
SCHEMA = """
CREATE TABLE release(release TEXT PRIMARY KEY, environment TEXT, previous_release TEXT, note TEXT);
CREATE TABLE release_file(release TEXT, file_name TEXT, used_for TEXT, sha256 TEXT);
CREATE TABLE db_object(release TEXT, object_name TEXT, object_type TEXT, column_count INTEGER, steward TEXT, loaded_by TEXT);
CREATE TABLE db_column(release TEXT, object_name TEXT, column_name TEXT, position INTEGER, data_type TEXT, nullable TEXT);
CREATE TABLE program(release TEXT, program_name TEXT, kind TEXT, runs TEXT, change_log TEXT, sql_text TEXT);
CREATE TABLE job(release TEXT, job_id TEXT, job_name TEXT, call TEXT, enabled TEXT, schedule TEXT, last_run TEXT, last_status TEXT, rows_out TEXT);
CREATE TABLE lineage_step(release TEXT, object_name TEXT, column_name TEXT, program_name TEXT, runs TEXT, branch INTEGER, source_object TEXT, source_column TEXT, role TEXT, how_made TEXT, recipe TEXT);
CREATE TABLE lineage_origin(release TEXT, object_name TEXT, column_name TEXT, origin_object TEXT, origin_column TEXT, arrived_in TEXT, sent_by TEXT, role TEXT, path TEXT, recipe TEXT);
CREATE TABLE row_rule(release TEXT, object_name TEXT, program_name TEXT, runs TEXT, branch INTEGER, query_part TEXT, rule_type TEXT, rule_text TEXT);
CREATE TABLE definition(release TEXT, object_name TEXT, column_name TEXT, business_name TEXT, definition TEXT, steward TEXT, came_from TEXT, last_reviewed TEXT, review_flag TEXT);
CREATE TABLE column_class(release TEXT, object_name TEXT, column_name TEXT, class INTEGER, what_set_it TEXT, register_class INTEGER, holds_ssn TEXT, holds_sud TEXT, approval_no TEXT, approval_status TEXT, approved_class INTEGER, approval_for_file TEXT);
CREATE TABLE approval(release TEXT, approval_no TEXT, approval_date TEXT, column_text TEXT, file TEXT, how_made_when_approved TEXT, from_class INTEGER, to_class INTEGER, approved_by TEXT, notes TEXT);
CREATE TABLE approval_status(release TEXT, approval_no TEXT, object_name TEXT, column_name TEXT, program_finding TEXT, status TEXT, reason TEXT);
CREATE TABLE file_recipient(release TEXT, file TEXT, recipient TEXT, standing TEXT, may_have TEXT, group_filter TEXT, schedule TEXT, extract_job TEXT);
CREATE TABLE file_field(release TEXT, file TEXT, position INTEGER, field_name TEXT, source_object TEXT, source_column TEXT, mask_rule TEXT, mask_meaning TEXT, class_as_built INTEGER, class_as_sent INTEGER, decision TEXT, change_required TEXT, reason TEXT, change_for_programmers TEXT, example TEXT, decision_basis TEXT);
CREATE TABLE file_finding(release TEXT, file TEXT, finding_no TEXT, problem TEXT, change_required TEXT, change_for_programmers TEXT, covers_fields TEXT, decision_basis TEXT);
CREATE TABLE change(release TEXT, previous_release TEXT, kind TEXT, object_name TEXT, item TEXT, before TEXT, after TEXT, ticket TEXT, files_reached TEXT);
CREATE TABLE ticket(release TEXT, ticket TEXT, raised_by TEXT, what_changed TEXT, where_changed TEXT);
CREATE TABLE ref_code(release TEXT, ref_table TEXT, code_type TEXT, code_from TEXT, code_to TEXT, value TEXT, description TEXT, attributes TEXT, read_from TEXT);
CREATE TABLE column_profile(release TEXT, object_name TEXT, column_name TEXT, row_count INTEGER, blank_pct REAL, distinct_count INTEGER, pattern_1 TEXT, pattern_2 TEXT, pattern_3 TEXT);
CREATE TABLE open_item(release TEXT, item_no TEXT, question TEXT, who_settles_it TEXT, by_when TEXT, if_not_settled TEXT);
CREATE TABLE check_result(release TEXT, check_name TEXT, result TEXT, detail TEXT);
"""
VIEWS = """
CREATE VIEW v_field_lineage AS
SELECT f.release, f.file, f.position, f.field_name, f.source_object||'.'||f.source_column AS warehouse_column,
       f.mask_rule, o.arrived_in, o.origin_object||'.'||o.origin_column AS first_column, o.role, o.path
FROM file_field f JOIN lineage_origin o ON o.release=f.release AND o.object_name=f.source_object AND o.column_name=f.source_column;
CREATE VIEW v_decisions AS
SELECT release, file, decision, count(*) AS fields FROM file_field GROUP BY release, file, decision;
CREATE VIEW v_column AS
SELECT c.release, c.object_name, c.column_name, c.position, c.data_type, d.business_name, d.definition, d.steward, d.came_from,
       d.review_flag, k.class, k.what_set_it, k.approval_no, k.approval_status
FROM db_column c LEFT JOIN definition d USING(release, object_name, column_name) LEFT JOIN column_class k USING(release, object_name, column_name);
"""
TABLES = re.findall(r"CREATE TABLE (\w+)\(", SCHEMA)


def columns_in(table):
    body = re.search(rf"CREATE TABLE {table}\((.*?)\);", SCHEMA, re.S).group(1)
    return [p.split()[0] for p in body.split(",")]


class Release:
    """One release: rows for every repository table, filled in order."""

    def __init__(self, name):
        self.name, self.rows = name, {t: [] for t in TABLES}

    def add(self, table, **kw):
        cols = columns_in(table)
        bad = set(kw) - set(cols)
        if bad:
            raise BuildError(f"{table}: unknown column {bad}")
        self.rows[table].append({c: kw.get(c, self.name if c == "release" else None) for c in cols})

    @classmethod
    def from_db(cls, con, name):
        r = cls(name)
        for t in TABLES:
            cur = con.execute(f"SELECT * FROM {t} WHERE release=?", (name,))
            cols = [d[0] for d in cur.description]
            r.rows[t] = [dict(zip(cols, row)) for row in cur]
        return r

    def check(self, name, problems, ok):
        problems = list(dict.fromkeys(problems))
        for p in problems:
            self.add("check_result", check_name=name, result="LOOK", detail=p)
        if not problems:
            self.add("check_result", check_name=name, result="OK", detail=ok)


# ======================================================================================
# 4. Build one release
# ======================================================================================
def type_text(r):
    t = {"character varying": "varchar", "timestamp without time zone": "timestamp"}.get(r["data_type"], r["data_type"])
    if t == "varchar" and r["length_or_precision"]:
        return f"varchar({r['length_or_precision']})"
    if t == "numeric" and r["length_or_precision"]:
        return f"numeric({r['length_or_precision']},{r['scale']})"
    return t


def build_release(name, pack, review, earlier):
    R = Release(name)
    cat = pack["catalog"][pack["catalog"].release == name]
    jobs = pack["jobs"][pack["jobs"].release == name].to_dict("records")

    # ---- objects and columns (D.4 a) ----
    catalog, kinds = {}, {}
    for r in cat.to_dict("records"):
        full = f"{r['table_schema']}.{r['table_name']}"
        catalog.setdefault(full, []).append((int(r["ordinal_position"]), r["column_name"]))
        kinds[full] = r["table_type"]
        R.add("db_column", object_name=full, column_name=r["column_name"], position=int(r["ordinal_position"]),
              data_type=type_text(r), nullable=r["is_nullable"])
    catalog = {t: [c for _, c in sorted(v)] for t, v in catalog.items()}

    # ---- reference codes ----
    ref_rel, ref_path = latest(pack["refs"], name)
    ref_note = ""
    if ref_path is None and pack["refs"]:
        ref_rel = min(pack["refs"])
        ref_path = pack["refs"][ref_rel]
        ref_note = f"The package has no reference values for {name}; those of {ref_rel} are used."
    refs = read_csv(ref_path).to_dict("records") if ref_path else []
    keep_out = {r["table"]: r["why"] for r in review["class_rules"] if r["kind"] == "LEAVE OUT VALUES"}
    left_out = sorted({r["ref_table"] for r in refs if r["ref_table"] in keep_out})
    R.check("Reference values left out on purpose",
            [f"{t}: {sum(r['ref_table'] == t for r in refs)} rows not kept. {keep_out[t]}" for t in left_out], "None left out")
    for r in refs:
        if r["ref_table"] in keep_out:
            continue
        R.add("ref_code", ref_table=r["ref_table"], code_type=r["code_type"], code_from=r["code_from"], code_to=r["code_to"],
              value=r["value"], description=r["description"], attributes=r["attributes"], read_from=ref_path.name)

    # ---- programs, jobs, lineage (D.4 b) ----
    lookup_tables = [r["table"] for r in review["class_rules"] if r["kind"] == "LOOKUP TABLE"]

    def is_lookup(t):
        return any(fnmatch.fnmatch(t or "", p) for p in lookup_tables)
    sql = SqlReader(catalog, is_lookup)
    sql.read(pack["sql"][name].read_text(encoding="utf-8"))
    calls = {}
    for j in jobs:
        R.add("job", **{k: j[k] for k in ("job_id", "job_name", "call", "enabled", "schedule", "last_run", "last_status", "rows_out")})
        prog = j["call"].split("(")[0].strip().lower()
        if prog in sql.programs:
            calls.setdefault(prog, []).append(j)
        elif "(" in j["call"]:
            sql.problems.append(f"job {j['job_id']} calls {prog}, which is not in the script")

    def runs(prog):
        if sql.programs[prog]["kind"] != "PROCEDURE":
            return "Y"
        return "Y" if any(j["enabled"].upper() == "Y" for j in calls.get(prog, [])) else "N"
    for p, d in sql.programs.items():
        R.add("program", program_name=p, kind=d["kind"], runs=runs(p), change_log=d["log"], sql_text=d["sql"])
    for s in sql.steps:
        R.add("lineage_step", object_name=s["target"], column_name=s["column"], program_name=s["program"],
              runs=runs(s["program"]), branch=s["branch"], source_object=s["source"], source_column=s["source_column"],
              role=s["role"], how_made=s["how"], recipe=s["chain"])
    for r in sql.rules:
        R.add("row_rule", object_name=r["target"], program_name=r["program"], runs=runs(r["program"]), branch=r["branch"],
              query_part=r["query_part"], rule_type=r["rule_type"], rule_text=r["rule_text"])
    done = {(s["target"], s["column"]) for s in sql.steps if runs(s["program"]) == "Y"}
    nullable = {(r["object_name"], r["column_name"]): r["nullable"] for r in R.rows["db_column"]}
    orphans = []
    for t, cols in catalog.items():
        if t.split(".")[0] in ("stg", "ref"):
            continue
        for c in cols:
            if (t, c) in done:
                continue
            if nullable[(t, c)] == "NO":
                R.add("lineage_step", object_name=t, column_name=c, program_name="", runs="Y", branch=0, source_object="",
                      source_column="", role="generated", how_made="Numbered by the database when the row is added", recipe="generated")
            else:
                R.add("lineage_step", object_name=t, column_name=c, program_name="", runs="Y", branch=0, source_object="",
                      source_column="", role="not loaded", how_made="No program that runs, and that could be read, puts anything in this column", recipe="not loaded")
                orphans.append(f"{t}.{c} is not filled by any program that runs and could be read")
    R.check("Script read in full", sql.problems, "Every column reference in the script was traced")
    R.check("Every column is filled by something", orphans, "Yes")

    # ---- where each column first came from ----
    arrive = {r["staging_table"]: r for r in review["source_files"]}
    steps = {}
    for s in R.rows["lineage_step"]:
        if s["runs"] == "Y":
            steps.setdefault((s["object_name"], s["column_name"]), []).append(s)
    rows_from = {}
    for s in sql.steps:
        if runs(s["program"]) == "Y" and s["rows_from"]:
            rows_from.setdefault(s["target"], s["rows_from"])
    memo, missing_src = {}, []

    def origins(t, c, trail=()):
        """[(origin table, origin column, role, path, recipe)]"""
        if (t, c) in memo:
            return memo[(t, c)]
        if (t, c) in trail:
            return []
        schema = t.split(".")[0]
        if schema in ("stg", "ref"):
            out = [(t, c, "value", f"{t}.{c}", "")]
        elif c == "*":
            base = rows_from.get(t)
            out = [(o, k, "rows counted", f"{p} > {t}.*", r) for o, k, _, p, r in origins(base, "*", trail + ((t, c),))] if base \
                else [(t, "*", "rows counted", f"{t}.*", "")]
        else:
            out = []
            for s in steps.get((t, c), []):
                if not s["source_object"]:
                    out.append(("", "", s["role"], f"({s['how_made']}) > {t}.{c}", s["recipe"]))
                    continue
                for o, k, role, p, r in origins(s["source_object"], s["source_column"], trail + ((t, c),)):
                    kind = s["role"] if s["role"] != "value" else role
                    out.append((o, k, kind, f"{p} > {t}.{c}", (r + " > " if r else "") + s["recipe"]))
        memo[(t, c)] = list(dict.fromkeys(out))
        return memo[(t, c)]
    for t, cols in catalog.items():
        for c in cols:
            for o, k, role, p, r in origins(t, c):
                a = arrive.get(o, {})
                if o.startswith("stg.") and not a:
                    missing_src.append(f"{o}: the file it arrives in is not in the source_files sheet")
                R.add("lineage_origin", object_name=t, column_name=c, origin_object=o, origin_column=k,
                      arrived_in=a.get("file", "Reference table kept by the warehouse" if o.startswith("ref.") else
                                       ("Made in the warehouse" if not o else "")), sent_by=a.get("sent_by", ""),
                      role=role, path=p, recipe=" > ".join(x for x in r.split(" > ") if x != "copy") or "copy")
    R.check("Every staging table has a source file", missing_src, "Yes")

    # ---- class (D.3 a, b) ----
    reg_rel, reg_path = latest(pack["registers"], name)
    reg_cols, reg_apps, _ = read_register(reg_path) if reg_path else ([], [], [])
    register = {(f"{r['Schema']}.{r['Table']}".lower(), r["Column"].lower()): r for r in reg_cols}
    rules = [r for r in review["class_rules"] if r["kind"] not in ("LOOKUP TABLE", "NOT INHERITED", "RAISE", "LEAVE OUT VALUES")]
    raised = {(r["table"], r["column"]): (int(r["class"]), r["why"]) for r in review["class_rules"] if r["kind"] == "RAISE"}
    plain = {(r["table"], r["column"]) for r in review["class_rules"] if r["kind"] == "NOT INHERITED"}
    sud_ref, sud_dx = set(), [r["value"] for r in review["sud_values"] if r["kind"] == "diagnosis prefix"]
    for r in refs:
        if r["ref_table"] == "ref.dx_group" and any(r["code_from"].startswith(p) for p in sud_dx):
            sud_ref.add(r["value"])
    sud_ref |= {r["value"] for r in review["sud_values"] if r["kind"] == "service category"}

    def first_class(t, c):
        for r in rules:
            if fnmatch.fnmatch(t, r["table"]) and fnmatch.fnmatch(c, r["column"]):
                return int(r["class"]), r["kind"], r["why"]
        return 3, "", "No rule covers it, so treated as personal"
    cmemo = {}

    def value_tested(how, column):
        """True if the step only asks whether a code equals a named value, none of them SUD values."""
        tests = re.findall(rf"\b{re.escape(column)}\s*=\s*'([^']*)'", how)
        uses = re.findall(rf"\b{re.escape(column)}\b", how)
        return bool(tests) and len(tests) == len(uses) and not (set(tests) & sud_ref)

    def classify(t, c):
        """(class, set of kinds SSN/SUD, what set it)"""
        if (t, c) in cmemo:
            return cmemo[(t, c)]
        cmemo[(t, c)] = (0, frozenset(), "")                     # guards against loops
        if t.split(".")[0] in ("stg", "ref"):
            k, kind, why = first_class(t, "x" if c == "*" else c)
            res = (3 if c == "*" else k, frozenset([kind]) & {"SSN", "SUD"}, why)
        else:
            best, kinds_, frm = 0, set(), ""
            for s in steps.get((t, c), []):
                if not s["source_object"]:
                    if s["role"] == "generated":
                        best, frm = max((best, frm), (2, "Number made in the warehouse"))
                    elif not best:
                        best, frm = 1, "Constant or load information" if s["role"] == "constant" else "Not filled by any program that runs"
                    continue
                so, sc = s["source_object"], s["source_column"]
                if s["role"] == "lookup key" and all((x["source_object"], x["source_column"]) in plain or x["role"] == "lookup key"
                                                     for x in steps[(t, c)] if x["source_object"]):
                    continue                                      # plan design figure: the code is not given away
                k, kk, _ = classify(so, sc)
                if sc == "*":
                    k, kk = 3, frozenset()
                if "SUD" in kk and value_tested(s["how_made"], sc):
                    kk = kk - {"SUD"}
                    k = 4 if kk else 3
                kinds_ |= kk
                if k > best:
                    best, frm = k, f"Made from {so}.{sc}, Class {k} (D.3(a))"
            best, frm = best or 1, frm or "Constant or load information"
            steward = register.get((t, c), {}).get("class_no")
            if steward and steward > best:
                best, frm = steward, "Steward register"
            elif steward == best and not kinds_:
                frm = "Steward register; same as what it is made from"
            if raised.get((t, c), (0,))[0] > best:
                best, frm = raised[(t, c)]
            res = (best, frozenset(kinds_), frm)
        cmemo[(t, c)] = res
        return res

    # ---- two files feeding one column should put the same kind of thing in it ----
    mixed = []
    for (t, c), ss in steps.items():
        kind = {}
        for s in ss:
            if s["source_object"]:
                kind.setdefault(s["branch"], set()).update(classify(s["source_object"], s["source_column"])[1] & {"SSN"})
        if len({frozenset(v) for v in kind.values()}) > 1:
            mixed.append(f"{t}.{c}: " + "; ".join(
                f"part {b} {'holds an SSN' if v else 'does not'} (" + ", ".join(sorted({f"{s['source_object']}.{s['source_column']}" for s in ss if s["branch"] == b})) + ")"
                for b, v in sorted(kind.items())))
    R.check("Sources joined into one column hold the same kind of number", mixed, "Yes")

    # ---- approvals (D.3 b, c) ----
    for a in reg_apps:
        R.add("approval", approval_no=a["No."], approval_date=a["Date"], column_text=a["Column"], file=a["File"],
              how_made_when_approved=a["How the column is made"], from_class=int(a["From"]), to_class=int(a["To"]),
              approved_by=a["Approved by"], notes=a["Notes"])

    R.ctx = dict(catalog=catalog, classify=classify, register=register, register_name=reg_path.name if reg_path else "",
                 approvals=reg_apps, steps=steps, kinds=kinds, calls=calls)

    # ---- files (D.4 e) ----
    used = [pack["sql"][name], *pack["catalog_files"], *pack["job_files"], *pack["field_files"]] + [p for p in (reg_path, ref_path) if p]
    for p in used:
        low = p.name.lower()
        use = ("Programs and views" if low.endswith(".sql") else "Tables, views, columns, types" if "catalog" in low else
               "What runs and when" if "job" in low else "Fields in each file" if "field_list" in low else
               "Names, definitions, stewards, approvals" if "register" in low else "Reference values")
        R.add("release_file", file_name=p.name, used_for=use, sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    prof = pack["profiles"].get(name)
    if prof:
        R.add("release_file", file_name=prof.name, used_for="Patterns and counts only; live values are not copied",
              sha256=hashlib.sha256(prof.read_bytes()).hexdigest())
        for r in read_csv(prof).to_dict("records"):
            R.add("column_profile", object_name=f"{r['table_schema']}.{r['table_name']}", column_name=r["column_name"],
                  row_count=int(r["row_ct"]), blank_pct=float(r["null_or_blank_pct"]), distinct_count=int(r["distinct_ct"]),
                  pattern_1=r["pattern_1"], pattern_2=r["pattern_2"], pattern_3=r["pattern_3"])
    if name in pack["notes"]:
        p = pack["notes"][name]
        R.add("release_file", file_name=p.name, used_for="Change tickets", sha256=hashlib.sha256(p.read_bytes()).hexdigest())
        got = read_notes_pdf(p)
        for t, by, what, where in got:
            R.add("ticket", ticket=t, raised_by=by, what_changed=what, where_changed=where)
        R.check("Release notes read", [] if got else [f"No change table could be read from {p.name}"], f"{len(got)} tickets read")
    d7 = {}
    if pack["exhibit"]:
        p = pack["exhibit"]
        R.add("release_file", file_name=p.name, used_for="Files and recipients, D.7", sha256=hashlib.sha256(p.read_bytes()).hexdigest())
        d7 = {r[0]: r for r in read_exhibit(p)}
    elif earlier:
        d7 = {r["file"]: [r["file"], r["recipient"], r["standing"], r["may_have"]] for r in earlier[-1].rows["file_recipient"]}
    fl = pack["fields"]
    fl = fl[(fl.from_release <= name) & ((fl.to_release == "") | (fl.to_release >= name))]
    bad = []
    for feed, g in fl.groupby("feed_id", sort=False):
        ex = next((j for j in jobs if j["call"].lower() == f"extract engine {feed.lower()}"), {})
        d = d7.get(feed, [feed, g.recipient.iloc[0], "", ""])
        if feed not in d7:
            bad.append(f"{feed} is not in Exhibit D.7")
        R.add("file_recipient", file=feed, recipient=d[1], standing=d[2], may_have=d[3], group_filter=g.group_filter.iloc[0],
              schedule=ex.get("schedule", ""), extract_job=f"{ex.get('job_id', 'none')}{'' if ex.get('enabled', 'Y') == 'Y' else ' (off)'}")
        g = g.assign(listed=g.field_pos.astype(int)).sort_values("listed")
        if list(g.listed) != list(range(1, len(g) + 1)):
            bad.append(f"{feed}: the field list keeps only the newest numbering and leaves a gap here; fields are numbered in order instead")
        for n, r in enumerate(g.to_dict("records"), 1):
            if r["source_column"] not in catalog.get(r["source_object"], []):
                bad.append(f"{feed}.{r['field_name']} reads {r['source_object']}.{r['source_column']}, which is not in the catalog")
            if r["mask_rule"].upper() not in sql.masks:
                bad.append(f"{feed}.{r['field_name']} uses mask {r['mask_rule']}, which util.fn_mask does not know")
            R.add("file_field", file=feed, position=n, field_name=r["field_name"], source_object=r["source_object"],
                  source_column=r["source_column"], mask_rule=r["mask_rule"],
                  mask_meaning="" if r["mask_rule"].upper() == "NONE" else sql.masks.get(r["mask_rule"].upper(), "not known"))
    bad += [f"{f} is in Exhibit D.7 but has no fields" for f in d7 if f not in set(fl.feed_id)]
    R.check("Field lists match catalog and Exhibit D.7", bad, "Every field points to a column that exists; all files are in D.7")
    R.add("release", environment=" / ".join(sorted({j["environment"] for j in jobs})), note=ref_note)
    return R


def recipe_set(R, t, c):
    """How a column is made, as a set: (where it starts, what is done to it). Renames on the way do not count."""
    return {(o["origin_object"], o["origin_column"], o["role"], o["recipe"]) for o in R.rows["lineage_origin"]
            if o["object_name"] == t and o["column_name"] == c}


def having(R, t):
    return sorted((r["branch"], r["query_part"], r["rule_text"]) for r in R.rows["row_rule"]
                  if r["object_name"] == t and r["runs"] == "Y" and r["rule_type"] == "having")


def rows_behind(R, t, c):
    """Every row rule on the way to a column: which rows are kept, dropped or picked."""
    todo, seen = [(t, c)], set()
    while todo:
        k = todo.pop()
        if k not in seen:
            seen.add(k)
            todo += [(s["source_object"], s["source_column"]) for s in R.rows["lineage_step"]
                     if (s["object_name"], s["column_name"]) == k and s["runs"] == "Y" and s["source_object"]]
    tables = {k[0] for k in seen}
    return sorted((r["object_name"], r["branch"], r["query_part"], r["rule_type"], r["rule_text"]) for r in R.rows["row_rule"]
                  if r["object_name"] in tables and r["runs"] == "Y")


def finish_release(R, review, earlier):
    """Classes with approvals, definitions, decisions. 'earlier' is every older release, oldest first."""
    x = R.ctx
    catalog, classify, register = x["catalog"], x["classify"], x["register"]
    cols = [(t, c) for t, cc in catalog.items() for c in cc]

    # ---- does each approval still cover the column as it is made now? (D.3 c) ----
    judged = {}
    for r in review["approval_review"]:
        if r["from_release"] <= R.name:
            judged.setdefault(r["approval_no"], []).append(r)
    covered = {}
    for a in x["approvals"]:
        no, target = a["No."], []
        for full in approval_columns(a):
            t, c = full.rsplit(".", 1)
            target += [(t, k) for k in catalog.get(t, [])] if c == "*" else [(t, c)]
        for j in judged.get(no, []):
            target += [tuple(s.strip().rsplit(".", 1)) for s in j["also_covers"].split(";") if s.strip()]
        for t, c in target:
            if c not in catalog.get(t, []):
                finding, ok = "Column is not in this release", False
            else:
                # Compare with the oldest release that already had this approval
                base = next((e for e in earlier if any(r["approval_no"] == no for r in e.rows["approval"])), None)
                if base is None:
                    finding, ok = "No older release in the repository had this approval; nothing to compare", True
                elif not any(r["object_name"] == t and r["column_name"] == c for r in base.rows["db_column"]):
                    finding, ok = "Column was added after the approval was given", False
                else:
                    was, now = recipe_set(base, t, c), recipe_set(R, t, c)
                    if was - now:
                        finding, ok = f"Made differently from {base.name}", False
                    elif having(base, t) != having(R, t):
                        finding, ok = f"Row cut-off differs from {base.name}", False
                    elif now - was:
                        finding, ok = f"Same recipe as {base.name}, with another source added", True
                    else:
                        finding, ok = f"Made as in {base.name}", True
            hit = [j for j in judged.get(no, []) if j["columns"] in ("", "*") or c in [s.strip() for s in j["columns"].split(";")]]
            j = max(hit, key=lambda r: r["from_release"]) if hit else None
            status = j["status"] if j else ("Stands" if ok else "Lapsed")
            if not ok and status == "Stands":
                status = "Lapsed"
            R.add("approval_status", approval_no=no, object_name=t, column_name=c, program_finding=finding, status=status,
                  reason=j["reason"] if j else "")
            covered[(t, c)] = (no, status, int(a["To"]), a["File"])
    R.check("Approvals still cover the column as made (D.3(c))",
            [f"{r['approval_no']} no longer covers {r['object_name']}.{r['column_name']}: {r['program_finding']}"
             for r in R.rows["approval_status"] if r["status"] == "Lapsed"], "Yes")

    below = []
    for t, c in cols:
        k, kinds_, why = classify(t, c)
        no, st, to, file = covered.get((t, c), ("", "", None, ""))
        rc = register.get((t, c), {}).get("class_no")
        if rc and rc < k and st != "Stands":
            below.append(f"{t}.{c}: register says {rc}, made from Class {k}, no approval that stands")
        R.add("column_class", object_name=t, column_name=c, **{"class": k}, what_set_it=why, register_class=rc,
              holds_ssn="Y" if "SSN" in kinds_ else "N", holds_sud="Y" if "SUD" in kinds_ else "N", approval_no=no,
              approval_status=st, approved_class=to if st == "Stands" else None, approval_for_file=file)
    R.check("Register class is not below what the column is made from (D.3(b))", below, "Yes")

    # ---- names, definitions, stewards (D.4 c) ----
    extra = {}
    for d in sorted(review["definitions"], key=lambda r: r["from_release"]):
        if d["from_release"] <= R.name:
            extra[(d["table"], d["column"])] = d
    owners = [(r["table"], r["steward"], r["basis"]) for r in review["table_stewards"]]
    steward_of = {}
    for (t, c), r in register.items():
        steward_of.setdefault(t, r["Steward"])
    pure = [s for v in x["steps"].values() for s in v if s["role"] == "value" and s["source_object"]
            and set(s["recipe"].split(" > ")) == {"copy"}]
    came_from, goes_to = {}, {}
    for s in sorted(pure, key=lambda s: (s["object_name"], s["column_name"], s["branch"])):
        came_from.setdefault((s["object_name"], s["column_name"]), []).append((s["source_object"], s["source_column"]))
        goes_to.setdefault((s["source_object"], s["source_column"]), []).append((s["object_name"], s["column_name"]))

    def own_entry(t, c):
        r, d = register.get((t, c)), extra.get((t, c))
        if d and (d["replaces_register"] == "Y" or not r):
            return d["business_name"], d["definition"], "Proposed; register entry is out of date" if r else "Proposed; steward to confirm"
        if r and r["Business name"]:
            return r["Business name"], r["Definition"], x["register_name"]
        return None

    def describe(t, c):
        """Own entry first; then that of the column it is copied from; then that of a column copied from it."""
        if own_entry(t, c):
            return own_entry(t, c)
        for link in (came_from, goes_to):
            todo, seen = [(t, c)], set()
            while todo:
                k = todo.pop(0)
                if k in seen:
                    continue
                seen.add(k)
                if k != (t, c) and own_entry(*k):
                    e = own_entry(*k)
                    return e[0], e[1], f"Same as {k[0]}.{k[1]}"
                todo += link.get(k, [])
        return "", "", "None"
    unnamed, stale = [], []
    base = earlier[-1] if earlier else None
    old_cols = {(r["object_name"], r["column_name"]) for r in base.rows["db_column"]} if base else set()
    ssn_before = {(r["object_name"], r["column_name"]): r["holds_ssn"] for r in base.rows["column_class"]} if base else {}
    for t, c in cols:
        bn, df, frm = describe(t, c)
        r, flag = register.get((t, c)), ""
        if r and (t, c) in old_cols and (recipe_set(base, t, c) - recipe_set(R, t, c) or
                                         ("SSN" in classify(t, c)[1]) != (ssn_before.get((t, c)) == "Y")):
            flag = f"Made differently since {base.name}; steward to check the definition"
            stale.append(f"{t}.{c}: made differently since {base.name}")
        if bn and not df and not flag:
            flag = "No definition given; the name is shown in its place"
        st = steward_of.get(t) or next((s for p, s, _ in owners if fnmatch.fnmatch(t, p)), "")
        if not bn or not st:
            unnamed.append(f"{t}.{c}: no {'business name' if not bn else 'steward'}")
        R.add("definition", object_name=t, column_name=c, business_name=bn, definition=df or bn, steward=st, came_from=frm,
              last_reviewed=r["Last reviewed"] if r else "", review_flag=flag)
    R.check("Every column has a name, a definition and a steward", unnamed, "Yes")
    R.check("Register definitions still describe the column", stale, "Yes")

    for t, cc in catalog.items():
        progs = sorted({s["program_name"] for (tt, _), v in x["steps"].items() if tt == t for s in v if s["program_name"]})
        R.add("db_object", object_name=t, object_type=x["kinds"][t], column_count=len(cc),
              steward=steward_of.get(t) or next((s for p, s, _ in owners if fnmatch.fnmatch(t, p)), ""),
              loaded_by=", ".join(progs) or ("File loader" if t.startswith("stg.") else "Reference load" if t.startswith("ref.") else ""))

    # ---- decisions (D.4 e, D.5) ----
    all_rel = {e.name: e for e in earlier}
    all_rel[R.name] = R

    def signature(e, f, d):
        s, c = f["source_object"], f["source_column"]
        # A field waiting for a change is looked at again when the rows behind it change too.
        rules = rows_behind(e, s, c) if d["decision"] != "Release as is" else having(e, s)
        return recipe_set(e, s, c), rules, f["mask_rule"], f["mask_meaning"]
    klass = {(r["object_name"], r["column_name"]): r for r in R.rows["column_class"]}
    frules = {r["file"]: r for r in review["file_rules"]}
    undecided, against = [], []
    findings = [f for f in review["file_findings"] if f["from_release"] <= R.name and (not f["to_release"] or f["to_release"] >= R.name)]
    for f in findings:
        basis = "Decided for this release" if f["from_release"] == R.name else f"Carried forward from {f['from_release']}; confirm it still applies"
        R.add("file_finding", file=f["file"], finding_no=f["finding_no"], problem=f["problem"], change_required=f["change_required"],
              change_for_programmers=f["change_for_programmers"], covers_fields=f["covers_fields"], decision_basis=basis)
    shielded = {(f["file"], c.strip()) for f in findings for c in f["covers_fields"].split(";") if c.strip()}
    for f in R.rows["file_field"]:
        k = klass.get((f["source_object"], f["source_column"]), {})
        f["class_as_built"] = k.get("class")
        if k.get("approval_status") == "Stands" and k.get("approval_for_file") == f["file"]:
            f["class_as_built"] = k["approved_class"]
        ds = [d for d in review["field_decisions"] if d["file"] == f["file"] and d["field"] == f["field_name"] and d["release"] <= R.name]
        d = max(ds, key=lambda r: r["release"]) if ds else None
        if d and d["release"] == R.name:
            f["decision_basis"] = "Decided for this release"
        elif d:
            e = all_rel.get(d["release"])
            old = next((o for o in e.rows["file_field"] if o["file"] == f["file"] and o["field_name"] == f["field_name"]), None) if e else None
            if old and signature(e, old, d) == signature(R, f, d):
                f["decision_basis"] = f"Carried forward from {d['release']}; made the same way"
            else:
                f["decision_basis"] = f"Made differently since {d['release']}. It was: {d['decision']}"
                f["example"] = d["example"]
                d = None
        else:
            f["decision_basis"] = "New field"
        if d:
            f.update(decision=d["decision"], change_required=d["change_required"], reason=d["reason"],
                     change_for_programmers=d["change_for_programmers"], example=d["example"],
                     class_as_sent=int(d["class_as_sent"]) if d["class_as_sent"] else None)
        else:
            f["decision"] = "NOT DECIDED"
            undecided.append(f"{f['file']}.{f['field_name']}: {f['decision_basis']}")
        # A second look by rule, so a decision to release cannot slip past the Exhibit.
        fr, why = frules.get(f["file"], {}), []
        if k.get("holds_ssn") == "Y" and fr.get("ssn_allowed") != "Y" and f["class_as_built"] == 4:
            why.append("is made from a Social Security number")
        if k.get("holds_sud") == "Y" and f["class_as_built"] == 4:
            why.append("can show substance use disorder information")
        if fr.get("claims_allowed") == "N" and any(o["origin_object"] in ("stg.clm_hdr", "stg.clm_line", "stg.rx_clm") and
                                                  o["object_name"] == f["source_object"] and o["column_name"] == f["source_column"]
                                                  for o in R.rows["lineage_origin"]):
            why.append("is made from claims")
        if fr.get("highest_class") and (f["class_as_built"] or 0) > int(fr["highest_class"]) and (f["file"], f["field_name"]) not in shielded:
            why.append(f"is Class {f['class_as_built']}; the file may carry Class {fr['highest_class']} at most")
        if why and f["decision"] == "Release as is":
            against.append(f"{f['file']}.{f['field_name']} {'; '.join(why)}")
    R.check("Every field has a decision (D.5)", undecided, f"All {len(R.rows['file_field'])} fields decided")
    R.check("No field released as is breaks a rule the program can test", against, "None does")
    for o in review["open_items"]:
        if o["release"] == R.name:
            R.add("open_item", item_no=o["item_no"], question=o["question"], who_settles_it=o["who_settles_it"],
                  by_when=o["by_when"], if_not_settled=o["if_not_settled"])


# ======================================================================================
# 5. What changed (D.4 f)
# ======================================================================================
def files_reached(R):
    """(table, column) -> set of 'FILE.FIELD' that use it, in this release."""
    out = {}
    up = {}
    for s in R.rows["lineage_step"]:
        if s["runs"] == "Y" and s["source_object"]:
            up.setdefault((s["object_name"], s["column_name"]), set()).add((s["source_object"], s["source_column"]))
    for f in R.rows["file_field"]:
        todo, seen = [(f["source_object"], f["source_column"])], set()
        while todo:
            k = todo.pop()
            if k in seen:
                continue
            seen.add(k)
            out.setdefault(k, set()).add(f"{f['file']}.{f['field_name']}")
            todo += up.get(k, ())
    return out


def compare(old, new):
    rows, tickets = [], new.rows["ticket"]
    reach_o, reach_n = files_reached(old), files_reached(new)

    def reach(*keys):
        s = set()
        for k in keys:
            s |= reach_o.get(k, set()) | reach_n.get(k, set())
        return "; ".join(sorted(s))

    def word(w, t):
        return bool(w) and re.search(rf"(?<![\w]){re.escape(w.lower())}(?![\w])", (t["what_changed"] + " | " + t["where_changed"]).lower())

    def ticket(*words, before="", after=""):
        for w in words:
            hit = [t["ticket"] for t in tickets if word(w, t)]
            if len(hit) == 1:
                return hit[0]
        if before and after:
            for t in tickets:
                txt = t["what_changed"].lower()
                nums_b, nums_a = re.findall(r"\d+(?:,\d+)?", before), re.findall(r"\d+(?:,\d+)?", after)
                if nums_b and nums_a and re.search(rf"from \D*\(?{nums_b[-1]}\)? to \D*\(?{nums_a[-1]}\b", txt) \
                        and (before.split("(")[0] == "numeric") == ("numeric" in txt):
                    return t["ticket"]
        return ""

    def where(w):
        return next((t["ticket"] for t in tickets if t["where_changed"].strip().lower() == w), "")

    def put(kind, obj, item, before, after, tk, files):
        rows.append(dict(release=new.name, previous_release=old.name, kind=kind, object_name=obj, item=item, before=before,
                         after=after, ticket=tk or "None found", files_reached=files))

    co = {(r["object_name"], r["column_name"]): r for r in old.rows["db_column"]}
    cn = {(r["object_name"], r["column_name"]): r for r in new.rows["db_column"]}
    to, tn = {k[0] for k in co}, {k[0] for k in cn}
    log_o = {p["program_name"]: p for p in old.rows["program"]}
    log_n = {p["program_name"]: p for p in new.rows["program"]}

    def program_tickets(p):
        a = set(re.findall(r"CHG-\d+", log_n.get(p, {}).get("change_log") or ""))
        b = set(re.findall(r"CHG-\d+", log_o.get(p, {}).get("change_log") or ""))
        known = {t["ticket"] for t in tickets}
        return "; ".join(sorted((a - b) & known))

    def loader_tickets(obj):
        ps = {s["program_name"] for s in new.rows["lineage_step"] if s["object_name"] == obj and s["program_name"]}
        return "; ".join(sorted({x for p in ps for x in program_tickets(p).split("; ") if x}))
    for t in sorted(tn - to):
        put("Table added", t, t, "", f"{sum(1 for k in cn if k[0] == t)} columns", ticket(t), "; ".join(sorted(
            {x for k in cn if k[0] == t for x in reach_n.get(k, ())})))
    for t in sorted(to - tn):
        put("Table dropped", t, t, "Present", "", ticket(t), reach(*[k for k in co if k[0] == t]))
    gone, came = sorted(k for k in co if k not in cn), sorted(k for k in cn if k not in co)
    renamed = {}
    for g in gone:
        same = [c for c in came if c[0] == g[0] and {(a, b, d, e) for a, b, d, e in recipe_set(new, *c)} >= recipe_set(old, *g) != set()]
        if len(same) == 1:
            renamed[g] = same[0]
    for g, c in renamed.items():
        put("Column renamed", g[0], c[1], g[1], c[1], ticket(g[1], c[1]), reach(g, c))
    for g in gone:
        if g not in renamed:
            put("Column dropped", g[0], g[1], co[g]["data_type"], "", ticket(g[1], "emp_div" if g[1] == "div_cd" else ""), reach(g))
    for c in came:
        if c not in renamed.values():
            names = [f["field_name"] for f in new.rows["file_field"] if (f["source_object"], f["source_column"]) == c]
            tk = ticket(c[0]) if c[0] in tn - to else ticket(c[1], *names) or program_tickets(next(iter(
                {s["program_name"] for s in new.rows["lineage_step"] if (s["object_name"], s["column_name"]) == c}), ""))
            put("Column added", c[0], c[1], "", cn[c]["data_type"], tk, reach(c))
    for k in sorted(set(co) & set(cn)):
        a, b = co[k], cn[k]
        if a["data_type"] != b["data_type"]:
            put("Type changed", k[0], k[1], a["data_type"], b["data_type"], ticket(before=a["data_type"], after=b["data_type"]) or loader_tickets(k[0]), reach(k))
        if a["nullable"] != b["nullable"]:
            put("Blank rule changed", k[0], k[1], a["nullable"], b["nullable"], "", reach(k))
    for t in sorted(to & tn):
        shared_o = [c for _, c in sorted((r["position"], r["column_name"]) for k, r in co.items() if k[0] == t and k in cn)]
        shared_n = [c for _, c in sorted((r["position"], r["column_name"]) for k, r in cn.items() if k[0] == t and k in co)]
        if shared_o != shared_n:
            put("Column order changed", t, "", ", ".join(shared_o), ", ".join(shared_n), "", "")

    # How columns are made, step by step, then from the first file
    def steps_of(R):
        d = {}
        for s in R.rows["lineage_step"]:
            if s["runs"] == "Y":
                d.setdefault((s["object_name"], s["column_name"]), set()).add((s["program_name"], s["branch"], s["how_made"]))
        return d
    so, sn = steps_of(old), steps_of(new)
    back = {v[1]: g[1] for g, v in renamed.items()}

    def plain(s, names):
        s = " [and] ".join(h for _, _, h in sorted(s))
        for a, b in names.items():
            s = re.sub(rf"\b{a}\b", b, s)
        return s
    direct = set()
    for k in sorted(set(so) & set(sn)):
        if plain(so[k], {}) != plain(sn[k], back):
            direct.add(k)
            prog = next(iter(sorted({p for p, _, _ in sn[k] if p})), "")
            src = sorted({s["source_column"] for s in new.rows["lineage_step"] if (s["object_name"], s["column_name"]) == k
                          and s["runs"] == "Y" and s["source_column"]} - {k[1]})
            named = [t for t in (ticket(w) for w in src) if t and t in program_tickets(prog)]
            put("Column made differently", k[0], k[1], plain(so[k], {}), plain(sn[k], {}), named[0] if len(named) == 1 else program_tickets(prog), reach(k))

    def inherited(field):
        """Tickets of the column changes a file field sits on; says so if one of them has none."""
        up = [r["ticket"] for r in rows if r["kind"] == "Column made differently" and field in r["files_reached"].split("; ")]
        got = sorted({x for t in up for x in t.split("; ") if x != "None found"})
        return "; ".join(got + (["one step has none"] if got and "None found" in up else []))

    def starts(R, f):
        return recipe_set(R, f["source_object"], f["source_column"])

    def show(s):
        return "; ".join(sorted({f"{o}.{c}" if o else f"({r})" for o, c, r, _ in s}))
    fo = {(f["file"], f["field_name"]): f for f in old.rows["file_field"]}
    fn = {(f["file"], f["field_name"]): f for f in new.rows["file_field"]}
    for k in sorted(set(fo) - set(fn)):
        put("Field dropped from file", k[0], k[1], f"Position {fo[k]['position']}, {fo[k]['source_object']}.{fo[k]['source_column']}", "",
            ticket(k[1], fo[k]["source_column"]), ".".join(k))
    for k in sorted(set(fn) - set(fo)):
        put("Field added to file", k[0], k[1], "", f"Position {fn[k]['position']}, {fn[k]['source_object']}.{fn[k]['source_column']}",
            ticket(k[1], fn[k]["source_column"]), ".".join(k))
    for k in sorted(set(fo) & set(fn)):
        a, b = fo[k], fn[k]
        if a["position"] != b["position"]:
            put("Field moved", k[0], k[1], str(a["position"]), str(b["position"]),
                "; ".join(sorted({r["ticket"] for r in rows if r["kind"] == "Field added to file" and r["object_name"] == k[0]})), ".".join(k))
        reads = [f"{f['source_object']}.{f['source_column']}, {f['mask_rule']} {f['mask_meaning']}".strip() for f in (a, b)]
        if reads[0] != reads[1]:
            put("Field reads another column or mask", k[0], k[1], *reads, "", ".".join(k))
        s, t = starts(old, a), starts(new, b)
        if {x[:2] for x in s if x[0]} != {x[:2] for x in t if x[0]}:
            put("Field comes from another source", k[0], k[1], show(s), show(t), inherited(".".join(k)), ".".join(k))
    ro = {}
    rn = {}
    for d, R in ((ro, old), (rn, new)):
        for r in R.rows["row_rule"]:
            if r["program_name"] in log_o and r["program_name"] in log_n and r["rule_type"] in ("where", "having"):
                d.setdefault((r["object_name"], r["program_name"], r["query_part"], r["branch"], r["rule_type"]), []).append(r["rule_text"])
    for k in sorted(set(ro) | set(rn)):
        a, b = "; ".join(ro.get(k, [])), "; ".join(rn.get(k, []))
        if a != b:
            files = sorted({f["file"] for f in new.rows["file_field"] if f["source_object"] == k[0]})
            put("Row rule changed", k[0], f"{k[4]} in {k[1]}", a, b, program_tickets(k[1]), "; ".join(f + " (rows)" for f in files) or
                "; ".join(sorted({x.split(".")[0] + " (rows)" for c, v in reach_n.items() if c[0] == k[0] for x in v})))
    for p in sorted(set(log_o) | set(log_n)):
        a, b = log_o.get(p), log_n.get(p)
        if not a or not b:
            hits = {s["object_name"] for s in (new if b else old).rows["lineage_step"] if s["program_name"] == p}
            put("Program added" if b else "Program dropped", p, p, "" if b else "Present",
                f"{b['kind'].title()}; {'runs' if b['runs'] == 'Y' else 'does not run'}" if b else "", program_tickets(p) or ticket(p), "")
        elif a["sql_text"] != b["sql_text"]:
            put("Program text changed", p, p, "", "See the column and row entries for what it does differently", program_tickets(p) or "; ".join(sorted(
                {r["ticket"] for r in rows if r["object_name"] == p and r["ticket"] != "None found"})), "")
        elif a["runs"] != b["runs"]:
            put("Program switched on or off", p, p, a["runs"], b["runs"], "", "")
    jo, jn = {j["job_id"]: j for j in old.rows["job"]}, {j["job_id"]: j for j in new.rows["job"]}
    for j in sorted(set(jo) | set(jn)):
        a, b = jo.get(j), jn.get(j)
        if not a or not b:
            r = b or a
            put("Job added" if b else "Job dropped", j, r["job_name"], "" if b else r["call"],
                f"{r['call']}; enabled {r['enabled']}; {r['schedule']}" if b else "", ticket("job control") if b and "v3" in r["job_name"] else "", "")
        else:
            for k in ("job_name", "call", "enabled", "schedule"):
                if a[k] != b[k]:
                    put("Job changed", j, k, a[k], b[k], ticket(*[w for w in re.findall(r"\w+", b[k]) if w not in a[k]]), "")
    if {r["read_from"] for r in old.rows["ref_code"]} != {r["read_from"] for r in new.rows["ref_code"]}:
        f = lambda R: {(r["ref_table"], r["code_type"], r["code_from"], r["code_to"], r["value"], r["description"], r["attributes"]) for r in R.rows["ref_code"]}
        for r in sorted(f(old) - f(new)):
            put("Reference code removed or altered", r[0], f"{r[1]} {r[2]}-{r[3]}", f"{r[4]}, {r[5]}, {r[6]}", "", where("ref"), "")
        for r in sorted(f(new) - f(old)):
            put("Reference code added or altered", r[0], f"{r[1]} {r[2]}-{r[3]}", "", f"{r[4]}, {r[5]}, {r[6]}", where("ref"), "")
    elif old.rows["ref_code"] and old.rows["release"][0]["note"]:
        put("Reference values", "ref", "All five tables", "Not in the package", "Reloaded; cannot be compared", where("ref"), "")
    ka = {(r["object_name"], r["column_name"]): r for r in old.rows["column_class"]}
    for r in new.rows["column_class"]:
        a = ka.get((r["object_name"], r["column_name"]))
        if a and a["class"] != r["class"]:
            put("Class changed", r["object_name"], r["column_name"], str(a["class"]), f"{r['class']}. {r['what_set_it']}", "Follows from the changes above",
                reach((r["object_name"], r["column_name"])))
    sa = {(r["approval_no"], r["object_name"], r["column_name"]): r for r in old.rows["approval_status"]}
    for r in new.rows["approval_status"]:
        a = sa.get((r["approval_no"], r["object_name"], r["column_name"]))
        if a and a["status"] != r["status"]:
            put("Approval no longer holds" if r["status"] != "Stands" else "Approval status changed", r["object_name"],
                f"{r['column_name']} ({r['approval_no']})", a["status"], f"{r['status']}: {r['program_finding']}", "Follows from the changes above",
                reach((r["object_name"], r["column_name"])))
    new.rows["change"] = rows
    # Changes that reach a file and have no ticket
    silent = [f"{r['object_name']}.{r['item']}" for r in rows if r["ticket"] == "None found" and r["files_reached"]
              and r["kind"] == "Column made differently"]
    new.check("Every change to a column in a file has a ticket", silent, "Yes")


# ======================================================================================
# 6. Run
# ======================================================================================
def gather(folder):
    folder = Path(folder)
    if not folder.is_dir():
        raise BuildError(f"{folder} is not a folder")
    need = {"catalog_files": "catalog_export*.csv", "job_files": "job_control*.csv", "field_files": "extract_field_list*.csv"}
    pack = {k: find(folder, p) for k, p in need.items()}
    for k, p in need.items():
        if not pack[k]:
            raise BuildError(f"No {p} in {folder}")

    def stack(paths, key):
        df = pd.concat([read_csv(p) for p in paths], ignore_index=True)
        return df.drop_duplicates(subset=key, keep="last")
    pack["catalog"] = stack(pack["catalog_files"], ["release", "table_schema", "table_name", "column_name"])
    pack["jobs"] = stack(pack["job_files"], ["release", "job_id"])
    pack["fields"] = stack(pack["field_files"], ["feed_id", "field_name", "source_object", "source_column", "from_release"])
    pack["sql"] = by_release(find(folder, "bdw_*_code.sql"))
    pack["refs"] = by_release(find(folder, "ref_codes_*.csv"))
    pack["profiles"] = by_release(find(folder, "column_profile_*.csv"))
    pack["registers"] = by_release(find(folder, "steward_register_*.xlsx"))
    pack["notes"] = by_release(find(folder, "release_notes_*.pdf"))
    ex = find(folder, "exhibit_d*.docx")
    pack["exhibit"] = ex[-1] if ex else None
    if not pack["registers"]:
        raise BuildError(f"No steward_register_*.xlsx in {folder}")
    return pack


def write(path, releases):
    """Write to a temporary file, then swap it in, so a failed run never leaves half a repository."""
    fd, tmp = tempfile.mkstemp(suffix=".sqlite", dir=str(path.parent))
    os.close(fd)
    os.unlink(tmp)
    con = sqlite3.connect(tmp)
    con.executescript(SCHEMA + VIEWS)
    for t in TABLES:
        cols = columns_in(t)
        q = f"INSERT INTO {t} VALUES ({','.join('?' * len(cols))})"
        for R in releases:
            rows = [tuple(r.get(c) for c in cols) for r in R.rows[t]]
            if t != "change":
                rows = sorted(set(rows), key=lambda r: json.dumps(r, default=str))
            con.executemany(q, rows)
    con.commit()
    con.execute("VACUUM")
    con.close()
    shutil.move(tmp, path)


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description="Build or update the BDW metadata repository.")
    ap.add_argument("release_folder", help="folder holding the release files")
    ap.add_argument("--db", default=str(here / "bdw_metadata.sqlite"), help="repository file (default: beside this script)")
    ap.add_argument("--review", default=str(here / "review_decisions.xlsx"), help="decisions workbook (default: beside this script)")
    a = ap.parse_args()
    db = Path(a.db).resolve()
    pack, review = gather(a.release_folder), read_review(Path(a.review))
    in_jobs, in_cat = set(pack["jobs"].release), set(pack["catalog"].release)
    todo = sorted(r for r in pack["sql"] if r in in_cat and r in in_jobs)
    short = sorted(r for r in pack["sql"] if r not in todo)
    if short:
        raise BuildError(f"Release {', '.join(short)}: the script is here but the catalog or job control has no rows for it")
    if not todo:
        raise BuildError("No complete release found (need bdw_<release>_code.sql plus catalog and job rows)")
    kept = []
    if db.exists():
        con = sqlite3.connect(db)
        have = [r[0] for r in con.execute("SELECT release FROM release ORDER BY release")]
        kept = [Release.from_db(con, r) for r in have if r not in todo]
        con.close()
    for r in kept:
        if r.name > min(todo):
            print(f"Note: {r.name} is newer than a release being loaded and was left as it is.")
    done = {r.name: r for r in kept}
    for name in todo:
        earlier = [done[k] for k in sorted(done) if k < name]
        R = build_release(name, pack, review, earlier)
        finish_release(R, review, earlier)
        R.rows["release"][0]["previous_release"] = earlier[-1].name if earlier else ""
        if earlier:
            compare(earlier[-1], R)
        done[name] = R
    write(db, [done[k] for k in sorted(done)])
    print(f"Repository: {db}")
    for k in sorted(done):
        R = done[k]
        looks = [c for c in R.rows["check_result"] if c["result"] == "LOOK"]
        nd = sum(f["decision"] == "NOT DECIDED" for f in R.rows["file_field"])
        print(f"  {k}: {len(R.rows['db_object'])} tables and views, {len(R.rows['db_column'])} columns, {len(R.rows['program'])} programs, "
              f"{len(R.rows['file_field'])} file fields ({nd} not decided), {len(R.rows['change'])} changes, {len(looks)} points to look at"
              f"{'' if k in todo else '  [kept from before]'}")
    for k in todo:
        for c in done[k].rows["check_result"]:
            if c["check_name"] == "Script read in full" and c["result"] == "LOOK":
                print(f"  LOOK {k}: {c['detail']}")
    if any(f["decision"] == "NOT DECIDED" for k in todo for f in done[k].rows["file_field"]):
        print("Fields without a decision are listed in check_result. Decide them in review_decisions.xlsx and run again.")


if __name__ == "__main__":
    try:
        main()
    except BuildError as e:
        sys.exit(f"Not loaded: {e}")
