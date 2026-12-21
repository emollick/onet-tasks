#!/usr/bin/env python3
"""ReplyDesk dry run, version 3.2

Runs a ReplyDesk autoreply file against an exported mailbox and shows what
would be sent. Nothing leaves your machine.

  python3 replay.py autoreply.json inbox.mbox accounts.csv -o results.csv
  python3 replay.py autoreply.json inbox.mbox accounts.csv -o results.csv --render out/
  python3 replay.py autoreply.json inbox.mbox accounts.csv --at 2026-01-20T09:00

--render writes every reply, filled in, as HTML and text.
--at     is the moment the replies go out (default 2026-01-16T17:00).

Needs Python 3.8 or later and nothing else. See the Admin Guide for the file format.
"""
import argparse, csv, html, json, mailbox, os, re, sys, unicodedata
from datetime import datetime
from email.header import decode_header, make_header
from email.utils import getaddresses, parsedate_to_datetime

OUR_DOMAIN = "harwoodbandandorchestra.com"
QUEUES = {"care", "billing", "repair", "school", "portal", "none"}
STATUSES = {"open", "solved", "closed"}
OPS = {"has", "has_all", "is", "starts", "ends", "exists", "before", "after", "pattern"}
DEFAULTS = {
    "reply_to_source": "from",
    "include_original": True,
    "envelope_sender": "mailbox",
    "max_replies_per_sender_24h": 0,
    "headers": {},
    "notices": [],
}
FORM_FIELDS = ("name", "email", "topic", "account", "message")


# ---------- text ----------
def norm(s):
    s = unicodedata.normalize("NFKD", str(s or ""))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub("['‘’]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def phrase_re(p):
    parts = []
    for w in norm(p).split(" "):
        star = w.endswith("*")
        w = w.rstrip("*")
        parts.append(re.escape(w) + (r"\w*" if star else ""))
    return re.compile(r"(?<!\w)" + r"\s".join(parts) + r"(?!\w)")


def has(text, p):
    return bool(phrase_re(p).search(norm(text)))


def card_number(text):
    for m in re.finditer(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)", text or ""):
        d = [int(c) for c in re.sub(r"\D", "", m.group())][::-1]
        if 13 <= len(d) <= 19 and (sum(d[0::2]) + sum(sum(divmod(2 * x, 10)) for x in d[1::2])) % 10 == 0:
            return True
    return False


def unquoted(body):
    out = []
    for line in body.splitlines():
        if line.startswith(">"):
            continue
        if re.match(r"^(On .+ wrote:|El .+ escribi\S+:|-{3,} ?Original Message ?-{3,})\s*$", line.strip()):
            break
        out.append(line)
    return "\n".join(out).strip()


# ---------- messages ----------
def hdr(msg, name):
    v = msg.get(name)
    return "" if v is None else re.sub(r"\s+", " ", str(make_header(decode_header(str(v))))).strip()


def addr(v):
    got = getaddresses([v]) if v else []
    return (got[0][0], got[0][1].lower()) if got else ("", "")


def body_of(msg):
    plain, rich, files = "", "", 0
    for part in msg.walk():
        if part.is_multipart():
            continue
        if part.get_filename():
            files += 1
            continue
        raw = part.get_payload(decode=True) or b""
        txt = raw.decode(part.get_content_charset() or "utf-8", "replace")
        if part.get_content_type() == "text/plain" and not plain:
            plain = txt
        elif part.get_content_type() == "text/html" and not rich:
            rich = txt
    if not plain and rich:
        plain = html.unescape(re.sub(r"<[^>]+>", " ", rich))
    return plain.replace("\r\n", "\n").strip(), files


def read_form(body):
    out = {k: "" for k in FORM_FIELDS}
    m = re.search(r"^Message:\s*(.*)\Z", body, re.S | re.M)
    if m:
        out["message"] = m.group(1).strip()
        body = body[: m.start()]
    for label, key in (("Name", "name"), ("Email", "email"), ("Topic", "topic"), ("Account number", "account")):
        m = re.search(r"^%s:[ \t]*(.*)$" % label, body, re.M)
        if m:
            out[key] = m.group(1).strip()
    return out


def load(mbox_path, acct_path):
    by_mail, by_no = {}, {}
    with open(acct_path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            by_no[r["account_no"]] = r
            by_mail.setdefault(r["email"].lower(), r)
    msgs = []
    for m in mailbox.mbox(mbox_path, create=False):
        d = {"_msg": m, "ticket": hdr(m, "X-ReplyDesk-Ticket"), "date": parsedate_to_datetime(hdr(m, "Date"))}
        d["from_name"], d["from"] = addr(hdr(m, "From"))
        d["reply_to_name"], d["reply_to"] = addr(hdr(m, "Reply-To"))
        d["from_domain"] = d["from"].split("@")[-1]
        d["to"], d["subject"] = hdr(m, "To"), hdr(m, "Subject")
        d["body"], d["attachments"] = body_of(m)
        d["body_new"] = unquoted(d["body"])
        d["form"] = read_form(d["body"]) if hdr(m, "X-Harwood-Form") else {k: "" for k in FORM_FIELDS}
        d["text"] = d["form"]["message"] if hdr(m, "X-Harwood-Form") else d["subject"] + "\n" + d["body_new"]
        acct, how = {}, "none"
        if d["from"] in by_mail:
            acct, how = by_mail[d["from"]], "from"
        elif d["reply_to"] in by_mail:
            acct, how = by_mail[d["reply_to"]], "reply_to"
        else:
            m2 = re.search(r"\bHB[- ]?(\d{6})\b", d["body_new"] + " " + d["subject"], re.I)
            if m2 and "HB-" + m2.group(1) in by_no:
                acct, how = by_no["HB-" + m2.group(1)], "account_number"
        d["account"] = dict(acct, match=how)
        msgs.append(d)
    return sorted(msgs, key=lambda x: x["date"])


# ---------- rules ----------
def value(d, field):
    if field.startswith("header:"):
        return hdr(d["_msg"], field[7:])
    if field.startswith("account."):
        return d["account"].get(field[8:], "")
    if field.startswith("form."):
        return d["form"].get(field[5:], "")
    if field == "attachments":
        return str(d["attachments"])
    return d[field]


def test(d, c):
    for g in ("all", "any", "none"):
        if g in c:
            res = [test(d, x) for x in c[g]]
            ok = all(res) if g == "all" else any(res) if g == "any" else not any(res)
            if not ok:
                return False
    if "field" not in c:
        return True
    v = value(d, c["field"])
    for op in OPS & set(c):
        want = c[op]
        many = want if isinstance(want, list) else [want]
        if op == "has":
            ok = any(has(v, w) for w in many)
        elif op == "has_all":
            ok = all(has(v, w) for w in many)
        elif op == "is":
            ok = norm(v) in [norm(w) for w in many]
        elif op == "starts":
            ok = any(norm(v).startswith(norm(w)) for w in many)
        elif op == "ends":
            ok = any(norm(v).endswith(norm(w)) for w in many)
        elif op == "exists":
            ok = bool(v) == bool(want)
        elif op == "before":
            ok = bool(v) and v < want
        elif op == "after":
            ok = bool(v) and v > want
        else:
            ok = card_number(v) if want == "card_number" else False
        if not ok:
            return False
    return True


def check(cfg, base):
    errs = []
    fields = {"from", "from_name", "from_domain", "reply_to", "to", "subject", "body", "body_new", "text", "attachments"}

    def cond(c, where):
        extra = set(c) - OPS - {"field", "all", "any", "none"}
        if extra:
            errs.append("%s: unknown condition key %s" % (where, ", ".join(sorted(extra))))
        for g in ("all", "any", "none"):
            for x in c.get(g, []):
                cond(x, where)
        f = c.get("field")
        if f and f not in fields and not f.startswith(("header:", "account.", "form.")):
            errs.append("%s: unknown field %s" % (where, f))
        if f and not OPS & set(c):
            errs.append("%s: condition on %s has no test" % (where, f))

    for k in cfg.get("settings", {}):
        if k not in DEFAULTS:
            errs.append("settings: unknown setting %s" % k)
    for tid, t in cfg.get("templates", {}).items():
        for k in ("html_file", "text_file"):
            if t.get(k) and not os.path.isfile(os.path.join(base, t[k])):
                errs.append("template %s: %s not found" % (tid, t[k]))
        if not t.get("subject"):
            errs.append("template %s: no subject" % tid)
    seen = set()
    for i, r in enumerate(cfg.get("rules", []), 1):
        rid = r.get("id") or "rule %d" % i
        if rid in seen:
            errs.append("%s: id used twice" % rid)
        seen.add(rid)
        cond(r.get("when", {}), rid)
        th = r.get("then", {})
        if th.get("send") and th["send"] not in cfg.get("templates", {}):
            errs.append("%s: no template called %s" % (rid, th["send"]))
        if th.get("queue", "care") not in QUEUES:
            errs.append("%s: unknown queue %s" % (rid, th["queue"]))
        if th.get("status", "open") not in STATUSES:
            errs.append("%s: unknown status %s" % (rid, th["status"]))
    return errs


# ---------- sending ----------
def fields_for(d, name, cfg, at):
    acct = d["account"]
    first = acct.get("first") or d["form"]["name"].split(" ")[0] or name.split(" ")[0]
    vals = {"customer.first_name": first, "customer.email": d["form"]["email"] or d["from"],
            "ticket.id": d["ticket"], "ticket.subject": d["subject"]}
    vals.update({"account." + k: v for k, v in acct.items()})
    live = [n for n in cfg["settings"]["notices"] if n["from"] <= at.strftime("%Y-%m-%d") <= n["until"]]
    vals["notice.en"] = " ".join(n.get("en", "") for n in live).strip()
    vals["notice.es"] = " ".join(n.get("es", "") for n in live).strip()
    return vals


def fill(s, vals, esc=False):
    def sub(m):
        key, _, alt = m.group(1).partition("|")
        v = vals.get(key.strip(), "") or alt.strip()
        return html.escape(v) if esc else v
    return re.sub(r"\{\{\s*(.*?)\s*\}\}", sub, s)


def part(t, kind, base):
    if t.get(kind + "_file"):
        with open(os.path.join(base, t[kind + "_file"]), encoding="utf-8") as f:
            return f.read()
    return t.get(kind, "")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config"), ap.add_argument("mailbox"), ap.add_argument("accounts")
    ap.add_argument("-o", "--out", default="results.csv")
    ap.add_argument("--render", metavar="DIR")
    ap.add_argument("--at", default="2026-01-16T17:00")
    a = ap.parse_args()
    with open(a.config, encoding="utf-8") as f:
        cfg = json.load(f)
    base = os.path.dirname(os.path.abspath(a.config))
    errs = check(cfg, base)
    if errs:
        sys.exit("This file will not import:\n  " + "\n  ".join(errs))
    cfg["settings"] = dict(DEFAULTS, **cfg.get("settings", {}))
    at, st = datetime.fromisoformat(a.at), cfg["settings"]
    if a.render:
        os.makedirs(a.render, exist_ok=True)
    sent, rows, tally = {}, [], {}
    for d in load(a.mailbox, a.accounts):
        rule = next((r for r in cfg["rules"] if test(d, r.get("when", {}))), None)
        then = rule.get("then", {}) if rule else {}
        tid, note, name, to = then.get("send") or "", "", "", ""
        if tid:
            use_rt = st["reply_to_source"] == "reply_to" and d["reply_to"]
            name, to = (d["reply_to_name"], d["reply_to"]) if use_rt else (d["from_name"], d["from"])
            cap = st["max_replies_per_sender_24h"]
            if not to:
                tid, note = "", "no address to reply to"
            elif cap and sent.get(to, 0) >= cap:
                tid, note = "", "held: sender limit reached"
            else:
                sent[to] = sent.get(to, 0) + 1
                if to.endswith("@" + OUR_DOMAIN):
                    note = "goes to our own domain"
        if tid and a.render:
            t, vals = cfg["templates"][tid], fields_for(d, name, cfg, at)
            stem = os.path.join(a.render, "%s_%s" % (d["ticket"], tid))
            txt = fill(part(t, "text", base), vals)
            rich = fill(part(t, "html", base), vals, True)
            if st["include_original"]:
                txt += "\n\n--- Your message ---\n" + d["body"]
                rich += "<hr><pre>" + html.escape(d["body"]) + "</pre>" if rich else ""
            head = "To: %s\nSubject: %s\n" % (to, fill(t["subject"], vals))
            head += "".join("%s: %s\n" % kv for kv in st["headers"].items())
            with open(stem + ".txt", "w", encoding="utf-8") as f:
                f.write(head + "\n" + txt)
            if rich:
                with open(stem + ".html", "w", encoding="utf-8") as f:
                    f.write(rich)
        row = {"ticket": d["ticket"], "received": d["date"].strftime("%Y-%m-%d %H:%M"), "from": d["from"],
               "subject": d["subject"], "rule": rule["id"] if rule else "(no rule matched)", "template_sent": tid,
               "sent_to": to if tid else "", "queue": then.get("queue", "care"), "status": then.get("status", "open"),
               "priority": then.get("priority", "normal"), "account_match": d["account"]["match"], "note": note}
        rows.append(row)
        k = (row["rule"], tid or "-", row["queue"], row["status"])
        tally[k] = tally.get(k, 0) + 1
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader(), w.writerows(rows)
    print("%d messages, %d replies would be sent\n" % (len(rows), sum(1 for r in rows if r["template_sent"])))
    print("%-30s %-22s %-8s %-7s %s" % ("rule", "template sent", "queue", "status", "count"))
    for k, n in sorted(tally.items(), key=lambda x: -x[1]):
        print("%-30s %-22s %-8s %-7s %d" % (k + (n,)))


if __name__ == "__main__":
    main()
