#!/usr/bin/env python3
"""
camas_match.py - decides LINK, NEW or HOLD for every Camas Drug (ScriptLine) profile
and writes the Northgate load file (NCS-LOAD-4.2) and the reviewers' worklist.

    python camas_match.py --in inputs --out output

See README_matching_program.md for the February 5 run. Rules that a pharmacist or
analyst may want to change are in the SETTINGS section. Needs Python 3.8+ and openpyxl.
"""
import argparse, csv, datetime as dt, os, re, sys
from collections import Counter, defaultdict

# ============================================================ SETTINGS ======
OPENING_DAY = dt.date(2026, 2, 8)
REVIEW_MINUTES = 2400          # D. Wells, 9 Jan: 40 hours in total
RESERVE_MINUTES = 240          # kept back for overruns and for profiles that first appear in the 5 Feb extract
HOLD_TIERS = (1, 2)            # lock and review before opening: 1 high-risk medicine, 2 other regular medicine.
                               # 3 low-risk medicine only and 4 no active prescription are loaded as NEW and followed up.
MIN_DUPLICATE, MIN_MIXED = 40, 120     # PHS-204 section 6

# C07 (Jerome) was moved onto ScriptLine during 2014 with day and month reversed.
# Last profile proved reversed: added 2014-03-04. First proved correct: 2014-11-12.
C07_REVERSED_UNTIL = dt.date(2014, 3, 4)
C07_CORRECT_FROM = dt.date(2014, 11, 12)

UNKNOWN_DOB = '1900-01-01'
PERSON_PLANS = {'IDMCD', 'ORMCD', 'PDPA', 'PDPB'}      # number belongs to one person
PERSON_CODE_SHIFT = 1                                  # ScriptLine 00 = RxCentral 01

# Order of work. A locked or split record does most harm with these drugs.
HIGH_RISK = ('WARFARIN', 'APIXABAN', 'RIVAROXABAN', 'DABIGATRAN', 'ENOXAPARIN', 'INSULIN',
             'DIGOXIN', 'LITHIUM', 'TACROLIMUS', 'CYCLOSPORINE', 'MYCOPHENOLATE', 'METHOTREXATE',
             'LEVETIRACETAM', 'LAMOTRIGINE', 'PHENYTOIN', 'CARBAMAZEPINE', 'VALPRO', 'PHENOBARBITAL',
             'THEOPHYLLINE', 'CLOZAPINE', 'AMIODARONE', 'FLECAINIDE')
LOW_RISK = ('FLUTICASONE', 'CETIRIZINE', 'TRIAMCINOLONE', 'NYSTATIN', 'HYDROCORTISONE', 'DOCUSATE',
            'FERROUS', 'OMEPRAZOLE', 'LORATADINE')

# PR-12 confidential communications: wording that protects an address or phone.
PRIVACY = re.compile(r'PR-?12|CONF(IDENTIAL)?\.? COMM|CONFIDENTIALITY|SUBSTITUTE ADDRESS|NOT RESIDENCE'
                     r'|DO NOT (CALL|MAIL|CONTACT|USE ANY OTHER)|NOT SAFE|SAFETY ISSUE|- SAFETY'
                     r'|NOTHING SENT TO|NOT TO KNOW|USE (THIS )?ADDR', re.I)
PRIVACY_ENDED = re.compile(r'REVOKED|RESCINDED|WITHDRAWN|CANCELL?ED|NO LONGER', re.I)
# Wider net: printed for a person to read when PRIVACY did not recognise the note.
PRIVACY_WORDS = re.compile(r'CONF|PRIVA|SAFE|ADDR|RESIDEN|HOME|SPOUSE|REVOK|DO NOT|SECRE|SHELTER|RESTRAIN', re.I)
PRIVACY_READ_OK = {'DO NOT AUTO-REFILL', 'OK TO LEAVE DETAILED VM AT HOME # PER PT', 'PRIVATE INS CARD COPIED 4/2021'}

NICKNAMES = [g.split() for g in '''
ABIGAIL ABBY|ALEXANDER ALEX|ALEXANDRA ALEX ALEXA|ANDREW ANDY DREW|ANTHONY TONY|BARBARA BARB|BENJAMIN BEN
BRADLEY BRAD|CATHERINE CATHY KATE KATIE|KATHERINE KATHY KATE KATIE|KATHLEEN KATHY KATIE|CHARLES CHUCK CHARLIE
CHRISTINA CHRIS TINA CHRISTY|CHRISTINE CHRIS CHRISTY|CHRISTOPHER CHRIS|CYNTHIA CINDY|DANIEL DAN DANNY
DAVID DAVE|DEBORAH DEB DEBBIE|DONALD DON|DOUGLAS DOUG|EDWARD ED EDDIE|ELIZABETH BETH LIZ BETTY BETSY LIZZIE
EMILY EM|GREGORY GREG|JACOB JAKE|JACQUELINE JACKIE|JAMES JIM JIMMY|JEFFREY JEFF|JENNIFER JEN JENNY|JESSICA JESS
JOHN JACK JOHNNY|JONATHAN JON|JOSEPH JOE JOEY|JOSHUA JOSH|JUDITH JUDY|KENNETH KEN KENNY|KIMBERLY KIM
LAWRENCE LARRY|LEONARD LEN|MARGARET PEGGY MAGGIE MEG|MATTHEW MATT|MEGAN MEG|MICHAEL MIKE|NATHAN NATE|NATHANIEL NATE
NICHOLAS NICK|PAMELA PAM|PATRICIA PAT PATTY TRISH|PATRICK PAT|PETER PETE|RAYMOND RAY|REBECCA BECKY BECCA
RICHARD RICK DICK RICH|ROBERT BOB ROB BOBBY|RONALD RON RONNIE|RUSSELL RUSS|SAMANTHA SAM|SAMUEL SAM|SANDRA SANDY
STEPHANIE STEPH|STEPHEN STEVE|STEVEN STEVE|SUSAN SUE SUSIE|THEODORE TED|THOMAS TOM TOMMY|TIMOTHY TIM
TIFFANY TIFF|VICTORIA VICKY TORI|VINCENT VINCE|WILLIAM BILL WILL BILLY|ZACHARY ZACH ZACK|SEAN SHAWN SHAUN
'''.replace('\n', '|').strip('|').split('|')]
NICK = defaultdict(set)
for _g in NICKNAMES:
    for _n in _g[1:]:
        NICK[_g[0]].add(_n); NICK[_n].add(_g[0])
for _a in ('SEAN', 'SHAWN', 'SHAUN'):
    NICK[_a] |= {'SEAN', 'SHAWN', 'SHAUN'} - {_a}

INPUTS = ['rxcentral_patients', 'rxcentral_coverage', 'rxcentral_allergies', 'rxcentral_active_rx',
          'scriptline_patients', 'scriptline_coverage', 'scriptline_allergies', 'scriptline_active_rx']
LOAD_COLUMNS = ['PAT_NO', 'ACTION', 'ENT_ID', 'MASTER_PAT_NO', 'DEMOG_SRC', 'ALLERGY_ACT',
                'DOB_LOAD', 'DOB_VERIFY', 'REASON']
NO_ALLERGY = {'NKA', 'NKDA'}

# ====================================================== READ AND CLEAN ======
def read(folder, name):
    path = os.path.join(folder, name + '.csv')
    with open(path, newline='', encoding='utf-8-sig') as f:
        return [{k: (v or '').strip() for k, v in r.items()} for r in csv.DictReader(f)]

def number(x, default):
    return int(x) if x.isdigit() else default

def us_date(x):                                   # MM/DD/YYYY -> YYYY-MM-DD
    return f'{x[6:10]}-{x[0:2]}-{x[3:5]}' if x else ''

def reverse_day_month(d):
    return f'{d[:4]}-{d[8:10]}-{d[5:7]}'

ABBREV = dict(NORTH='N', SOUTH='S', EAST='E', WEST='W', STREET='ST', AVENUE='AVE', ROAD='RD', DRIVE='DR',
              COURT='CT', LANE='LN', PLACE='PL', BOULEVARD='BLVD', CIRCLE='CIR', TRAIL='TRL', PARKWAY='PKWY')
def clean_address(a):
    words = [ABBREV.get(w, w) for w in a.upper().replace('.', '').replace(',', ' ').replace('#', ' # ').split()]
    return ' '.join(w for w in words if w not in ('APT', 'UNIT', 'STE', '#'))

def split_name(text):                             # LAST [SUFFIX], FIRST [MIDDLE]
    last, _, rest = text.upper().partition(',')
    lw, rw = last.split(), rest.split()
    suffix = lw.pop() if len(lw) > 1 and lw[-1] in ('JR', 'SR', 'II', 'III', 'IV') else ''
    if len(rw) > 2 and rw[-1] in ('JR', 'SR', 'II', 'III', 'IV'):
        suffix = rw.pop()
    return ' '.join(lw), (rw[0] if rw else ''), ' '.join(rw[1:]), suffix

def member_key(plan, number):                     # Idaho Medicaid: RxCentral pads to 10 digits, ScriptLine to 8
    return plan + ':' + (number.lstrip('0') if plan == 'IDMCD' else number.upper())

class Person:
    """One profile from either system, in one common form."""
    def __init__(p, side, pid):
        p.side, p.id = side, pid
        p.cover = None; p.allergies = []; p.rx = []; p.flags = set(); p.mixed = False
        p.alias_last, p.alias_first, p.middles, p.dobs, p.erx_dobs = set(), set(), set(), set(), set()

def load_people(folder):
    d = {n: read(folder, n) for n in INPUTS}
    E, S = {}, {}
    for r in d['rxcentral_patients']:
        if r.get('STATUS', 'A') != 'A':
            continue
        p = E[r['ENT_ID']] = Person('E', r['ENT_ID'])
        p.last, p.first, p.mid, p.suffix = r['LAST_NAME'].upper(), r['FIRST_NAME'].upper(), r['MIDDLE'].upper(), r['SUFFIX'].upper()
        p.raw_dob = p.dob = r['DOB']; p.sex = r['SEX']; p.zip = r['ZIP'][:5]
        p.address = (r['ADDR1'] + ' ' + r['ADDR2']).strip(); p.city = r['CITY']; p.store = r['HOME_STORE']
        p.phone = re.sub(r'\D', '', r['PHONE'])[-10:]; p.updated = r['DEMOG_UPDATED']; p.note = r['COMMENT']
        p.added = r['CREATED_DT']
    for r in d['scriptline_patients']:
        if r['PAT_NO'] in S:
            sys.exit(f"PAT_NO {r['PAT_NO']} appears twice in scriptline_patients.csv")
        p = S[r['PAT_NO']] = Person('S', r['PAT_NO'])
        p.last, p.first, p.mid, p.suffix = split_name(r['PT_NAME'])
        p.raw_dob = p.dob = us_date(r['BIRTH_DT']) or UNKNOWN_DOB; p.sex = r['SEX']
        p.address = r['ADDRESS']; p.zip = re.findall(r'\d{5}', r['CITY_ST_ZIP'])[-1] if re.findall(r'\d{5}', r['CITY_ST_ZIP']) else ''
        p.city = r['CITY_ST_ZIP'][:-9].strip(); p.store = r['STORE']
        p.phone = re.sub(r'\D', '', r['PHONE'])[-10:]; p.updated = us_date(r['LAST_UPD']); p.note = r['NOTES']
        p.added = us_date(r['ADD_DT'])
    for n in INPUTS[5:]:                           # rows that belong to no patient are reported, not guessed at
        stray = [r for r in d[n] if r['PAT_NO'] not in S]
        if stray: print(f'WARNING: {len(stray)} rows in {n}.csv have no patient and were ignored')
        d[n] = [r for r in d[n] if r['PAT_NO'] in S]
    for r in d['rxcentral_coverage']:
        if r['ENT_ID'] in E and r.get('PRIORITY', '1') == '1':
            E[r['ENT_ID']].cover = (r['PLAN_CD'], member_key(r['PLAN_CD'], r['MEMBER_ID']), number(r['PERSON_CD'], 1))
    for r in d['scriptline_coverage']:
        S[r['PAT_NO']].cover = (r['PLAN'], member_key(r['PLAN'], r['CARDHOLDER_ID']), number(r['PERS_CD'], 0) + PERSON_CODE_SHIFT)
    for r in d['rxcentral_allergies']:
        if r['ENT_ID'] in E: E[r['ENT_ID']].allergies.append(r['ALLERGEN_CD'])
    for r in d['scriptline_allergies']:
        S[r['PAT_NO']].allergies.append(r['ALG_CD'])
    for r in d['rxcentral_active_rx']:
        if r['ENT_ID'] in E:
            E[r['ENT_ID']].rx.append(dict(no=r['RX_NO'], drug=r['DRUG'], days=r['DAYS_SUPPLY'], last=r['LAST_FILL'],
                                          md=r['PRESCRIBER'], ename=r['ERX_PT_NAME'], edob=r['ERX_PT_DOB']))
    for r in d['scriptline_active_rx']:
        S[r['PAT_NO']].rx.append(dict(no=r['RX_NO'], drug=r['DRUG'], days=r['DAYS'], last=us_date(r['LAST_FILL']),
                                      md=r['PRESCRIBER'], ename=r['ERX_PT_NAME'], edob=us_date(r['ERX_PT_DOB'])))
    for p in list(E.values()) + list(S.values()):
        prepare(p)
    return E, S, d

def prepare(p):
    """Work out the birth date(s) to match on, names used by prescribers, and whether two people share the profile."""
    p.addr_key = clean_address(p.address) + '|' + p.zip if p.address else ''
    p.private = bool(PRIVACY.search(p.note)) and not PRIVACY_ENDED.search(p.note)
    p.erx_dobs = {x['edob'] for x in p.rx if x['edob']}
    p.dob_basis = 'as recorded'
    if p.side == 'S' and p.store == 'C07' and p.raw_dob != UNKNOWN_DOB and p.raw_dob[8:] <= '12':
        added, turned = dt.date.fromisoformat(p.added), reverse_day_month(p.raw_dob)
        if turned != p.raw_dob:
            if added <= C07_REVERSED_UNTIL:
                p.dob, p.dob_basis = turned, 'C07 day/month corrected'
            elif added < C07_CORRECT_FROM:
                p.flags.add('C07 2014'); p.dobs.add(turned)
                if p.erx_dobs == {turned}:
                    p.dob, p.dob_basis = turned, 'C07 day/month corrected'
    if p.dob == UNKNOWN_DOB:
        if len(p.erx_dobs) == 1:
            p.dob, p.dob_basis = next(iter(p.erx_dobs)), 'from e-prescription'
        elif len(p.erx_dobs) > 1:
            p.mixed = True
    else:
        other = p.erx_dobs - {p.dob}
        if len(other) == 1 and p.dob not in p.erx_dobs and near_dob(p.dob, next(iter(other))):
            p.dobs.add(p.dob); p.dob, p.dob_basis = next(iter(other)), 'from e-prescription'   # mis-keyed at the counter
        elif other:
            p.mixed = True
    if p.dob != UNKNOWN_DOB:
        p.dobs.add(p.dob)
    if p.mid: p.middles.add(p.mid[0])
    for x in p.rx:
        if x['ename'] and x['edob'] in p.dobs:
            l, f, m, _ = split_name(x['ename'])
            if not (f == p.first or first_match(p.first, f) in ('same', 'nick', 'typo', 'initial') or similar(p.first, f, 2)):
                p.mixed = True                    # another first name on this profile's prescriptions
                continue
            p.alias_last.add(l); p.alias_first.add(f)
            if m: p.middles.add(m[0])
    if p.mixed:
        p.dobs = {d for d in p.dobs if d == p.raw_dob} or p.dobs

# =========================================================== COMPARING ======
def edits(a, b):
    """Single-letter slips: insert, drop, change or swap neighbours."""
    prev2, prev = None, list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            v = min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (ca != cb))
            if i > 1 and j > 1 and ca == b[j - 2] and a[i - 2] == cb:
                v = min(v, prev2[j - 2] + 1)
            cur.append(v)
        prev2, prev = prev, cur
    return prev[-1]

def similar(a, b, n=1):
    return abs(len(a) - len(b)) <= n and min(len(a), len(b)) >= 3 and edits(a, b) <= n

def first_match(a, b):
    if a == b: return 'same'
    if not a or not b: return 'no'
    if len(a) == 1 or len(b) == 1: return 'initial' if a[0] == b[0] else 'no'
    if b in NICK[a]: return 'nick'
    return 'typo' if similar(a, b) else 'no'

def keying_slip(a, b):
    """A doubled letter or two neighbours swapped (NICCHOLAS, BRAIN). JAYDEN / JAYLEN and BRADEN / BRAYDEN are not slips."""
    if len(a) == len(b):
        return sorted(a) == sorted(b) and edits(a, b) == 1
    s, l = sorted((a, b), key=len)
    return len(l) == len(s) + 1 and any(l[i] == l[i + 1] and l[:i] + l[i + 1:] == s for i in range(len(s)))

def last_match(a, b):
    ja, jb = re.sub(r"[ '\-]", '', a), re.sub(r"[ '\-]", '', b)
    if ja == jb: return 'same'
    ta, tb = set(re.split(r'[ \-]', a)), set(re.split(r'[ \-]', b))
    if (len(ta) > 1 or len(tb) > 1) and ta & tb: return 'part'         # two-surname names entered differently
    if similar(ja, jb) or (min(len(ja), len(jb)) >= 6 and similar(ja, jb, 2)): return 'typo'
    return 'no'

def near_dob(a, b):
    """One keying slip apart: one digit, one or ten years, or only the day differs."""
    if a == b or UNKNOWN_DOB in (a, b): return False
    years = abs(int(a[:4]) - int(b[:4]))
    return (sum(x != y for x, y in zip(a, b)) == 1 or (a[5:] == b[5:] and years in (1, 10)) or a[:7] == b[:7])

def jan1(d): return d[5:] == '01-01'

class Verdict:
    def __init__(v, answer, rule, why): v.answer, v.rule, v.why = answer, rule, why

def compare(a, b, known_firsts):
    """SAME, DIFFERENT or UNSURE for two profiles. The reasons are in `why`."""
    firsts_a, firsts_b = {a.first} | a.alias_first, {b.first} | b.alias_first
    fm = min((first_match(x, y) for x in firsts_a for y in firsts_b), key='same nick typo initial no'.split().index)
    if fm == 'typo' and not any(keying_slip(x, y) for x in firsts_a for y in firsts_b) or \
            fm == 'typo' and a.first in known_firsts and b.first in known_firsts:
        fm = 'close'                              # JAYDEN / JAYLEN: perhaps two real names
    lasts_a, lasts_b = {a.last} | a.alias_last, {b.last} | b.alias_last
    lm = min((last_match(x, y) for x in lasts_a for y in lasts_b), key='same part typo no'.split().index)
    surname_bridge = lm != 'no' and last_match(a.last, b.last) == 'no'
    dob = 'unknown' if not a.dobs or not b.dobs else 'same' if a.dobs & b.dobs else \
          'near' if any(near_dob(x, y) for x in a.dobs for y in b.dobs) else 'no'
    common_dob = dob == 'same' and all(jan1(x) for x in a.dobs & b.dobs)
    addr = bool(a.addr_key) and a.addr_key == b.addr_key
    phone = bool(a.phone) and a.phone == b.phone
    contact = addr or phone
    mid = 'same' if a.middles & b.middles else 'differ' if a.middles and b.middles else 'blank'
    sex = {a.sex, b.sex} == {'M', 'F'}
    person_id = sibling = other_id = other_family = False
    if a.cover and b.cover:
        (pa, ka, ca), (pb, kb, cb) = a.cover, b.cover
        if ka == kb:
            person_id, sibling = ca == cb or pa in PERSON_PLANS, ca != cb and pa not in PERSON_PLANS
        elif pa == pb and pa in PERSON_PLANS:
            other_id = True
        elif pa == pb:
            other_family = True                   # same commercial plan, another policy: may only mean a new job
    name_ok = fm in ('same', 'nick', 'typo', 'close') and lm != 'no'
    V = Verdict

    # --- evidence that they are two people
    if sibling:
        return V('UNSURE', 'S0', 'Same family number and name but different person codes') if fm == 'same' and dob == 'same' \
            else V('DIFFERENT', 'D1', 'Same family number, different person code')
    if other_id and not (contact and dob == 'same' and name_ok and not common_dob):
        return V('DIFFERENT', 'D2', 'Different Medicaid or Medicare numbers')
    if fm == 'no' and not (person_id and dob == 'same' and similar(a.first, b.first, 2)):
        return V('DIFFERENT', 'D3', 'First names differ')
    if dob == 'no':
        if person_id and name_ok:
            return V('UNSURE', 'U7', 'Same plan number and name but birth dates do not agree')
        return V('DIFFERENT', 'D4', 'Birth dates differ')
    if sex and not person_id:
        return V('DIFFERENT', 'D5', 'Sex differs') if not (name_ok and contact) else V('UNSURE', 'U6', 'Sex differs')
    if other_id or (mid == 'differ' and not person_id):
        strong = dob == 'same' and name_ok and contact
        return V('UNSURE', 'U6', 'Middle initials differ' if not other_id else 'Medicaid or Medicare numbers differ') if strong \
            else V('DIFFERENT', 'D6', 'Middle initials differ')

    # --- evidence that they are one person
    bridge = ', new surname' if surname_bridge or lm == 'no' else ''
    if person_id and lm != 'no' and dob in ('same', 'near', 'unknown'):
        how = {'same': 'birth date', 'near': 'birth date one slip off', 'unknown': 'Camas birth date blank'}[dob]
        if fm == 'initial': return V('SAME', 'L1', 'Same plan number and person code; ' + how)
        return V('SAME', 'L1', f'Same plan no., person code, name; {how}{bridge}')
    if person_id and lm == 'no' and dob == 'same' and fm in ('same', 'nick'):
        return V('SAME', 'L2', 'Same plan no., person, first name, DOB; new surname')
    if lm == 'no':
        if dob == 'same' and fm == 'same' and addr and phone:
            return V('SAME', 'L2', 'Same first name, DOB, address, phone; new surname')
        return V('DIFFERENT', 'D7', 'Surnames differ')
    if fm == 'initial':
        return V('UNSURE', 'U4', 'First name is only an initial') if dob != 'near' and contact else V('DIFFERENT', 'D8', 'Too little in common')
    if fm == 'close':
        return V('UNSURE', 'U5', 'Two similar first names') if dob == 'same' and contact else V('DIFFERENT', 'D8', 'Too little in common')
    if dob == 'unknown':
        return V('UNSURE', 'U3', 'Birth date blank') if contact or (a.zip == b.zip and mid == 'same') else V('DIFFERENT', 'D8', 'Too little in common')
    if dob == 'same':
        if contact:
            what = ', address and phone' if addr and phone else ' and address' if addr else ' and phone'
            return V('SAME', 'L3', f'Same name, birth date{what}{bridge}')
        if not common_dob and fm in ('same', 'nick') and lm in ('same', 'part'):
            if mid == 'same':
                return V('SAME', 'L4', f'Same name, middle initial, birth date{bridge}')
            if a.zip == b.zip:
                return V('SAME', 'L5', f'Same full name, birth date and ZIP{bridge}')
        return V('UNSURE', 'U1' if common_dob else 'U5',
                 'Name and January 1 birth date agree; nothing else does' if common_dob else 'Only name and birth date agree')
    # dob == 'near'
    if any(jan1(x) for x in a.dobs | b.dobs):
        return V('UNSURE', 'U2', 'January 1 birth dates differ slightly') if contact else V('DIFFERENT', 'D4', 'Birth dates differ')
    if addr and phone and fm == 'same' and not other_family:
        return V('SAME', 'L6', 'Same name, address, phone; birth date one slip apart')
    if contact or (a.zip == b.zip and mid == 'same'):
        return V('UNSURE', 'U2', 'Birth dates are one slip apart')
    return V('DIFFERENT', 'D4', 'Birth dates differ')

def search_keys(p):
    k = set()
    l2, f2 = p.last[:2], p.first[:1]
    lasts = {re.sub(r"[ '\-]", '', x) for x in {p.last} | p.alias_last}
    for d in p.dobs:
        k |= {('dz', d, p.zip), ('dl', d, l2), ('df', d, p.first[:2])} | {('dx', d, x) for x in lasts}
        if p.phone: k.add(('dp', d, p.phone))
    k |= {('nz', x, p.first[:3], p.zip) for x in lasts}
    if p.phone: k.add(('pf', p.phone, f2))
    if p.addr_key: k.add(('af', p.addr_key, f2))
    if p.cover: k.add(('c', p.cover[1]))
    return k

# ============================================================ DECIDING ======
class Row:
    def __init__(r, pat):
        r.pat, r.action, r.ent, r.master, r.demog, r.allergy, r.dob, r.verify, r.reason = pat, '', '', '', '', '', '', '', ''
        r.kind = ''; r.question = ''; r.candidates = []; r.others = []; r.settle = ''; r.rule = ''
    def out(r):
        return [r.pat, r.action, r.ent, r.master, r.demog, r.allergy, r.dob, r.verify, r.reason[:60]]

def find_pairs(S, E):
    index = defaultdict(list)
    for p in list(E.values()) + list(S.values()):
        for k in search_keys(p): index[k].append(p)
    counts = Counter(p.first for p in E.values())
    known = {n for n, c in counts.items() if c >= 2} | {n for x in NICKNAMES for n in x}
    pairs, seen = defaultdict(dict), set()
    for group in index.values():
        ss = [p for p in group if p.side == 'S']
        for a in ss:
            for b in group:
                if a is b or (a.id, b.id) in seen: continue
                seen.add((a.id, b.id))
                pairs[a.id][b.id] = compare(a, b, known)
    return pairs, known

def decide(S, E, decisions, minutes):
    pairs, known = find_pairs(S, E)
    rows = {s: Row(s) for s in S}
    everyone = {**S, **E}
    unsure, same = defaultdict(list), defaultdict(list)
    for a, others in pairs.items():
        for b, v in others.items():
            if v.answer == 'SAME': same[a].append((b, v))
            elif v.answer == 'UNSURE': unsure[a].append((b, v))

    # 1. Groups of profiles for one person. Profiles holding two people stay out of every group.
    parent = {s: s for s in S}
    def top(x):
        while parent[x] != x: x = parent[x]
        return x
    held = {s for s in S if S[s].mixed}
    for s in S:
        if s in held: continue
        for b, v in same[s]:
            if b in S and b not in held and s in {x for x, _ in same[b]}:
                parent[top(b)] = top(s)
    groups = defaultdict(list)
    for s in S: groups[top(s)].append(s)

    ambiguous, merges = {}, {}
    for members in groups.values():
        targets = defaultdict(list)
        for s in members:
            for b, v in same[s]:
                if b in E: targets[b].append((s, v))
        clash = [(s, b) for s in members for b in targets if b in pairs[s] and pairs[s][b].answer == 'DIFFERENT'] + \
                [(s, t) for s in members for t in members if t in pairs[s] and pairs[s][t].answer == 'DIFFERENT'] + \
                [(a, b) for a in targets for b in targets if a < b and compare(E[a], E[b], known).answer == 'DIFFERENT']
        for s in members: rows[s].others = [m for m in members if m != s]
        if any(S[s].mixed for s in members):
            s = members[0]; r = rows[s]
            r.kind, r.candidates = 'MIXED', sorted(targets, key=lambda t: -len(E[t].rx)) or [b for b, _ in unsure[s] if b in E]
            ambiguous[s] = r; continue
        if clash or any(E[t].mixed for t in targets):
            for s in members:
                r = rows[s]; r.kind, r.candidates = 'CONFLICT', sorted(targets)
                r.question = 'The evidence points both ways'; ambiguous[s] = r
            continue
        if targets:
            # More than one RxCentral profile for this person: use the one in active use, list the rest for merging.
            pick = sorted(targets, key=lambda t: (-len(E[t].rx), -len(set(E[t].allergies) - NO_ALLERGY),
                                                 [-int(x) for x in E[t].updated.split('-')], t))[0]
            for t in targets:
                if t != pick: merges[(pick, t)] = members[0]
            for s in members:
                r = rows[s]; v = pairs[s].get(pick)
                if not v or v.answer != 'SAME':      # reached through another Camas or RxCentral profile
                    via = next((m for m in members if m != s and pairs[m].get(pick) and pairs[m][pick].answer == 'SAME'), None)
                    v = Verdict('SAME', 'L7', f'Same patient as {via}, linked on fuller evidence' if via else 'Same patient through duplicate profile')
                r.action, r.ent, r.reason, r.rule = 'LINK', pick, v.why, v.rule
            continue
        doubts = {}
        for s in members:
            for b, v in unsure[s]:
                if b in E: doubts.setdefault(b, (s, v))
        if doubts:
            lead = max(members, key=lambda s: (len(S[s].rx), S[s].updated))
            r = rows[lead]; r.kind = next(iter(doubts.values()))[1].rule
            r.candidates = sorted(doubts); r.question = next(iter(doubts.values()))[1].why
            ambiguous[lead] = r
            for s in members:
                if s != lead: rows[s].master = lead; rows[s].rule = 'PENDING'
            continue
        lead = max(members, key=lambda s: (S[s].dob != UNKNOWN_DOB, S[s].updated, s))
        rows[lead].action, rows[lead].reason, rows[lead].rule = 'NEW', 'No matching RxCentral profile', 'N1'
        different = [(b, v) for b, v in pairs[lead].items() if b in E and v.rule in ('D1', 'D2') and dob_alike(S[lead], E[b])
                     and (v.rule == 'D1' or S[lead].first == E[b].first)]
        if different:
            rows[lead].reason = {'D1': 'Twin or sibling: same family no., other person code',
                                 'D2': 'Same name and DOB but different Medicaid or Medicare number'}[different[0][1].rule]
            rows[lead].rule = different[0][1].rule
            rows[lead].candidates = [b for b, _ in different]
        for s in members:
            if s != lead:
                v = pairs[s].get(lead)
                rows[s].action, rows[s].master, rows[s].rule = 'LINK', lead, 'M1'
                rows[s].reason = 'Second Camas profile of the same patient'
    # Camas profiles in doubt against one another only
    for s in S:
        r = rows[s]
        if r.action == 'NEW':
            for b, v in unsure[s]:
                if b in S and b not in held and rows[b].action == 'NEW' and b < s:
                    r.kind, r.question, r.others = v.rule, v.why + ' (two Camas profiles)', [b]
                    ambiguous[s] = r

    # 2. Pharmacist decisions already made
    for s, (what, ref) in decisions.items():
        if s not in rows: sys.exit(f'Decision file: {s} is not in the ScriptLine extract')
        r = rows[s]
        if what == 'LINK':
            if ref not in E and ref not in S: sys.exit(f'Decision file: {s} LINK needs a valid ENT_ID or PAT_NO')
            r.action, r.ent, r.master = 'LINK', ref if ref in E else '', ref if ref in S else ''
        elif what == 'NEW': r.action, r.ent, r.master = 'NEW', '', ''
        elif what != 'HOLD': sys.exit(f'Decision file: {s} has unknown decision {what}')
        if what != 'HOLD':
            r.reason, r.rule = 'Pharmacist review: ' + ('same patient' if what == 'LINK' else 'separate patient'), 'PH'
            ambiguous.pop(s, None)

    # 3. What gets reviewed before opening, inside the hours available
    for s, r in ambiguous.items(): rank(S[s], r, E)
    order = sorted(ambiguous.values(), key=lambda r: r.sortkey)
    left = minutes
    for r in sorted(order, key=lambda r: r.kind != 'MIXED'):
        cost = MIN_MIXED if r.kind == 'MIXED' else MIN_DUPLICATE
        # A profile holding two patients has no safe way in except HOLD, even if the hours have run out.
        if r.kind == 'MIXED' or (cost <= left and r.tier in HOLD_TIERS):
            r.action, left = 'HOLD', left - cost
        else:
            r.action = 'NEW'
    worklist = [r for r in order if r.action == 'HOLD']
    followup = [r for r in order if r.action == 'NEW']
    for r in order:
        if r.action == 'HOLD':
            r.ent = r.candidates[0] if r.candidates else ''
            r.reason = {'MIXED': 'Two patients on one profile', 'U1': 'Name and Jan 1 DOB match, no other evidence',
                        'U2': 'DOB one slip apart, no other evidence', 'U3': 'DOB blank', 'U5': 'Only name and DOB match',
                        'U4': 'First initial only'}.get(r.kind, 'Evidence conflicts; needs review')
            if r.kind in ('U3', 'U4') and len(r.candidates) == 2: r.reason += f': {r.candidates[0]} or {r.candidates[1]}'
        else:
            r.ent = ''; r.reason = 'Possible duplicate, on follow-up list; not linked'
        if r.action == 'NEW' and r.kind == 'U3': r.reason = 'DOB blank; get DOB at pickup, then merge. Follow-up list'
        r.rule = r.kind
    for s, r in rows.items():                      # second Camas profile of a patient in doubt
        if r.rule == 'PENDING':
            lead = rows[r.master]
            if lead.action == 'NEW':
                r.action, r.rule, r.reason = 'LINK', 'M1', 'Second Camas profile of the same patient'
            elif lead.action == 'LINK':
                r.action, r.ent, r.master, r.rule, r.reason = 'LINK', lead.ent, lead.master, 'M1', 'Second Camas profile of the same patient'
            else:
                r.action, r.ent, r.kind, r.question, r.rule = 'HOLD', lead.ent, lead.kind, lead.question, lead.kind
                r.candidates, r.reason = lead.candidates, f'Same patient as {lead.pat}, decide together'
                r.tier, r.why_tier, r.next_fill = lead.tier, lead.why_tier, lead.next_fill
                r.master = ''; worklist.insert(worklist.index(lead) + 1, r)
    for r in rows.values():                        # a LINK may only follow a NEW master
        while r.action == 'LINK' and r.master and rows[r.master].action == 'LINK':
            r.ent, r.master = rows[r.master].ent, rows[r.master].master
        if r.action == 'LINK' and r.master and rows[r.master].action == 'HOLD':
            sys.exit(f'{r.pat} points to held profile {r.master}. Add a decision for one of them.')
    for r in rows.values(): birth_date(S[r.pat], r)
    carried = contact_and_allergies(S, E, rows)
    return rows, worklist, followup, merges, pairs, left, carried

def dob_alike(a, b): return bool(a.dobs & b.dobs)

def drug_tier(p):
    names = [x['drug'] for x in p.rx]
    if any(n.startswith(HIGH_RISK) for n in names): return 1
    if any(not n.startswith(LOW_RISK) for n in names): return 2
    return 3 if names else 4

def next_fill(p):
    """First refill date on or after opening day, at the current pace."""
    out = []
    for x in p.rx:
        if not x['last'] or not x['days']: continue
        d, step = dt.date.fromisoformat(x['last']), max(int(float(x['days'])), 1)
        while d < OPENING_DAY: d += dt.timedelta(step)
        out.append(d)
    return min(out) if out else None

def rank(p, r, E):
    r.tier, r.next_fill = drug_tier(p), next_fill(p)
    if r.kind == 'MIXED': r.tier = min(r.tier, 2)
    r.why_tier = {1: 'High-risk medicine', 2: 'Regular medicine', 3: 'Low-risk medicine only', 4: 'No active prescription'}[r.tier]
    if r.kind == 'MIXED': r.why_tier = 'Two patients on one profile'
    r.sortkey = (r.tier, 0 if r.kind == 'MIXED' else 1, r.next_fill or dt.date.max, r.pat)

def birth_date(p, r):
    if r.action == 'LINK': return
    r.dob = p.dob
    r.verify = 'Y' if p.dob == UNKNOWN_DOB or p.dob != p.raw_dob or p.mixed or r.kind in ('U2', 'U3') or \
        ('C07 2014' in p.flags and p.dob not in p.erx_dobs) else 'N'

def contact_and_allergies(S, E, rows):
    """Follow each target profile through the rows in file order, because each row is committed before the next."""
    state, log = {}, []
    for r in in_file_order(rows, S):
        p = S[r.pat]
        if r.action == 'NEW':
            state[r.pat] = dict(all=set(p.allergies), upd=p.updated, private=p.private, phone=p.phone, addr=p.addr_key)
        if r.action != 'LINK': continue
        key = r.ent or r.master
        if key not in state:
            e = E[key]; state[key] = dict(all=set(e.allergies), upd=e.updated, private=e.private, phone=e.phone, addr=e.addr_key)
        t = state[key]
        # Contact details: newest wins, except that a confidential-communication address always stands.
        if t['private']: r.demog = 'E'
        elif p.private: r.demog = 'S'
        elif not p.address or (not p.phone and t['phone'] and p.addr_key == t['addr']): r.demog = 'E'
        else: r.demog = 'S' if p.updated > t['upd'] else 'E'
        if r.demog == 'S':
            if t['phone'] and not p.phone: log.append(('PHONE LOST', r.pat, key))
            t.update(upd=p.updated, phone=p.phone, addr=p.addr_key)
        t['private'] = t['private'] or p.private
        # Allergies: never leave "no known allergies" beside a real allergy - it switches screening off.
        mine = {'NKA' if a in NO_ALLERGY else a for a in p.allergies}; real, theirs = mine - {'NKA'}, t['all'] - NO_ALLERGY
        has_nka = bool(t['all'] & NO_ALLERGY)
        if not mine: r.allergy = 'E'
        elif not real: r.allergy = 'E' if t['all'] else 'U'
        elif has_nka and not theirs: r.allergy = 'S'
        else: r.allergy = 'U'
        if real and 'NKA' in mine or has_nka and theirs: log.append(('NKA BESIDE ALLERGY IN EXTRACT', r.pat, key))
        t['all'] = t['all'] if r.allergy == 'E' else mine if r.allergy == 'S' else t['all'] | mine
        if t['all'] & NO_ALLERGY and t['all'] - NO_ALLERGY: log.append(('NKA BESIDE ALLERGY AFTER LOAD', r.pat, key))
    return log

def in_file_order(rows, S):
    """NEW first so every MASTER_PAT_NO is already loaded; then LINK, oldest contact details first; then HOLD."""
    return sorted(rows.values(), key=lambda r: ({'NEW': 0, 'LINK': 1, 'HOLD': 2}[r.action],
                                                S[r.pat].updated if r.action == 'LINK' else '', r.pat))

# ========================================================== NORTHGATE RULE ==
def northgate(S, E):
    """Section 6 of the specification, for comparison. Returns {PAT_NO: ENT_ID}."""
    ix = defaultdict(list)
    for e in E.values(): ix[(e.last, e.first[:1], e.raw_dob)].append(e)
    out = {}
    for p in S.values():
        hit = [e.id for e in ix.get((p.last, p.first[:1], p.raw_dob), []) if e.zip == p.zip or (p.phone and e.phone == p.phone)]
        if hit: out[p.id] = min(hit)
    return out

def plan_says(a, b):
    """What the plan numbers alone say about a pair."""
    if not (a.cover and b.cover): return 'no number on one side'
    (pa, ka, ca), (pb, kb, cb) = a.cover, b.cover
    if ka == kb: return 'same person' if ca == cb or pa in PERSON_PLANS else 'different people'
    return 'different people' if pa == pb and pa in PERSON_PLANS else 'cannot be compared'

def report(folder, S, E, rows, pairs):
    """The figures in the Committee memorandum: Northgate rule against this one, and the test with plan numbers hidden."""
    ng = northgate(S, E); kinds = Counter(); kept = defaultdict(set)
    for s, e in sorted(ng.items()):
        v = pairs[s].get(e)
        kinds['two patients on one profile' if S[s].mixed else {'SAME': 'right patient', 'DIFFERENT': 'another patient',
              'UNSURE': 'not settled by the evidence'}[v.answer if v else 'DIFFERENT']] += 1
        kept[e] |= {'NKA' if a in NO_ALLERGY else a for a in S[s].allergies + E[e].allergies}
    links = [r for r in rows.values() if r.action == 'LINK' and r.ent]
    print('\nNORTHGATE RULE'); print('  links', len(ng), dict(kinds), '\n  plan numbers say', dict(Counter(plan_says(S[a], E[b]) for a, b in ng.items())))
    print('  existing patients it would load as NEW:', sum(r.pat not in ng for r in links), 'Camas profiles')
    print('  patients left with NKA beside a real allergy:', sum('NKA' in a and len(a) > 1 for a in kept.values()))
    print('  confidential addresses overwritten or lost:', sum((E[b].private and S[a].updated > E[b].updated) or (S[a].private and S[a].updated <= E[b].updated) for a, b in ng.items()))
    new = [p for p in S.values() if p.id not in ng]
    print('  new profiles with blank / reversed birth date:', sum(p.raw_dob == UNKNOWN_DOB for p in new), '/', sum(p.dob_basis.startswith('C07') for p in new))
    print('THIS DESIGN'); print('  links to RxCentral profiles', len(links), 'for', len({r.ent for r in links}), 'patients; to another Camas profile', sum(bool(r.master) for r in rows.values()))
    print('  plan numbers say', dict(Counter(plan_says(S[r.pat], E[r.ent]) for r in links if r.rule != 'PH')))
    S2, E2, _ = load_people(folder)                # same data, plan numbers hidden from the rules
    for p in list(S2.values()) + list(E2.values()): p.cover = None
    blind, _ = find_pairs(S2, E2); seen = defaultdict(set); truth = {r.pat for r in links if plan_says(S[r.pat], E[r.ent]) == 'same person'}
    for s in S:
        if S[s].mixed: continue
        for b, v in blind[s].items():
            if b in E: seen[v.answer, plan_says(S[s], E[b])].add(s)
    print('TEST WITH PLAN NUMBERS HIDDEN, then uncovered to mark the answers')
    print('  linked and the number confirms  :', len(seen['SAME', 'same person']))
    print('  linked and the number contradicts:', len(seen['SAME', 'different people']))
    print('  known matches', len(truth), '| linked', len(truth & seen['SAME', 'same person']), '| flagged for review', len(truth & (seen['UNSURE', 'same person'] - seen['SAME', 'same person'])),
          '| missed', len(truth - seen['SAME', 'same person'] - seen['UNSURE', 'same person']))

# ================================================================ CHECKS ====
def check_load_file(path, S, E):
    """Re-read the finished file and apply every rejection rule in section 5 of the specification."""
    bad = []
    raw = open(path, 'rb').read(); raw.decode('utf-8')
    with open(path, newline='', encoding='utf-8') as f:
        rd = csv.DictReader(f); rows = list(rd)
    if rd.fieldnames != LOAD_COLUMNS: bad.append('Header does not match the specification')
    seen, new = set(), set()
    for r in rows:
        p, a = r['PAT_NO'], r['ACTION']
        if p in seen: bad.append(f'{p} repeated')
        if p not in S: bad.append(f'{p} unknown')
        seen.add(p)
        if a not in ('LINK', 'NEW', 'HOLD'): bad.append(f'{p} action {a}')
        if not r['REASON'] or len(r['REASON']) > 60: bad.append(f'{p} reason')
        if r['ENT_ID'] and r['ENT_ID'] not in E: bad.append(f'{p} unknown ENT_ID')
        if a == 'LINK':
            if bool(r['ENT_ID']) == bool(r['MASTER_PAT_NO']): bad.append(f'{p} needs one target')
            if r['MASTER_PAT_NO'] and r['MASTER_PAT_NO'] not in new: bad.append(f'{p} master is not an earlier NEW row')
            if r['DEMOG_SRC'] not in ('E', 'S') or r['ALLERGY_ACT'] not in ('E', 'S', 'U'): bad.append(f'{p} codes')
            if r['DOB_LOAD'] or r['DOB_VERIFY']: bad.append(f'{p} birth date on a LINK row')
        else:
            if r['MASTER_PAT_NO'] or (a == 'NEW' and r['ENT_ID']): bad.append(f'{p} target on a {a} row')
            if r['DEMOG_SRC'] or r['ALLERGY_ACT']: bad.append(f'{p} link codes on a {a} row')
            try: dt.date.fromisoformat(r['DOB_LOAD'])
            except ValueError: bad.append(f'{p} DOB_LOAD')
            if r['DOB_VERIFY'] not in ('Y', 'N'): bad.append(f'{p} DOB_VERIFY')
        if a == 'NEW': new.add(p)
    for p in set(S) - seen: bad.append(f'{p} missing')
    return bad

def read_decisions(path):
    if not path: return {}
    if path.lower().endswith('.xlsx'):            # the worklist itself, with Decision and Link to filled in
        from openpyxl import load_workbook
        lines = [[str(v).strip() if v is not None else '' for v in x] for x in load_workbook(path, data_only=True).worksheets[0].iter_rows(values_only=True)]
        h = next(i for i, x in enumerate(lines) if 'PAT_NO' in x and 'Decision' in x)
        a, b, c = (lines[h].index(n) for n in ('PAT_NO', 'Decision', 'Link to'))
        return {x[a]: (x[b].upper(), x[c]) for x in lines[h + 1:] if x[a] and x[b]}
    with open(path, newline='', encoding='utf-8-sig') as f:
        return {r['PAT_NO'].strip(): (r['DECISION'].strip().upper(), (r.get('LINK_TO') or '').strip())
                for r in csv.DictReader(f) if r['PAT_NO'].strip() and r['DECISION'].strip()}

# =============================================================== WORKBOOK ===
def mdy(d):
    if not d: return ''
    d = d if isinstance(d, str) else d.isoformat()
    return 'not recorded' if d == UNKNOWN_DOB else f'{d[5:7]}/{d[8:10]}/{d[:4]}'

def show_phone(p): return f'({p.phone[:3]}) {p.phone[3:6]}-{p.phone[6:]}' if len(p.phone) == 10 else p.phone or 'none'
def show_name(p): return f'{p.last}{" " + p.suffix if p.suffix else ""}, {p.first}{" " + p.mid if p.mid else ""}'
def show_drugs(p): return ', '.join(sorted({short(x['drug']) for x in p.rx})) or 'none active'
def short(d): return re.split(r' \d', d)[0].capitalize()
def show_plan(p): return f"{p.cover[1].replace(':', ' ')} / person {p.cover[2]:02d}" if p.cover else 'none on file'
def show_allergies(p):
    return 'none known' if set(p.allergies) & NO_ALLERGY else ', '.join(sorted(set(p.allergies))) or 'nothing recorded'
def describe(p):
    return f'{p.id}  {show_name(p)}, born {mdy(p.dob)}, {p.sex}. Plan: {show_plan(p)}. Drugs: {show_drugs(p)}. Allergies: {show_allergies(p)}.'

def wording(p, r, S, E):
    """What is in doubt, and what would settle it."""
    c = [E[x] for x in r.candidates if x in E]
    e = c[0] if c else None
    md = sorted({x['md'] for x in p.rx})
    ask = ('Prescriber on file: ' + '; '.join(md[:2]) + '. ') if md else ''
    if r.kind == 'MIXED':
        by = defaultdict(list)
        for x in p.rx: by[x['edob'] or 'no birth date sent'].append(x)
        parts = '\n'.join((f'Born {mdy(k)}: ' if k[:1].isdigit() else 'No birth date sent: ') + ', '.join(f"{short(x['drug'])} (Rx {x['no']}, {x['md']})" for x in v) for k, v in sorted(by.items()))
        second = sorted(k for k in by if k[:1].isdigit() and k != p.dob)
        return (f'Two patients named {show_name(p)} appear to share this profile. E-prescriptions arrived for two birth dates.\n{parts}',
                f'Call the prescribers to confirm which patient each prescription, and the fill history and allergies, belong to. Then separate: '
                f'born {mdy(p.dob)} goes to {e.id if e else "a new profile"}; born {mdy(second[0]) if second else "unknown"} gets a new profile (none found in RxCentral).')
    if r.kind == 'U1':
        return (f'Same name and January 1 birth date as {"the RxCentral profile" if len(c) == 1 else f"{len(c)} RxCentral profiles"}. January 1 is often given when the true date is not known, '
                'so different people share it. Address and phone differ and Camas has no plan number.',
                f'Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match {" or ".join(x.id + " (" + show_plan(x) + ")" for x in c)}. {ask}'.strip())
    if r.kind == 'U2' and p.addr_key == e.addr_key:
        return (f'Same name, address and phone, but birth date {mdy(p.dob)} at Camas, {mdy(e.dob)} in RxCentral, and different policy numbers with the same plan.',
                f'Ask the patient or the plan which birth date and policy number are right, and whether two people of this name live at the address. {ask}'.strip())
    if r.kind == 'U5':
        other = f' Camas surname is {p.last}; its e-prescriptions say {sorted(p.alias_last)[0]}.' if p.alias_last and p.last not in p.alias_last else ''
        return (f'Same name and birth date, but ZIP, address and phone all differ and no plan number can be compared.{other}',
                f'Ask the patient for a previous address, phone or plan number. Same patient if they know {e.address}, {e.zip}. {ask}'.strip())
    if r.kind == 'U2':
        return (f'Same name and {"middle initial" if p.middles & e.middles else "contact details"} but birth date {mdy(p.dob)} at Camas, {mdy(e.dob)} in RxCentral. Address and phone differ. A typing slip or two people.',
                f'Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if {mdy(e.dob)} is right and {e.address}, {e.zip} is known to them. {ask}'.strip())
    if r.kind == 'U3':
        who = ' or '.join(f'{show_name(x)} (born {mdy(x.dob)}, {x.id})' for x in c)
        return (f'No birth date at Camas. Same address and phone as {who}.',
                f'Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. {ask}'.strip())
    if r.kind == 'U4':
        who = ' or '.join(f'{x.first} ({x.id}, person code {x.cover[2]:02d})' if x.cover else f'{x.first} ({x.id})' for x in c)
        return (f'Camas has only the initial "{p.first}". It could be {who}: same birth date, address and phone, so probably twins.',
                f'Ask the parent, patient or prescriber for the first name. {ask}'.strip())
    return (r.question, f'Compare the profiles and confirm identity with the patient or prescriber. {ask}'.strip())

def write_workbook(path, S, E, rows, worklist, followup, merges, minutes_left):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    wb = Workbook(); thin = Side(style='thin', color='C9CFD6')
    def sheet(ws, title, notes, heads, widths, data, fills=None):
        ws['A1'] = title; ws['A1'].font = Font(bold=True, size=14, name='Calibri')
        for i, t in enumerate(notes, 2):
            ws.cell(i, 1, t).alignment = Alignment(wrap_text=True, vertical='top')
            ws.merge_cells(start_row=i, start_column=1, end_row=i, end_column=len(heads))
            ws.row_dimensions[i].height = 15 * (1 + int(len(t) * 1.08) // int(sum(widths)))
        h = len(notes) + 3
        for j, (t, w) in enumerate(zip(heads, widths), 1):
            c = ws.cell(h, j, t); c.font = Font(bold=True, color='FFFFFF', name='Calibri', size=11); c.fill = PatternFill('solid', fgColor='1F4E5F')
            c.alignment = Alignment(wrap_text=True, vertical='center'); ws.column_dimensions[get_column_letter(j)].width = w
        ws.row_dimensions[h].height = 48
        for i, line in enumerate(data, h + 1):
            tall = 1
            for j, v in enumerate(line, 1):
                c = ws.cell(i, j, v); c.alignment = Alignment(wrap_text=True, vertical='top', horizontal='center') if isinstance(v, (int, float)) else \
                    Alignment(wrap_text=True, vertical='top', horizontal='left', indent=1); c.border = Border(bottom=thin)
                if isinstance(v, dt.date): c.number_format = 'mm/dd/yyyy'
                tall = max(tall, sum(1 + int(len(seg) * 1.06) // int(max(widths[j - 1] - 2, 4)) for seg in str(v if v is not None else '').split('\n')))
            ws.row_dimensions[i].height = min(409, 15 * tall + 3)
            if fills and fills[i - h - 1]:
                ws.cell(i, 1).fill = PatternFill('solid', fgColor=fills[i - h - 1])
        ws.freeze_panes = ws.cell(h + 1, 3)
        ws.auto_filter.ref = f'A{h}:{get_column_letter(len(heads))}{h + max(len(data), 1)}'
        ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 5; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.print_title_rows = f'{h}:{h}'
        ws.page_margins.left = ws.page_margins.right = 0.4; ws.oddFooter.center.text = '&A - page &P of &N'

    ws = wb.active; ws.title = 'Review before opening'
    total, data, fills = 0, [], []
    colour = {1: 'F4B6A6', 2: 'FBE3A6', 3: 'DDE8CF', 4: 'FFFFFF'}
    for n, r in enumerate(worklist, 1):
        p = S[r.pat]; cost = MIN_MIXED if r.kind == 'MIXED' else MIN_DUPLICATE; total += cost
        q, how = wording(p, r, S, E)
        if p.private: how += ' PR-12: use only the contact details on the Camas profile.'
        if any(E[c].private for c in r.candidates if c in E): how += ' PR-12 is on the RxCentral profile: use only its contact details.'
        data.append([n, p.id, show_name(p), mdy(p.dob), p.sex, f'{p.store} {p.city.title()}', show_phone(p), show_drugs(p), show_allergies(p), r.why_tier, r.next_fill,
                     '\n'.join(describe(E[c]) for c in r.candidates if c in E), q, how, cost, round(total / 60, 1), '', '', ''])
        fills.append(colour[r.tier])
    sheet(ws, 'Camas Drug profiles on HOLD: work from the top',
          [f'{len(worklist)} profiles, {total / 60:.1f} hours at the PHS-204 planning times (40 minutes each; 120 for a profile holding two patients). '
           f'{minutes_left / 60:.1f} of the hours available are not assigned. Each profile is locked until one of you releases it.',
           'Order: high-risk medicines first (red), then profiles holding two patients and other regular medicines (yellow). Within each, the earliest refill due on or after February 8 comes first. Please place the prescriber calls for the two-patient profiles in the first week: replies can take days.',
           'Person codes are shown the RxCentral way (ScriptLine 00 = 01). Record Decision as LINK, NEW or HOLD, and Link to as the RxCentral number. Oscar needs these three columns for the February 5 run.'],
          ['Order', 'PAT_NO', 'Patient (Camas)', 'Birth date', 'Sex', 'Camas store and patient city', 'Camas phone', 'Active Camas drugs', 'Camas allergies', 'Why here', 'Next refill due from Feb 8',
           'RxCentral profile(s) to compare', 'What is in doubt', 'What would settle it', 'Minutes', 'Running hours', 'Decision', 'Link to', 'Reviewer and date'],
          [7, 12, 20, 12, 5, 14, 15, 21, 13, 14, 12, 46, 46, 46, 8, 8, 10, 12, 14], data, fills)

    ws = wb.create_sheet('Loaded without review'); data = []
    for n, r in enumerate(followup, 1):
        p = S[r.pat]; q, how = wording(p, r, S, E)
        data.append([n, p.id, show_name(p), mdy(p.dob), f'{p.store} {p.city.title()}', show_phone(p), show_drugs(p), show_allergies(p), r.next_fill,
                     '\n'.join(describe(E[c]) for c in r.candidates if c in E) or '\n'.join(describe(S[c]) for c in r.others if c in S), q, how, '', ''])
    sheet(ws, 'Possible duplicates loaded as NEW without review: follow up after opening',
          ['Each of these patients may already have an RxCentral profile. They are not locked and can fill. Until settled, interaction and allergy screening sees only the Camas half of the record, so check the profile shown before the first fill.',
           'The order is by medicine risk, then by next refill. If they prove to be one patient, store staff merge the two profiles (30 minutes). Policy PHS-204 3.2 allows 60 days: finish by April 9, 2026.'],
          ['Order', 'PAT_NO', 'Patient (Camas)', 'Birth date', 'Camas store and patient city', 'Camas phone', 'Active Camas drugs', 'Camas allergies', 'Next refill due from Feb 8',
           'RxCentral profile(s) it may duplicate', 'What is in doubt', 'What would settle it', 'Outcome', 'Done by and date'],
          [7, 12, 21, 12, 14, 15, 22, 13, 12, 50, 46, 46, 14, 14], data)

    ws = wb.create_sheet('RxCentral merges'); data = []
    for (keep, other), s in sorted(merges.items()):
        a, b = E[keep], E[other]
        data.append([s, show_name(S[s]), keep, show_name(a), mdy(a.dob), show_plan(a), show_drugs(a), show_allergies(a),
                     other, show_name(b), show_plan(b), show_drugs(b), show_allergies(b), ''])
    sheet(ws, 'Patients who already had two RxCentral profiles: merge after opening',
          [f'Found while matching. The Camas profile was linked to the first profile shown, chosen for its active prescriptions and recorded allergies. Store staff merge the pair after opening: 30 minutes each, {len(merges) * 0.5:.1f} hours in all.'],
          ['Camas PAT_NO', 'Camas name', 'Linked to', 'Name', 'Birth date', 'Plan', 'Active drugs', 'Allergies', 'Merge with', 'Name', 'Plan', 'Active drugs', 'Allergies', 'Merged by and date'],
          [12, 22, 12, 22, 11, 26, 26, 14, 12, 22, 26, 26, 14, 14], data)
    wb.save(path)

# =================================================================== RUN ====
def main(argv=None):
    ap = argparse.ArgumentParser(description='Match Camas Drug profiles to RxCentral and write the load file.')
    ap.add_argument('--in', dest='folder', default='inputs', help='folder holding the eight extract files')
    ap.add_argument('--out', default='output', help='folder for the results')
    ap.add_argument('--decisions', help='completed review_worklist.xlsx, or a CSV with PAT_NO, DECISION, LINK_TO')
    ap.add_argument('--previous', help='earlier camas_patient_load.csv, to list what changed')
    ap.add_argument('--minutes', type=int, default=REVIEW_MINUTES - RESERVE_MINUTES, help='reviewer minutes still available (first run: 2160, which keeps 240 back)')
    ap.add_argument('--report', action='store_true', help='also print the comparison and accuracy test used in the memorandum')
    a = ap.parse_args(argv)
    E, S, raw = load_people(a.folder)
    decisions = read_decisions(a.decisions)
    rows, worklist, followup, merges, pairs, left, log = decide(S, E, decisions, a.minutes)
    os.makedirs(a.out, exist_ok=True)
    load = os.path.join(a.out, 'camas_patient_load.csv')
    with open(load, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(LOAD_COLUMNS); w.writerows(r.out() for r in in_file_order(rows, S))
    used = sum(MIN_MIXED if r.kind == 'MIXED' else MIN_DUPLICATE for r in worklist)
    unassigned = (a.minutes if a.decisions else REVIEW_MINUTES) - used
    write_workbook(os.path.join(a.out, 'review_worklist.xlsx'), S, E, rows, worklist, followup, merges, unassigned)

    bad = check_load_file(load, S, E)
    print(f'Profiles: {len(S)} ScriptLine, {len(E)} RxCentral')
    print('Actions :', dict(Counter(r.action for r in rows.values())))
    print('Rules   :', dict(sorted(Counter(r.rule for r in rows.values()).items())))
    print(f'Worklist: {len(worklist)} held, {len(followup)} loaded for follow-up, {len(merges)} RxCentral pairs to merge')
    if unassigned < 0: print(f'WARNING: the holds need {-unassigned} minutes more than the reviewers have')
    print(f'LOAD FILE CHECK: {"PASSED" if not bad else "FAILED"}')
    for b in bad[:20]: print('   ', b)
    for kind, pat, key in log: print(f'CHECK  {kind}: {pat} -> {key}')
    for p in list(S.values()) + list(E.values()):
        if p.private: print(f'PRIVACY  {p.id}: {p.note}')
        elif PRIVACY_WORDS.search(p.note) and p.note not in PRIVACY_READ_OK: print(f'READ THIS NOTE (not treated as a privacy request)  {p.id}: {p.note}')
    for p in S.values():
        if 'C07 2014' in p.flags: print(f'C07 2014, day/month order not proved: {p.id} {p.raw_dob} (loaded {p.dob}, confirm at pickup)')
    if a.report: report(a.folder, S, E, rows, pairs)
    if a.previous:
        with open(a.previous, newline='', encoding='utf-8') as f: old = {r['PAT_NO']: r for r in csv.DictReader(f)}
        n = 0
        with open(os.path.join(a.out, 'changes_since_last_run.csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow(['PAT_NO', 'WAS', 'NOW', 'REASON'])
            for r in rows.values():
                o = old.pop(r.pat, None); now = f'{r.action} {r.ent or r.master}'.strip()
                was = f"{o['ACTION']} {o['ENT_ID'] or o['MASTER_PAT_NO']}".strip() if o else 'not in file'
                if was != now: w.writerow([r.pat, was, now, r.reason]); n += 1
            for x in old: w.writerow([x, old[x]['ACTION'], 'no longer in extract', '']); n += 1
        print(f'Changes since last run: {n} (changes_since_last_run.csv)')
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main())
