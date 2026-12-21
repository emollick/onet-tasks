# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## camas\_match.py

[Open the file](output/camas_match.py) · Python code, 54 KB

```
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

… (the rest is in the original file)
```

## camas\_patient\_load.csv

[Open the file](output/camas_patient_load.csv) · CSV table, 170 KB

| PAT\_NO | ACTION | ENT\_ID | MASTER\_PAT\_NO | DEMOG\_SRC | ALLERGY\_ACT | DOB\_LOAD | DOB\_VERIFY | REASON |
|---|---|---|---|---|---|---|---|---|
| C01-00008 | NEW |   |   |   |   | 1958-11-12 | N | No matching RxCentral profile |
| C01-00010 | NEW |   |   |   |   | 1951-01-01 | N | Same name and DOB but different Medicaid or Medicare number |
| C01-00031 | NEW |   |   |   |   | 1966-09-29 | N | No matching RxCentral profile |
| C01-00041 | NEW |   |   |   |   | 1967-02-15 | N | No matching RxCentral profile |
| C01-00058 | NEW |   |   |   |   | 1984-02-13 | N | No matching RxCentral profile |
| C01-00082 | NEW |   |   |   |   | 1949-07-19 | N | No matching RxCentral profile |
| C01-00094 | NEW |   |   |   |   | 1988-01-01 | N | Possible duplicate, on follow-up list; not linked |
| C01-00100 | NEW |   |   |   |   | 1961-08-31 | N | No matching RxCentral profile |
| C01-00179 | NEW |   |   |   |   | 1957-10-23 | N | No matching RxCentral profile |
| C01-00180 | NEW |   |   |   |   | 1946-06-20 | N | No matching RxCentral profile |
| C01-00194 | NEW |   |   |   |   | 1973-04-12 | N | No matching RxCentral profile |
| C01-00207 | NEW |   |   |   |   | 1954-09-04 | N | No matching RxCentral profile |
| C01-00212 | NEW |   |   |   |   | 1973-03-14 | N | No matching RxCentral profile |
| C01-00221 | NEW |   |   |   |   | 1997-02-08 | N | No matching RxCentral profile |
| C01-00260 | NEW |   |   |   |   | 1983-04-18 | N | No matching RxCentral profile |
| C01-00316 | NEW |   |   |   |   | 1986-07-02 | N | No matching RxCentral profile |
| C01-00330 | NEW |   |   |   |   | 1995-01-01 | N | Same name and DOB but different Medicaid or Medicare number |
| C01-00333 | NEW |   |   |   |   | 1986-12-29 | N | No matching RxCentral profile |
| C01-00340 | NEW |   |   |   |   | 1986-01-01 | N | No matching RxCentral profile |
| C01-00391 | NEW |   |   |   |   | 1956-07-24 | Y | Possible duplicate, on follow-up list; not linked |
| C01-00435 | NEW |   |   |   |   | 1994-11-11 | N | No matching RxCentral profile |
| C01-00452 | NEW |   |   |   |   | 1992-12-31 | N | No matching RxCentral profile |
| C01-00456 | NEW |   |   |   |   | 1974-04-02 | N | No matching RxCentral profile |
| C01-00468 | NEW |   |   |   |   | 1967-09-02 | N | No matching RxCentral profile |
| C01-00489 | NEW |   |   |   |   | 2002-01-01 | N | No matching RxCentral profile |
| C01-00495 | NEW |   |   |   |   | 1973-10-04 | N | No matching RxCentral profile |
| C01-00517 | NEW |   |   |   |   | 1986-03-14 | N | No matching RxCentral profile |
| C01-00531 | NEW |   |   |   |   | 1992-01-01 | N | No matching RxCentral profile |
| C01-00577 | NEW |   |   |   |   | 1974-05-12 | N | No matching RxCentral profile |
| C01-00615 | NEW |   |   |   |   | 1964-10-17 | N | No matching RxCentral profile |
| C01-00623 | NEW |   |   |   |   | 1973-02-18 | N | No matching RxCentral profile |
| C01-00625 | NEW |   |   |   |   | 1951-10-13 | N | No matching RxCentral profile |
| C01-00639 | NEW |   |   |   |   | 1976-09-23 | N | No matching RxCentral profile |
| C01-00662 | NEW |   |   |   |   | 1977-11-03 | N | No matching RxCentral profile |
| C01-00712 | NEW |   |   |   |   | 1982-01-01 | N | Same name and DOB but different Medicaid or Medicare number |
| C01-00757 | NEW |   |   |   |   | 1971-01-01 | N | No matching RxCentral profile |
| C01-00770 | NEW |   |   |   |   | 1967-03-23 | N | No matching RxCentral profile |
| C01-00773 | NEW |   |   |   |   | 2008-04-07 | N | No matching RxCentral profile |
| C01-00780 | NEW |   |   |   |   | 1983-05-19 | N | No matching RxCentral profile |
| C01-00781 | NEW |   |   |   |   | 1950-06-09 | N | No matching RxCentral profile |
| C01-00814 | NEW |   |   |   |   | 1983-01-29 | N | No matching RxCentral profile |
| C01-00826 | NEW |   |   |   |   | 1973-01-28 | N | No matching RxCentral profile |
| C01-00849 | NEW |   |   |   |   | 1993-12-09 | N | No matching RxCentral profile |
| C01-00866 | NEW |   |   |   |   | 1950-02-24 | N | No matching RxCentral profile |
| C01-00886 | NEW |   |   |   |   | 1976-09-18 | N | No matching RxCentral profile |
| C01-00959 | NEW |   |   |   |   | 1950-01-01 | N | Same name and DOB but different Medicaid or Medicare number |
| C01-00988 | NEW |   |   |   |   | 1959-07-13 | N | No matching RxCentral profile |
| C01-01009 | NEW |   |   |   |   | 1962-03-15 | N | No matching RxCentral profile |
| C01-01023 | NEW |   |   |   |   | 1969-07-01 | N | No matching RxCentral profile |
| C01-01031 | NEW |   |   |   |   | 2006-01-26 | N | No matching RxCentral profile |
| C01-01048 | NEW |   |   |   |   | 1984-09-04 | N | No matching RxCentral profile |
| C01-01074 | NEW |   |   |   |   | 1973-08-29 | N | No matching RxCentral profile |
| C01-01079 | NEW |   |   |   |   | 1982-05-27 | N | No matching RxCentral profile |
| C01-01086 | NEW |   |   |   |   | 1967-02-07 | N | No matching RxCentral profile |
| C01-01126 | NEW |   |   |   |   | 1968-03-15 | N | No matching RxCentral profile |
| C01-01132 | NEW |   |   |   |   | 2000-04-05 | N | No matching RxCentral profile |
| C01-01150 | NEW |   |   |   |   | 1962-02-22 | Y | Possible duplicate, on follow-up list; not linked |
| C01-01172 | NEW |   |   |   |   | 1982-01-01 | N | No matching RxCentral profile |
| C01-01186 | NEW |   |   |   |   | 1983-03-28 | N | No matching RxCentral profile |

… (2,369 more rows in the original file)

## committee\_memo.docx

[Open the file](output/committee_memo.docx) · Word document, 41 KB

**MEMORANDUM**

**To:** Pharmacy Patient Safety Committee; Stephen Perry, Chair

**From:** Emma Weaver, Health Informatics Specialist

**Cc:** Keisha Martinez, Director, Pharmacy Informatics

**Meeting:** Wednesday, January 21, 2026

**Subject:** Matching Camas Drug patients to RxCentral

#### 1. What I ask of the Committee

On February 8 we take over 2,428 Camas Drug patient profiles. Each must be linked to an existing RxCentral profile, loaded as a new one, or held for a pharmacist. **I recommend that the Committee approve our own matching design and decline Northgate’s standard rule.** On our data, the Northgate rule would put prescriptions on the wrong patient’s profile at least 44 times in 1,100 links. Policy PHS-204 allows 1 in 10,000.

A wrong link cannot be undone: the load has no unlink function. Two profiles for one patient can be merged at any time. So where the evidence is not enough, our design does not link. Section 5 lists four decisions for today and the arrangements needed before opening.

#### 2. How the design decides

**Link (1,338 profiles).** Name and birth date must agree, and something else must agree too: the plan number with its person code, the address, the phone, the middle initial or the ZIP. Typing slips, nicknames, changed surnames and birth dates left blank at Camas are accepted only when the other evidence is strong. Fourteen of these are second Camas profiles for a patient who is new to us.

**New (1,055 profiles).** No RxCentral profile fits, or the evidence shows a different person. Of these, 42 are possible duplicates, which we would load unlocked and follow up.

**Hold (35 profiles).** The prescriptions stay locked until Danielle Wells or Thuy Green decides. They are 8 profiles on which two patients, apparently of the same name, share one record, and 27 possible duplicates who take a high-risk or other regular medicine. The work is 34 of the 40 hours they can give. The other 6 cover overruns and new cases in the final extracts of February 5.

Four situations in our data mislead a simple rule:

- **Twins.** Same surname, birth date, address and often first initial. The plan’s person code tells them apart.

- **January 1 birth dates.** Often given to refugees and immigrants whose true date is not known. We found 25 pairs with the same name and the same January 1 birth date, no shared address or phone, and Medicaid numbers to compare. In 14 of them the numbers proved two different people.

- **Two patients on one Camas profile.** Electronic prescriptions on one profile carry two birth dates, 17 to 32 years apart. Linking it would put one patient’s medicines on the other’s record.

- **Jerome birth dates.** Day and month were reversed on 126 profiles when that store moved to ScriptLine in 2014. The prescribers’ own birth dates confirm this in all 76 cases where we have one. We correct them.

#### 3. Comparison with the Northgate rule on our data

| **Result for the 2,428 Camas profiles (January 9 extracts)**                              | **Northgate rule**                                    | **Our design**                             |
|-------------------------------------------------------------------------------------------|-------------------------------------------------------|--------------------------------------------|
| Links made                                                                                | 1,100                                                 | 1,338                                      |
| Links known to put prescriptions on the wrong patient’s profile                           | **44** (36 to another person, 8 from shared profiles) | **0 known**                                |
| Links made where the evidence does not settle who it is                                   | 25                                                    | 0                                          |
| Camas profiles given a second RxCentral profile although the patient is known to have one | 285                                                   | 0 known; 42 possible, listed for follow-up |
| Patients whose allergy screening would be switched off\*                                  | 88                                                    | 0                                          |
| Confidential addresses (PR-12) overwritten or lost                                        | 3                                                     | 0; all 9 kept                              |
| New profiles with a blank or reversed birth date, which goes on every claim               | 175                                                   | 14 blank, none known reversed              |
| Profiles locked for review                                                                | 0                                                     | 35                                         |

\*RxCentral gives no allergy alerts while “no known allergies” is on a profile, even if an allergy is listed beside it. Northgate’s setting adds one to the other. Ours never leaves both.

**Northgate’s “100 percent” pilot does not show safety.** Its analysts checked last name, first initial, birth date, and ZIP or phone. Those are the fields the rule itself matches on, so every link had to pass, including twins. At the rate we found, about 8 of those 200 links would be wrong.

#### 4. What accuracy the Committee may rely on

**The test.** Plan numbers with person codes identify one person. I hid them, matched on the other evidence alone, and then uncovered them to mark the answers. For 743 linked Camas profiles the number could confirm or contradict the link. **All 743 were confirmed; none was wrong.** Marked the same way, the Northgate rule was wrong in 36 of 647.

**What it shows.** With 95% confidence, the wrong-link rate is below about 1 in 250. **It does not show that we meet 1 in 10,000.** That would take about 30,000 checked links without an error, and this conversion makes only 1,338. I expect no wrong links, because every link needs several facts to agree and any contradiction blocks it. That is a judgment, not a measurement.

**What it does not cover.** For 539 links to RxCentral there is no plan number we can compare, mostly cash patients or patients who changed plans, so those could not be checked this way. The weakest are 29 links where address and phone have both changed and only a middle initial or ZIP supports the name and birth date; in the test, 74 such links were all confirmed. I wrote the rules while studying the same extracts. No patient was contacted.

**Missed duplicates.** In the same test, 785 Camas profiles were known to have a match. The rules linked 743, flagged 42 for review and missed none. The policy limit is 2 in 100 shared patients still unlinked after 60 days. We share about 1,300, so the limit is about 26. If more than 26 of the 42 loaded without review prove real, we miss the standard unless enough are merged by April 9.

#### 5. Decisions and arrangements

**Decisions for today**

|     | **The Committee is asked to**                                                                                            | **Why**                                                                                                                                                                                                                                                                        |
|-----|--------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Approve this design in place of the Northgate rule, for the January 23 file and for the rerun on the February 5 extracts | PHS-204 3.3 requires approval before it is run                                                                                                                                                                                                                                 |
| 2   | Accept the evidence in section 4, knowing that the 1 in 10,000 standard is not proved                                    | No test on this conversion could prove it                                                                                                                                                                                                                                      |
| 3   | Accept 42 possible duplicates loaded without review, and name an owner to settle them by April 9                         | Reviewer time goes to the higher-risk patients. None of the 42 takes a high-risk medicine at Camas: 21 have only low-risk medicines and 21 have no active prescription. Merging takes up to 21 store hours, plus 4.5 for nine patients who already have two RxCentral profiles |
| 4   | Agree that a possible duplicate still undecided when review time ends on February 6 is loaded unlocked and followed up   | Otherwise patients on insulin or anticoagulants could be locked out on opening day. Only the two-patient profiles would stay locked                                                                                                                                            |

**Arrangements before opening day**

| **What must be in place**                                                                                                                                                                                                                  | **Suggested owner**                 | **By** |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|--------|
| Northgate confirms in writing: the January 23 file is only staged; the February 5 file replaces it; reviewers’ decisions carry over; RxCentral is fully backed up and the restore is tested before the load                                | Keisha Martinez with Carlos Estrada | Jan 23 |
| Cover for releasing locked profiles from February 8. Only Danielle and Thuy have release rights, and both are on the bench that week                                                                                                       | Committee to name                   | Feb 4  |
| ScriptLine access, or printed profiles, for the reviewers after Saturday, February 7, when the Camas stores lose it. A written procedure for urgent supply to a locked patient                                                             | Pharmacy operations                 | Feb 6  |
| The five Camas confidential-contact requests entered formally under PR-12. The load carries them only as a free-text note                                                                                                                  | Privacy office                      | Feb 6  |
| At each patient’s first pickup, technicians confirm name, birth date, address and allergies. For 96 patients the two systems disagree on whether there is an allergy; we keep the allergy. A suspected wrong link is reported the same day | Store managers                      | Feb 8  |
| Both sets of extracts, the load file and review decisions kept for seven years. Northgate does not keep the Camas number on prescriptions, so this is our only way to trace a link                                                         | Oscar Pena                          | Feb 9  |

## README\_matching\_program.md

[Open the file](output/README_matching_program.md) · text, 4 KB

# Running the Camas matching program

`camas_match.py` reads the eight extract files and writes the Northgate load file and the reviewers' workbook. It takes a few seconds. It needs Python 3.8 or later and `openpyxl`. It changes nothing in either system.

## First run (already done, extracts of 01/09/2026)

    python camas_match.py --in inputs --out output --report

## The run on the final extracts of February 5

1. Put the eight new files in a new folder, for example `inputs_0205`. The names and layouts must be unchanged.
2. Get the reviewers' workbook back with **Decision** and **Link to** filled in on the first sheet. Decision is `LINK`, `NEW` or `HOLD`. A blank means not decided.
3. Ask Danielle how many reviewer minutes are left for February 6.
4. Run, with that number after `--minutes`:

       python camas_match.py --in inputs_0205 --out output_0205 --decisions review_worklist_completed.xlsx --previous output/camas_patient_load.csv --minutes 480 --report

   Pharmacist decisions always override the rules. Undecided profiles are ranked again with any new ones and held only up to the minutes given. The rest are loaded as NEW and go on the follow-up sheet. Profiles holding two patients are always held.
5. Check the screen output, in this order:

| Line | What to do |
|---|---|
| `LOAD FILE CHECK: PASSED` | The file was read back and met every rejection rule in section 5 of NCS-LOAD-4.2. If it says FAILED, do not send the file. |
| `WARNING` | Reviewer time is exceeded, or an extract has rows that belong to no patient. Settle it first. |
| `PRIVACY` and `READ THIS NOTE` | Read every one. A `READ THIS NOTE` that really is a confidential-contact request needs its wording added to `PRIVACY` in SETTINGS. Then run again. |
| `CHECK` | `PHONE LOST`: the newer Camas address has no phone. `NKA BESIDE ALLERGY`: must be corrected before loading. |
| `TEST WITH PLAN NUMBERS HIDDEN` | "Linked and the number contradicts" must be 0. If it is not, stop and look at those links. |

6. Read `changes_since_last_run.csv`. Every line should be explained by a decision, a new profile or a changed profile.
7. Send `camas_patient_load.csv` only. Do not sort it or open and save it in Excel: the row order matters (NEW, then LINK, then HOLD).

Keep both sets of extracts, the load files and the completed workbook for seven years (PHS-204 section 7). Northgate does not keep the Camas profile number on the prescriptions, so these files are the only way to trace a link later.

## How it decides

| Result | Rule codes | Evidence needed |
|---|---|---|
| LINK | L1, L2 | Same plan number **and** person code, with matching name and birth date (one may be a small slip or blank) |
| LINK | L3 | Same full first name, surname and birth date, plus address or phone |
| LINK | L4, L5 | Same full name and birth date, plus middle initial or ZIP. Not used for January 1 birth dates |
| LINK | L6 | Same name, address and phone, birth date one typing slip apart, no conflicting plan number |
| LINK to another Camas profile | M1 | Two Camas profiles for one patient who is not in RxCentral |
| NEW | D1, D2, N1 | Different person code in one family; different Medicaid or Medicare number; or no match |
| HOLD, or NEW with follow-up | U1-U7, S0, CONFLICT | U1 January 1 birth date; U2 birth date one slip apart; U3 no birth date; U4 initial only; U5 name and birth date only; the others are conflicting evidence |
| HOLD | MIXED | E-prescriptions on the profile name two patients |

Known quirks handled: ScriptLine person codes start at 00 and RxCentral at 01; Idaho Medicaid numbers are padded to ten digits in RxCentral; Jerome (C07) profiles added up to 03/04/2014 have day and month reversed; two-surname names, nicknames and surname changes; `APT`, `UNIT` and `#`.

Settings that may change (reviewer time, high-risk medicines, privacy wording, nicknames) are at the top of the program.

## review\_worklist.xlsx

[Open the file](output/review_worklist.xlsx) · Excel workbook, 25 KB

**Sheet: Review before opening**

| Camas Drug profiles on HOLD: work from the top |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 35 profiles, 34.0 hours at the PHS-204 planning times (40 minutes each; 120 for a profile holding two patients). 6.0 of the hours available are not assigned. Each profile is locked until one of you releases it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order: high-risk medicines first (red), then profiles holding two patients and other regular medicines (yellow). Within each, the earliest refill due on or after February 8 comes first. Please place the prescriber calls for the two-patient profiles in the first week: replies can take days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person codes are shown the RxCentral way (ScriptLine 00 = 01). Record Decision as LINK, NEW or HOLD, and Link to as the RxCentral number. Oscar needs these three columns for the February 5 run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | PAT\_NO | Patient (Camas) | Birth date | Sex | Camas store and patient city | Camas phone | Active Camas drugs | Camas allergies | Why here | Next refill due from Feb 8 | RxCentral profile(s) to compare | What is in doubt | What would settle it | Minutes | Running hours |
| 1 | C08-00536 | LOPEZ, JUAN C | 03/23/1978 | M | C08 Twin Falls | (208) 555-9724 | Insulin lispro | none known | High-risk medicine | 2026-02-10 | E11925308  LOPEZ, JUAN C, born 03/21/1978, M. Plan: GEMCAR GCX113137605 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 03/23/1978 at Camas, 03/21/1978 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 03/21/1978 is right and 2801 HARRISON WAY, 83301 is known to them. Prescriber on file: WILLIAMS, MARK DO. | 40 | 0.7 |
| 2 | C05-00460 | PETERSON, LARRY | not recorded | M | C05 Caldwell | (208) 555-1119 | Levetiracetam | none known | High-risk medicine | 2026-02-11 | E10465902  PETERSON JR, LARRY, born 03/25/1986, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded.<br>E18595262  PETERSON SR, LARRY, born 08/28/1962, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded. | No birth date at Camas. Same address and phone as PETERSON JR, LARRY (born 03/25/1986, E10465902) or PETERSON SR, LARRY (born 08/28/1962, E18595262). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: SPENCER, THOMAS DO. | 40 | 1.3 |
| 3 | C08-00688 | WARSAME, FATUMA | 01/01/1983 | F | C08 Twin Falls | (208) 555-0211 | Tacrolimus | nothing recorded | High-risk medicine | 2026-02-11 | E16674942  WARSAME, FATUMA, born 01/01/1983, F. Plan: IDMCD 23571727 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E16674942 (IDMCD 23571727 / person 01). Prescriber on file: WILLIAMS, DORIS DO. | 40 | 2 |
| 4 | C05-01182 | UDY, M | 01/06/2018 | M | C05 Caldwell | (208) 555-7202 | Insulin glargine | nothing recorded | High-risk medicine | 2026-02-13 | E11227775  UDY, MILES, born 01/06/2018, M. Plan: GEMCAR GCX708900145 / person 04. Drugs: none active. Allergies: nothing recorded.<br>E15852732  UDY, MASON, born 01/06/2018, M. Plan: GEMCAR GCX708900145 / person 03. Drugs: none active. Allergies: none known. | Camas has only the initial "M". It could be MILES (E11227775, person code 04) or MASON (E15852732, person code 03): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. Prescriber on file: MENDIOLA, TIMOTHY DO. | 40 | 2.7 |
| 5 | C04-00220 | SMITH, JAMES T | 02/21/1964 | M | C04 Nampa | (986) 555-6904 | Apixaban | nothing recorded | High-risk medicine | 2026-02-14 | E13328104  SMITH, JAMES T, born 02/21/1974, M. Plan: GEMCAR GCX848165993 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 02/21/1964 at Camas, 02/21/1974 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 02/21/1974 is right and 12023 E FEDERAL RD, 83686 is known to them. Prescriber on file: MCALLISTER, GEORGE DO. | 40 | 3.3 |
| 6 | C05-00476 | BLACKBURN, PAUL | not recorded | M | C05 Caldwell | (986) 555-5413 | Insulin lispro | none known | High-risk medicine | 2026-02-14 | E11901962  BLACKBURN JR, PAUL, born 07/03/1988, M. Plan: SAGEBR SBH288189643 / person 03. Drugs: none active. Allergies: nothing recorded.<br>E15738145  BLACKBURN SR, PAUL, born 01/17/1961, M. Plan: SAGEBR SBH288189643 / person 01. Drugs: none active. Allergies: nothing recorded. | No birth date at Camas. Same address and phone as BLACKBURN JR, PAUL (born 07/03/1988, E11901962) or BLACKBURN SR, PAUL (born 01/17/1961, E15738145). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: TRUMBLE, BRANDON DO. | 40 | 4 |
| 7 | C05-00936 | GARCIA, MARIA G | 05/25/1951 | F | C05 Caldwell | (208) 555-7487 | Methotrexate | nothing recorded | High-risk medicine | 2026-02-14 | E13318296  GARCIA, MARIA G, born 05/24/1951, F. Plan: PDPA 7HF5C28EF47 / person 01. Drugs: none active. Allergies: none known. | Same name and middle initial but birth date 05/25/1951 at Camas, 05/24/1951 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 05/24/1951 is right and 6801 S VICTORY CT, 83605 is known to them. Prescriber on file: ROSS, GRACE MD. | 40 | 4.7 |
| 8 | C01-01296 | AHMED, IBRAHIM | 01/01/2004 | M | C01 Boise | (208) 555-1720 | Digoxin | none known | High-risk medicine | 2026-02-15 | E10132165  AHMED, IBRAHIM, born 01/01/2004, M. Plan: IDMCD 24043438 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E10132165 (IDMCD 24043438 / person 01). Prescriber on file: MONTAGUE, MARTHA MD. | 40 | 5.3 |
| 9 | C02-01195 | AL-JABIRI, ABDULLAHI | 01/01/2002 | M | C02 Boise | (208) 555-5461 | Levetiracetam | nothing recorded | High-risk medicine | 2026-02-15 | E15433887  AL-JABIRI, ABDULLAHI, born 01/01/2002, M. Plan: IDMCD 54069538 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E15433887 (IDMCD 54069538 / person 01). Prescriber on file: SANDERS, CHRISTOPHER NP. | 40 | 6 |
| 10 | C04-01369 | WILSON, BARBARA J | 09/23/1964 | F | C04 Nampa | (986) 555-4076 | Lithium carbonate | nothing recorded | High-risk medicine | 2026-02-15 | E13042949  WILSON, BARBARA J, born 09/23/1963, F. Plan: GEMCAR GCX188937031 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 09/23/1964 at Camas, 09/23/1963 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 09/23/1963 is right and 6767 W LATAH ST APT 16, 83651 is known to them. Prescriber on file: ROBINSON, KELLY PA. | 40 | 6.7 |
| 11 | C02-00881 | GARRISON, ALAN | not recorded | M | C02 Boise | (208) 555-4313 | Insulin glargine | none known | High-risk medicine | 2026-02-17 | E10175229  GARRISON JR, ALAN, born 03/05/1994, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded.<br>E17046987  GARRISON SR, ALAN, born 10/31/1963, M. Plan: none on file. Drugs: none active. Allergies: none known. | No birth date at Camas. Same address and phone as GARRISON JR, ALAN (born 03/05/1994, E10175229) or GARRISON SR, ALAN (born 10/31/1963, E17046987). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: YOUNG, GREGORY NP. | 40 | 7.3 |
| 12 | C09-00065 | MORRIS, KEITH | not recorded | M | C09 Emmett | (208) 555-8893 | Levetiracetam | nothing recorded | High-risk medicine | 2026-02-17 | E14124959  MORRIS SR, KEITH, born 02/02/1957, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded.<br>E19806462  MORRIS JR, KEITH, born 03/20/1982, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded. | No birth date at Camas. Same address and phone as MORRIS SR, KEITH (born 02/02/1957, E14124959) or MORRIS JR, KEITH (born 03/20/1982, E19806462). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: HENDRICKS, ABIGAIL NP. | 40 | 8 |
| 13 | C03-01502 | TANNER, S | 07/04/2019 | F | C03 Meridian | (208) 555-8038 | Insulin lispro | none known | High-risk medicine | 2026-02-18 | E13755420  TANNER, SOPHIE, born 07/04/2019, F. Plan: MTNWES MWB640222744 / person 04. Drugs: none active. Allergies: nothing recorded.<br>E18853458  TANNER, SARAH, born 07/04/2019, F. Plan: MTNWES MWB640222744 / person 03. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "S". It could be SOPHIE (E13755420, person code 04) or SARAH (E18853458, person code 03): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. Prescriber on file: INGRAM, PAUL NP. | 40 | 8.7 |
| 14 | C02-00531 | GARRISON, NATALIE | 02/24/1987 | F | C02 Boise | (986) 555-9318 | Albuterol hfa, Hydrochlorothiazide, Levetiracetam | none known | High-risk medicine | 2026-02-20 | E19196586  HENDRICKS, NATALIE, born 02/24/1987, F. Plan: SAGEBR SBH207125270 / person 02. Drugs: none active. Allergies: nothing recorded. | Same name and birth date, but ZIP, address and phone all differ and no plan number can be compared. Camas surname is GARRISON; its e-prescriptions say HENDRICKS. | Ask the patient for a previous address, phone or plan number. Same patient if they know 4169 W FEDERAL DR, 83709. Prescriber on file: HENDRICKS, ABIGAIL NP. | 40 | 9.3 |
| 15 | C03-00997 | BROWN, JOHN W | 12/23/1976 | M | C03 Meridian | (208) 555-8318 | Apixaban | none known | High-risk medicine | 2026-02-21 | E16714109  BROWN, JOHN W, born 12/21/1976, M. Plan: GEMCAR GCX671598566 / person 01. Drugs: none active. Allergies: none known. | Same name and middle initial but birth date 12/23/1976 at Camas, 12/21/1976 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 12/21/1976 is right and 12154 ELIZABETH WAY APT 12, 83646 is known to them. Prescriber on file: MURPHY, TIFFANY MD. | 40 | 10 |
| 16 | C04-01543 | EGBERT, SHELBY | 02/02/1996 | F | C04 Nampa | (208) 555-2009 | Escitalopram, Insulin lispro | none known | High-risk medicine | 2026-02-21 | E12739207  LINDQUIST, SHELBY, born 02/02/1996, F. Plan: SAGEBR SBH322764379 / person 02. Drugs: none active. Allergies: none known. | Same name and birth date, but ZIP, address and phone all differ and no plan number can be compared. Camas surname is EGBERT; its e-prescriptions say LINDQUIST. | Ask the patient for a previous address, phone or plan number. Same patient if they know 10069 COLLISTER LN UNIT B, 83686. Prescriber on file: MONTAGUE, MARTHA MD; NIELSON, ANDREW DO. | 40 | 10.7 |
| 17 | C11-00642 | ROCKWOOD, J | 06/30/2021 | M | C11 Ontario | (208) 555-3153 | Levetiracetam | none known | High-risk medicine | 2026-02-23 | E12595186  ROCKWOOD, JOSHUA, born 06/30/2021, M. Plan: SAGEBR SBH495815409 / person 04. Drugs: none active. Allergies: nothing recorded.<br>E13563045  ROCKWOOD, JACOB, born 06/30/2021, M. Plan: SAGEBR SBH495815409 / person 03. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "J". It could be JOSHUA (E12595186, person code 04) or JACOB (E13563045, person code 03): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. Prescriber on file: INGRAM, PAUL NP. | 40 | 11.3 |
| 18 | C08-00417 | SALIM, KHALID | 01/01/1999 | M | C08 Twin Falls | (208) 555-3679 | Lithium carbonate | nothing recorded | High-risk medicine | 2026-02-26 | E15611521  SALIM, KHALID, born 01/01/1999, M. Plan: IDMCD 66331375 / person 01. Drugs: none active. Allergies: none known. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E15611521 (IDMCD 66331375 / person 01). Prescriber on file: RASMUSSEN, JACK NP. | 40 | 12 |
| 19 | C08-01293 | JOHNSON, MARY L | 11/28/1978 | F | C08 Twin Falls | (986) 555-7347 | Insulin glargine | none known | High-risk medicine | 2026-02-27 | E10138299  JOHNSON, MARY L, born 11/26/1978, F. Plan: GEMCAR GCX487231061 / person 01. Drugs: none active. Allergies: none known. | Same name and middle initial but birth date 11/28/1978 at Camas, 11/26/1978 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 11/26/1978 is right and 6644 E ROOSEVELT ST, 83301 is known to them. Prescriber on file: OSTLER, MARILYN NP. | 40 | 12.7 |
| 20 | C04-01940 | ANDERSON, MICHAEL J | 03/26/1966 | M | C04 Nampa | (208) 555-3565 | Warfarin sodium | none known | High-risk medicine | 2026-02-28 | E17070188  ANDERSON, MICHAEL J, born 03/26/1965, M. Plan: GEMCAR GCX131274874 / person 01. Drugs: none active. Allergies: none known. | Same name and middle initial but birth date 03/26/1966 at Camas, 03/26/1965 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 03/26/1965 is right and 9880 USTICK RD, 83686 is known to them. Prescriber on file: QUIGLEY, VERNON DO. | 40 | 13.3 |
| 21 | C08-00503 | SUBEDI, CHANDRA | 01/01/1995 | F | C08 Twin Falls | (208) 555-6875 | Insulin glargine | nothing recorded | High-risk medicine | 2026-02-28 | E12576486  SUBEDI, CHANDRA, born 01/01/1995, F. Plan: IDMCD 93087393 / person 01. Drugs: none active. Allergies: none known. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E12576486 (IDMCD 93087393 / person 01). Prescriber on file: ZOLLINGER, SAMUEL NP. | 40 | 14 |
| 22 | C08-01481 | BHANDARI, HARI | 01/01/1968 | M | C08 Twin Falls | (986) 555-5265 | Digoxin | none known | High-risk medicine | 2026-03-01 | E11291356  BHANDARI, HARI, born 01/01/1968, M. Plan: IDMCD 93662901 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E11291356 (IDMCD 93662901 / person 01). Prescriber on file: HATCH, JULIE MD. | 40 | 14.7 |
| 23 | C05-01485 | NIELSEN, DAVID | not recorded | M | C05 Caldwell | (986) 555-8045 | Insulin glargine | nothing recorded | High-risk medicine | 2026-03-05 | E10700201  NIELSEN SR, DAVID, born 02/18/1957, M. Plan: SAGEBR SBH425256971 / person 01. Drugs: none active. Allergies: none known.<br>E12706948  NIELSEN JR, DAVID, born 03/26/1985, M. Plan: SAGEBR SBH425256971 / person 03. Drugs: none active. Allergies: nothing recorded. | No birth date at Camas. Same address and phone as NIELSEN SR, DAVID (born 02/18/1957, E10700201) or NIELSEN JR, DAVID (born 03/26/1985, E12706948). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: WOODRUFF, LEONARD NP. | 40 | 15.3 |
| 24 | C08-01689 | BROWN, LINDA K | 01/25/1955 | F | C08 Twin Falls | (208) 555-4429 | Lithium carbonate | nothing recorded | High-risk medicine | 2026-03-05 | E19757423  BROWN, LINDA K, born 01/25/1965, F. Plan: GEMCAR GCX707124450 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 01/25/1955 at Camas, 01/25/1965 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 01/25/1965 is right and 2524 LATAH RD, 83301 is known to them. Prescriber on file: TRUMBLE, BRANDON DO. | 40 | 16 |
| 25 | C09-00768 | DALTON, ROGER | not recorded | M | C09 Emmett | (208) 555-5895 | Lamotrigine | nothing recorded | High-risk medicine | 2026-03-05 | E12168395  DALTON JR, ROGER, born 12/18/1977, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded.<br>E18141708  DALTON SR, ROGER, born 06/17/1951, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded. | No birth date at Camas. Same address and phone as DALTON JR, ROGER (born 12/18/1977, E12168395) or DALTON SR, ROGER (born 06/17/1951, E18141708). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: WOODRUFF, LEONARD NP. | 40 | 16.7 |
| 26 | C09-00489 | HUGHES, A | 03/17/2013 | F | C09 Emmett | (208) 555-7189 | Levetiracetam | nothing recorded | High-risk medicine | 2026-03-06 | E16867844  HUGHES, AVA, born 03/17/2013, F. Plan: MTNWES MWB537241735 / person 03. Drugs: none active. Allergies: nothing recorded.<br>E18798282  HUGHES, ABBY, born 03/17/2013, F. Plan: MTNWES MWB537241735 / person 04. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "A". It could be AVA (E16867844, person code 03) or ABBY (E18798282, person code 04): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. Prescriber on file: CLARK, JACQUELINE MD. | 40 | 17.3 |
| 27 | C01-01427 | LEAVITT, GARY | 09/04/1950 | M | C01 Boise | (208) 555-8541 | Amlodipine, Atorvastatin, Levothyroxine, Omeprazole | nothing recorded | Two patients on one profile | 2026-02-09 | E19738093  LEAVITT, GARY, born 09/04/1950, M. Plan: GEMCAR GCX294972592 / person 01. Drugs: none active. Allergies: nothing recorded. | Two patients named LEAVITT, GARY appear to share this profile. E-prescriptions arrived for two birth dates.<br>Born 09/04/1950: Omeprazole (Rx 460012, SANDERS, MARK NP), Levothyroxine (Rx 460042, SANDERS, MARK NP)<br>Born 01/22/1982: Amlodipine (Rx 460064, LUNDGREN, HUNTER NP), Atorvastatin (Rx … | Call the prescribers to confirm which patient each prescription, and the fill history and allergies, belong to. Then separate: born 09/04/1950 goes to E19738093; born 01/22/1982 gets a new profile (none found in RxCentral). | 120 | 19.3 |
| 28 | C01-01597 | OLSEN, DAVID | 06/06/1947 | M | C01 Boise | (208) 555-4501 | Bupropion xl, Escitalopram, Sertraline, Trazodone | none known | Two patients on one profile | 2026-02-09 | E11236974  OLSEN, DAVID, born 06/06/1947, M. Plan: GEMCAR GCX129271045 / person 01. Drugs: Apixaban. Allergies: SULF, TETR. | Two patients named OLSEN, DAVID appear to share this profile. E-prescriptions arrived for two birth dates.<br>Born 06/06/1947: Trazodone (Rx 459823, CLARK, JACQUELINE MD), Sertraline (Rx 459857, MENDIOLA, TIMOTHY DO)<br>Born 08/25/1977: Escitalopram (Rx 459884, YBARRA, WILLIAM NP), Bupropion xl (Rx … | Call the prescribers to confirm which patient each prescription, and the fill history and allergies, belong to. Then separate: born 06/06/1947 goes to E11236974; born 08/25/1977 gets a new profile (none found in RxCentral). | 120 | 21.3 |
| 29 | C02-01707 | VANCE, MICHAEL C | 07/07/1957 | M | C02 Boise | (986) 555-4651 | Bupropion xl, Losartan, Montelukast, Sertraline | none known | Two patients on one profile | 2026-02-11 | E13691875  VANCE, MICHAEL C, born 07/07/1957, M. Plan: GEMCAR GCX867697143 / person 01. Drugs: Cetirizine, Metformin, Warfarin sodium. Allergies: none known. | Two patients named VANCE, MICHAEL C appear to share this profile. E-prescriptions arrived for two birth dates.<br>Born 07/07/1957: Bupropion xl (Rx 460368, MCKINNON, CHARLES MD), Montelukast (Rx 460391, WOOD, COOPER PA)<br>Born 02/05/1985: Losartan (Rx 460412, WOOD, OLIVER PA), Sertraline (Rx … | Call the prescribers to confirm which patient each prescription, and the fill history and allergies, belong to. Then separate: born 07/07/1957 goes to E13691875; born 02/05/1985 gets a new profile (none found in RxCentral). | 120 | 23.3 |
| 30 | C03-00043 | HAMMOND, SUSAN E | 10/02/1952 | F | C03 Meridian | (208) 555-8146 | Amlodipine, Atorvastatin, Metformin, Trazodone | none known | Two patients on one profile | 2026-02-12 | E12501982  HAMMOND, SUSAN E, born 10/02/1952, F. Plan: GEMCAR GCX103652830 / person 01. Drugs: none active. Allergies: none known. | Two patients named HAMMOND, SUSAN E appear to share this profile. E-prescriptions arrived for two birth dates.<br>Born 10/02/1952: Atorvastatin (Rx 460305, MADSEN, AARON DO), Amlodipine (Rx 460329, MADSEN, AARON DO)<br>Born 04/08/1970: Metformin (Rx 460337, GOICOECHEA, DIANE DO), Trazodone (Rx … | Call the prescribers to confirm which patient each prescription, and the fill history and allergies, belong to. Then separate: born 10/02/1952 goes to E12501982; born 04/08/1970 gets a new profile (none found in RxCentral). | 120 | 25.3 |
| 31 | C10-00078 | PICKETT, KAREN C | 12/17/1950 | F | C10 Payette | (208) 555-0953 | Bupropion xl, Gabapentin, Lisinopril, Trazodone | none known | Two patients on one profile | 2026-02-15 | E18685921  PICKETT, KAREN C, born 12/17/1950, F. Plan: GEMCAR GCX267475619 / person 01. Drugs: none active. Allergies: none known. | Two patients named PICKETT, KAREN C appear to share this profile. E-prescriptions arrived for two birth dates.<br>Born 12/17/1950: Gabapentin (Rx 460199, WILLIAMS, MARK DO), Lisinopril (Rx 460216, WEST, CURTIS DO)<br>Born 12/31/1982: Trazodone (Rx 460251, ROSS, GRACE MD), Bupropion xl (Rx 460275, … | Call the prescribers to confirm which patient each prescription, and the fill history and allergies, belong to. Then separate: born 12/17/1950 goes to E18685921; born 12/31/1982 gets a new profile (none found in RxCentral). | 120 | 27.3 |
| 32 | C03-01476 | HOLBROOK, WILLIAM | 09/22/1955 | M | C03 Meridian | (986) 555-2374 | Albuterol hfa, Amlodipine, Metoprolol succ er, Omeprazole | none known | Two patients on one profile | 2026-02-18 | E14037131  HOLBROOK, WILLIAM, born 09/22/1955, M. Plan: GEMCAR GCX221205262 / person 01. Drugs: Apixaban, Insulin lispro, Warfarin sodium. Allergies: none known. | Two patients named HOLBROOK, WILLIAM appear to share this profile. E-prescriptions arrived for two birth dates.<br>Born 09/22/1955: Metoprolol succ er (Rx 459924, CALDWELL, ELI NP), Omeprazole (Rx 459935, CALDWELL, ELI NP)<br>Born 08/22/1984: Albuterol hfa (Rx 459942, CROCKETT, CALEB MD), … | Call the prescribers to confirm which patient each prescription, and the fill history and allergies, belong to. Then separate: born 09/22/1955 goes to E14037131; born 08/22/1984 gets a new profile (none found in RxCentral). | 120 | 29.3 |
| 33 | C06-00611 | ETCHEVERRY, JOHN | 10/12/1952 | M | C06 Mountain Home | (208) 555-8866 | Gabapentin, Hydrochlorothiazide, Levothyroxine, Montelukast | none known | Two patients on one profile | 2026-02-20 | E12273760  ETCHEVERRY, JOHN, born 10/12/1952, M. Plan: GEMCAR GCX501175946 / person 01. Drugs: none active. Allergies: nothing recorded. | Two patients named ETCHEVERRY, JOHN appear to share this profile. E-prescriptions arrived for two birth dates.<br>Born 10/12/1952: Montelukast (Rx 460138, WEATHERBY, LISA MD), Levothyroxine (Rx 460161, WEATHERBY, LISA MD)<br>Born 06/11/1981: Gabapentin (Rx 460163, OSTLER, MARILYN NP), … | Call the prescribers to confirm which patient each prescription, and the fill history and allergies, belong to. Then separate: born 10/12/1952 goes to E12273760; born 06/11/1981 gets a new profile (none found in RxCentral). | 120 | 31.3 |
| 34 | C10-00675 | TORRES, ANA T | 06/02/1949 | F | C10 Payette | (208) 555-0773 | Amlodipine, Escitalopram, Gabapentin, Trazodone | none known | Two patients on one profile | 2026-02-27 | E19411859  TORRES, ANA T, born 06/02/1949, F. Plan: GEMCAR GCX186051357 / person 01. Drugs: Amlodipine. Allergies: none known. | Two patients named TORRES, ANA T appear to share this profile. E-prescriptions arrived for two birth dates.<br>Born 06/02/1949: Amlodipine (Rx 460462, COLLINS, EMILY MD), Trazodone (Rx 460470, COLLINS, EMILY MD)<br>Born 01/15/1979: Escitalopram (Rx 460507, MURPHY, TIFFANY MD), Gabapentin (Rx … | Call the prescribers to confirm which patient each prescription, and the fill history and allergies, belong to. Then separate: born 06/02/1949 goes to E19411859; born 01/15/1979 gets a new profile (none found in RxCentral). | 120 | 33.3 |
| 35 | C02-01836 | ERICKSON, DEBORAH | 02/08/1950 | F | C02 Boise | (208) 555-5620 | Montelukast | none known | Regular medicine | 2026-02-14 | E12388327  ERICKSON, DEBORAH S, born 02/08/1950, F. Plan: PDPB 7J72FH1JF50 / person 01. Drugs: none active. Allergies: none known. | Same name and birth date, but ZIP, address and phone all differ and no plan number can be compared. | Ask the patient for a previous address, phone or plan number. Same patient if they know 711 W FORT DR UNIT B, 83706. Prescriber on file: ROBINSON, KELLY PA. | 40 | 34 |

… (more columns in the original file)

**Sheet: Loaded without review**

| Possible duplicates loaded as NEW without review: follow up after opening |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each of these patients may already have an RxCentral profile. They are not locked and can fill. Until settled, interaction and allergy screening sees only the Camas half of the record, so check the profile shown before the first fill. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The order is by medicine risk, then by next refill. If they prove to be one patient, store staff merge the two profiles (30 minutes). Policy PHS-204 3.2 allows 60 days: finish by April 9, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | PAT\_NO | Patient (Camas) | Birth date | Camas store and patient city | Camas phone | Active Camas drugs | Camas allergies | Next refill due from Feb 8 | RxCentral profile(s) it may duplicate | What is in doubt | What would settle it | Outcome | Done by and date |
| 1 | C04-00600 | HERNANDEZ, LUIS M | 04/23/1951 | C04 Nampa | (986) 555-5091 | Triamcinolone | nothing recorded | 2026-02-12 | E10063234  HERNANDEZ, LUIS M, born 04/21/1951, M. Plan: PDPA 3H33F18AK77 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 04/23/1951 at Camas, 04/21/1951 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 04/21/1951 is right and 4489 GARY WAY UNIT E, 83651 is known to them. Prescriber on file: EASTMAN, EMMA DO. |   |   |
| 2 | C08-01296 | GURUNG, KRISHNA | 01/01/1979 | C08 Twin Falls | (986) 555-8170 | Fluticasone | none known | 2026-02-12 | E15647258  GURUNG, KRISHNA, born 01/01/1979, M. Plan: IDMCD 85938551 / person 01. Drugs: none active. Allergies: none known. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E15647258 (IDMCD 85938551 / person 01). Prescriber on file: SHELTON, KEVIN MD. |   |   |
| 3 | C05-00586 | MURPHY, GARY | not recorded | C05 Caldwell | (208) 555-6559 | Cetirizine | none known | 2026-02-14 | E11426210  MURPHY JR, GARY, born 08/03/1990, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded.<br>E13510100  MURPHY SR, GARY, born 12/11/1963, M. Plan: none on file. Drugs: none active. Allergies: none known. | No birth date at Camas. Same address and phone as MURPHY JR, GARY (born 08/03/1990, E11426210) or MURPHY SR, GARY (born 12/11/1963, E13510100). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: REED, ZACHARY NP. |   |   |
| 4 | C09-00164 | BLACKBURN, ALAN | not recorded | C09 Emmett | (208) 555-8752 | Cetirizine | nothing recorded | 2026-02-14 | E15299117  BLACKBURN JR, ALAN, born 10/11/1981, M. Plan: SAGEBR SBH420615090 / person 03. Drugs: none active. Allergies: nothing recorded.<br>E17870065  BLACKBURN SR, ALAN, born 12/09/1957, M. Plan: SAGEBR SBH420615090 / person 01. Drugs: none active. Allergies: none known. | No birth date at Camas. Same address and phone as BLACKBURN JR, ALAN (born 10/11/1981, E15299117) or BLACKBURN SR, ALAN (born 12/09/1957, E17870065). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: GOICOECHEA, DIANE DO. |   |   |
| 5 | C01-00391 | DAVIS, PATRICIA A | 07/24/1956 | C01 Boise | (208) 555-1504 | Omeprazole | none known | 2026-02-15 | E11484886  DAVIS, PATRICIA A, born 07/22/1956, F. Plan: PDPA 1BA9HA1KD82 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 07/24/1956 at Camas, 07/22/1956 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 07/22/1956 is right and 8535 BOISE AVE, 83704 is known to them. Prescriber on file: EASTMAN, SHARON MD. |   |   |
| 6 | C04-00164 | MCBRIDE, PAUL | not recorded | C04 Nampa | (986) 555-4867 | Hydrocortisone | none known | 2026-02-16 | E12410231  MCBRIDE SR, PAUL, born 10/02/1951, M. Plan: MTNWES MWB388395056 / person 01. Drugs: none active. Allergies: none known.<br>E19938363  MCBRIDE JR, PAUL, born 07/03/1975, M. Plan: MTNWES MWB388395056 / person 03. Drugs: none active. Allergies: nothing recorded. | No birth date at Camas. Same address and phone as MCBRIDE SR, PAUL (born 10/02/1951, E12410231) or MCBRIDE JR, PAUL (born 07/03/1975, E19938363). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: MARTIN, ANDREA DO. |   |   |
| 7 | C05-01013 | WILLIAMS, DAVID R | 09/24/1971 | C05 Caldwell | (208) 555-1781 | Hydrocortisone | none known | 2026-02-16 | E13875899  WILLIAMS, DAVID R, born 09/23/1971, M. Plan: GEMCAR GCX350162151 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 09/24/1971 at Camas, 09/23/1971 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 09/23/1971 is right and 8911 W COTTONWOOD WAY UNIT D, 83605 is known to them. Prescriber on file: MORRIS, ABIGAIL MD. |   |   |
| 8 | C05-00057 | SMITH, JENNIFER L | 01/27/1967 | C05 Caldwell | (986) 555-7986 | Hydrocortisone | none known | 2026-02-17 | E10796464  SMITH, JENNIFER L, born 01/25/1967, F. Plan: GEMCAR GCX852164141 / person 01. Drugs: none active. Allergies: none known. | Same name and middle initial but birth date 01/27/1967 at Camas, 01/25/1967 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 01/25/1967 is right and 1722 N FALLS WAY UNIT A, 83607 is known to them. Prescriber on file: MADSEN, TARA DO. |   |   |
| 9 | C06-00731 | BERGSTROM, L | 03/15/2020 | C06 Mountain Home | (208) 555-2817 | Triamcinolone | none known | 2026-02-17 | E16170725  BERGSTROM, LOGAN, born 03/15/2020, M. Plan: MTNWES MWB663189496 / person 03. Drugs: none active. Allergies: none known.<br>E16357089  BERGSTROM, LUCAS, born 03/15/2020, M. Plan: MTNWES MWB663189496 / person 04. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "L". It could be LOGAN (E16170725, person code 03) or LUCAS (E16357089, person code 04): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. Prescriber on file: HALL, DOUGLAS MD. |   |   |
| 10 | C08-00437 | IBRAHIM, MARYAM | 01/01/1955 | C08 Twin Falls | (986) 555-2259 | Omeprazole | none known | 2026-02-17 | E16513293  IBRAHIM, MARYAM, born 01/01/1955, F. Plan: IDMCD 48281408 / person 01. Drugs: none active. Allergies: none known. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E16513293 (IDMCD 48281408 / person 01). Prescriber on file: HILL, JENNA PA. |   |   |
| 11 | C03-01605 | REED, ALAN | not recorded | C03 Meridian | (986) 555-0918 | Omeprazole | none known | 2026-02-18 | E14357677  REED JR, ALAN, born 12/22/1993, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded.<br>E19539301  REED SR, ALAN, born 08/14/1962, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded. | No birth date at Camas. Same address and phone as REED JR, ALAN (born 12/22/1993, E14357677) or REED SR, ALAN (born 08/14/1962, E19539301). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: HUNTSMAN, KEITH NP. |   |   |
| 12 | C04-00524 | TAYLOR, KAREN S | 08/21/1977 | C04 Nampa | (208) 555-7630 | Omeprazole | none known | 2026-02-18 | E13802646  TAYLOR, KAREN S, born 08/21/1978, F. Plan: GEMCAR GCX612965896 / person 01. Drugs: none active. Allergies: none known. | Same name and middle initial but birth date 08/21/1977 at Camas, 08/21/1978 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 08/21/1978 is right and 8939 E COLLISTER CT, 83686 is known to them. Prescriber on file: MYERS, BRYCE NP. |   |   |
| 13 | C02-00936 | MILLER, ROBERT E | 11/25/1968 | C02 Boise | (208) 555-9661 | Triamcinolone | none known | 2026-02-19 | E18551657  MILLER, ROBERT E, born 11/25/1967, M. Plan: GEMCAR GCX591832392 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 11/25/1968 at Camas, 11/25/1967 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 11/25/1967 is right and 12212 S BROADWAY DR, 83704 is known to them. Prescriber on file: SPENCER, THOMAS DO. |   |   |
| 14 | C01-01150 | RODRIGUEZ, ROSA M | 02/22/1962 | C01 Boise | (208) 555-2820 | Omeprazole | none known | 2026-02-20 | E14855770  RODRIGUEZ, ROSA M, born 02/21/1962, F. Plan: GEMCAR GCX104543147 / person 01. Drugs: none active. Allergies: none known. | Same name and middle initial but birth date 02/22/1962 at Camas, 02/21/1962 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 02/21/1962 is right and 8815 S USTICK AVE APT 35, 83704 is known to them. Prescriber on file: HALL, DOUGLAS MD. |   |   |
| 15 | C06-00495 | SHUMWAY, H | 12/09/2017 | C06 Mountain Home | (208) 555-9058 | Hydrocortisone | none known | 2026-02-24 | E13335376  SHUMWAY, HUDSON, born 12/09/2017, M. Plan: MTNWES MWB247474112 / person 04. Drugs: none active. Allergies: nothing recorded.<br>E14292120  SHUMWAY, HENRY, born 12/09/2017, M. Plan: MTNWES MWB247474112 / person 03. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "H". It could be HUDSON (E13335376, person code 04) or HENRY (E14292120, person code 03): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. Prescriber on file: HATCH, JULIE MD. |   |   |
| 16 | C08-00459 | BHANDARI, CHANDRA | 01/01/1992 | C08 Twin Falls | (986) 555-9401 | Fluticasone | none known | 2026-02-27 | E15352706  BHANDARI, CHANDRA, born 01/01/1992, F. Plan: IDMCD 58548161 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E15352706 (IDMCD 58548161 / person 01). Prescriber on file: CALDWELL, ELI NP. |   |   |
| 17 | C08-00397 | WARSAME, ABDI | 01/01/1954 | C08 Twin Falls | (208) 555-6155 | Hydrocortisone | none known | 2026-02-28 | E10692972  WARSAME, ABDI, born 01/01/1954, M. Plan: IDMCD 58263639 / person 01. Drugs: none active. Allergies: none known. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E10692972 (IDMCD 58263639 / person 01). Prescriber on file: ALLEN, RONALD MD. |   |   |
| 18 | C04-01445 | JOHNSON, RICHARD D | 11/23/1970 | C04 Nampa | (208) 555-3933 | Fluticasone | nothing recorded | 2026-03-01 | E10089499  JOHNSON, RICHARD D, born 11/23/1971, M. Plan: GEMCAR GCX539857470 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 11/23/1970 at Camas, 11/23/1971 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 11/23/1971 is right and 8663 ASH ST UNIT E, 83651 is known to them. Prescriber on file: EASTMAN, EMMA DO. |   |   |
| 19 | C02-00172 | HASSAN, MOHAMED | 01/01/1989 | C02 Boise | (208) 555-9484 | Fluticasone | nothing recorded | 2026-03-03 | E10489062  HASSAN, MOHAMED, born 01/01/1989, M. Plan: IDMCD 16821603 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E10489062 (IDMCD 16821603 / person 01). Prescriber on file: ABBOTT, JACQUELINE MD. |   |   |
| 20 | C04-02063 | JONES, WILLIAM H | 02/24/1964 | C04 Nampa | (208) 555-9313 | Docusate | none known | 2026-03-05 | E12720929  JONES, WILLIAM H, born 02/24/1963, M. Plan: GEMCAR GCX341243966 / person 01. Drugs: none active. Allergies: none known. | Same name and middle initial but birth date 02/24/1964 at Camas, 02/24/1963 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 02/24/1963 is right and 2660 JEFFERSON AVE, 83651 is known to them. Prescriber on file: HALL, DOUGLAS MD. |   |   |
| 21 | C04-00506 | EASTMAN, STEVEN | not recorded | C04 Nampa | (986) 555-8834 | Omeprazole | none known | 2026-03-06 | E11792631  EASTMAN JR, STEVEN, born 02/17/1993, M. Plan: MTNWES MWB824843269 / person 03. Drugs: none active. Allergies: nothing recorded.<br>E18431567  EASTMAN SR, STEVEN, born 01/18/1963, M. Plan: MTNWES MWB824843269 / person 01. Drugs: none active. Allergies: nothing recorded. | No birth date at Camas. Same address and phone as EASTMAN JR, STEVEN (born 02/17/1993, E11792631) or EASTMAN SR, STEVEN (born 01/18/1963, E18431567). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. Prescriber on file: YBARRA, WILLIAM NP. |   |   |
| 22 | C01-00094 | NUR, MOHAMED | 01/01/1988 | C01 Boise | (208) 555-7393 | none active | none known |   | E16220881  NUR, MOHAMED, born 01/01/1988, M. Plan: IDMCD 28654706 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E16220881 (IDMCD 28654706 / person 01). |   |   |
| 23 | C01-01237 | BHANDARI, HARI | 01/01/1978 | C01 Boise | (208) 555-0918 | none active | none known |   | E14466859  BHANDARI, HARI, born 01/01/1978, M. Plan: IDMCD 18972490 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E14466859 (IDMCD 18972490 / person 01). |   |   |
| 24 | C01-01821 | RAWLINGS, G | 10/04/2021 | C01 Boise | (208) 555-2703 | none active | none known |   | E14872214  RAWLINGS, GABRIELLE, born 10/04/2021, F. Plan: MTNWES MWB227070763 / person 04. Drugs: none active. Allergies: nothing recorded.<br>E19827704  RAWLINGS, GRACE, born 10/04/2021, F. Plan: MTNWES MWB227070763 / person 03. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "G". It could be GABRIELLE (E14872214, person code 04) or GRACE (E19827704, person code 03): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. |   |   |
| 25 | C02-00318 | BARNES, TERRY | not recorded | C02 Boise | (208) 555-5630 | none active | none known |   | E12927921  BARNES JR, TERRY, born 09/22/1987, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded.<br>E18006705  BARNES SR, TERRY, born 12/02/1963, M. Plan: none on file. Drugs: none active. Allergies: none known. | No birth date at Camas. Same address and phone as BARNES JR, TERRY (born 09/22/1987, E12927921) or BARNES SR, TERRY (born 12/02/1963, E18006705). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. |   |   |
| 26 | C02-00779 | ADEN, HASSAN | 01/01/2000 | C02 Boise | (986) 555-4884 | none active | none known |   | E14752399  ADEN, HASSAN, born 01/01/2000, M. Plan: IDMCD 60429046 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E14752399 (IDMCD 60429046 / person 01). |   |   |
| 27 | C02-01913 | POWELL, C | 05/07/2009 | C02 Boise | (208) 555-9329 | none active | nothing recorded |   | E10165478  POWELL, CHLOE, born 05/07/2009, F. Plan: MTNWES MWB728789304 / person 03. Drugs: none active. Allergies: none known.<br>E11512864  POWELL, CLARA, born 05/07/2009, F. Plan: MTNWES MWB728789304 / person 04. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "C". It could be CHLOE (E10165478, person code 03) or CLARA (E11512864, person code 04): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. |   |   |
| 28 | C03-00659 | CAMPBELL, AUSTIN | 05/09/1990 | C03 Meridian | (208) 555-4645 | none active | COD |   | E16012642  CAMPBELL, AUSTIN, born 05/09/1990, M. Plan: IDMCD 18221152 / person 01. Drugs: Atorvastatin, Bupropion xl, Montelukast. Allergies: COD. | Same name and birth date, but ZIP, address and phone all differ and no plan number can be compared. | Ask the patient for a previous address, phone or plan number. Same patient if they know 12175 N CEDAR LN, 83642. |   |   |
| 29 | C03-01693 | HOLBROOK, DAVID | not recorded | C03 Meridian | (208) 555-6464 | none active | nothing recorded |   | E13349133  HOLBROOK SR, DAVID, born 10/13/1961, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded.<br>E16360043  HOLBROOK JR, DAVID, born 12/20/1986, M. Plan: none on file. Drugs: none active. Allergies: nothing recorded. | No birth date at Camas. Same address and phone as HOLBROOK SR, DAVID (born 10/13/1961, E13349133) or HOLBROOK JR, DAVID (born 12/20/1986, E16360043). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. |   |   |
| 30 | C03-01704 | RADFORD, O | 05/07/2020 | C03 Meridian | (208) 555-6765 | none active | none known |   | E13403069  RADFORD, OLIVER, born 05/07/2020, M. Plan: GEMCAR GCX671829914 / person 04. Drugs: none active. Allergies: nothing recorded.<br>E18238189  RADFORD, OWEN, born 05/07/2020, M. Plan: GEMCAR GCX671829914 / person 03. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "O". It could be OLIVER (E13403069, person code 04) or OWEN (E18238189, person code 03): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. |   |   |
| 31 | C03-01803 | JONES, SARAH E | 04/26/1964 | C03 Meridian | (208) 555-8635 | none active | nothing recorded |   | E18767704  JONES, SARAH E, born 04/26/1965, F. Plan: GEMCAR GCX533496368 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 04/26/1964 at Camas, 04/26/1965 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 04/26/1965 is right and 8384 CEDAR AVE UNIT C, 83646 is known to them. |   |   |
| 32 | C04-00271 | WOODS, ROGER | not recorded | C04 Nampa | (208) 555-2856 | none active | nothing recorded |   | E10646539  WOODS JR, ROGER, born 12/20/1984, M. Plan: SAGEBR SBH418981970 / person 03. Drugs: none active. Allergies: nothing recorded.<br>E14942226  WOODS SR, ROGER, born 07/06/1960, M. Plan: SAGEBR SBH418981970 / person 01. Drugs: none active. Allergies: none known. | No birth date at Camas. Same address and phone as WOODS JR, ROGER (born 12/20/1984, E10646539) or WOODS SR, ROGER (born 07/06/1960, E14942226). | Obtain the birth date from the patient or the prescriber. It points to one of the two profiles. |   |   |
| 33 | C04-00492 | MILLER, SUSAN M | 10/25/1942 | C04 Nampa | (986) 555-9938 | none active | none known |   | E18845568  MILLER, SUSAN M, born 10/25/1952, F. Plan: PDPA 1K73HH6GD51 / person 01. Drugs: none active. Allergies: none known. | Same name and middle initial but birth date 10/25/1942 at Camas, 10/25/1952 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 10/25/1952 is right and 8474 W BANNOCK DR UNIT C, 83686 is known to them. |   |   |
| 34 | C04-01595 | DECKER, N | 05/06/2016 | C04 Nampa | (208) 555-7066 | none active | nothing recorded |   | E15526084  DECKER, NOAH, born 05/06/2016, M. Plan: GEMCAR GCX194945366 / person 03. Drugs: none active. Allergies: none known.<br>E15673869  DECKER, NATHAN, born 05/06/2016, M. Plan: GEMCAR GCX194945366 / person 04. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "N". It could be NOAH (E15526084, person code 03) or NATHAN (E15673869, person code 04): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. |   |   |
| 35 | C05-00813 | MARTINEZ, JOSE A | 10/23/1957 | C05 Caldwell | (208) 555-2687 | none active | none known |   | E11583581  MARTINEZ, JOSE A, born 10/23/1967, M. Plan: GEMCAR GCX154547319 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 10/23/1957 at Camas, 10/23/1967 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 10/23/1967 is right and 11256 S IDAHO ST APT 34, 83607 is known to them. |   |   |
| 36 | C05-01430 | GONZALEZ, JESUS R | 07/23/1956 | C05 Caldwell | (986) 555-2711 | none active | nothing recorded |   | E19325210  GONZALEZ, JESUS R, born 07/22/1956, M. Plan: PDPA 5G64FA8GG80 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 07/23/1956 at Camas, 07/22/1956 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 07/22/1956 is right and 5602 MAPLE GROVE DR, 83605 is known to them. |   |   |
| 37 | C08-00114 | WILLIAMS, THOMAS P | 03/26/1967 | C08 Twin Falls | (986) 555-8189 | none active | none known |   | E17136016  WILLIAMS, THOMAS P, born 03/24/1967, M. Plan: GEMCAR GCX426714109 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and middle initial but birth date 03/26/1967 at Camas, 03/24/1967 in RxCentral. Address and phone differ. A typing slip or two people. | Ask the patient for birth date and previous address or phone, or ask the prescriber for the birth date. Same patient if 03/24/1967 is right and 2044 W CANYON RD UNIT B, 83301 is known to them. |   |   |
| 38 | C08-00484 | HUSSEIN, KHADIJA | 01/01/1970 | C08 Twin Falls | (986) 555-1830 | none active | nothing recorded |   | E10633280  HUSSEIN, KHADIJA, born 01/01/1970, F. Plan: IDMCD 92405673 / person 01. Drugs: none active. Allergies: nothing recorded. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E10633280 (IDMCD 92405673 / person 01). |   |   |
| 39 | C08-00669 | FARAH, HAWA | 01/01/1955 | C08 Twin Falls | (208) 555-2164 | none active | none known |   | E19146568  FARAH, HAWA, born 01/01/1955, F. Plan: IDMCD 87437881 / person 01. Drugs: none active. Allergies: none known. | Same name and January 1 birth date as the RxCentral profile. January 1 is often given when the true date is not known, so different people share it. Address and phone differ and Camas has no plan number. | Ask the patient for the Medicaid number and a previous address or phone. Same patient only if they match E19146568 (IDMCD 87437881 / person 01). |   |   |
| 40 | C09-00784 | ROGERS, K | 11/13/2011 | C09 Emmett | (208) 555-8409 | none active | none known |   | E11032713  ROGERS, KATE, born 11/13/2011, F. Plan: GEMCAR GCX179144414 / person 03. Drugs: none active. Allergies: none known.<br>E11143369  ROGERS, KARA, born 11/13/2011, F. Plan: GEMCAR GCX179144414 / person 04. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "K". It could be KATE (E11032713, person code 03) or KARA (E11143369, person code 04): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. |   |   |
| 41 | C10-00377 | ERICKSON, B | 06/16/2007 | C10 Payette | (208) 555-3777 | none active | nothing recorded |   | E10930796  ERICKSON, BAILEY, born 06/16/2007, F. Plan: GEMCAR GCX720839321 / person 04. Drugs: none active. Allergies: nothing recorded.<br>E11866709  ERICKSON, BROOKLYN, born 06/16/2007, F. Plan: GEMCAR GCX720839321 / person 03. Drugs: none active. Allergies: nothing recorded. | Camas has only the initial "B". It could be BAILEY (E10930796, person code 04) or BROOKLYN (E11866709, person code 03): same birth date, address and phone, so probably twins. | Ask the parent, patient or prescriber for the first name. |   |   |
| 42 | C10-00542 | PEREZ, HECTOR | 01/13/1986 | C10 Payette | (986) 555-2220 | none active | none known |   | E19660890  PEREZ, HECTOR, born 01/13/1976, M. Plan: GEMCAR GCX502495006 / person 01. Drugs: Insulin glargine, Trazodone, Warfarin sodium. Allergies: none known. | Same name, address and phone, but birth date 01/13/1986 at Camas, 01/13/1976 in RxCentral, and different policy numbers with the same plan. | Ask the patient or the plan which birth date and policy number are right, and whether two people of this name live at the address. |   |   |

**Sheet: RxCentral merges**

| Patients who already had two RxCentral profiles: merge after opening |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Found while matching. The Camas profile was linked to the first profile shown, chosen for its active prescriptions and recorded allergies. Store staff merge the pair after opening: 30 minutes each, 4.5 hours in all. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Camas PAT\_NO | Camas name | Linked to | Name | Birth date | Plan | Active drugs | Allergies | Merge with | Name | Plan | Active drugs | Allergies | Merged by and date |
| C05-00893 | DAVIS, CLINTON | E10060144 | DAVIS, CLINTON | 12/25/1956 | PDPB 8K62KG4AE36 / person 01 | Amlodipine | none known | E11138957 | DAVIS, CLINTON | PDPB 8K62KG4AE36 / person 01 | none active | none known |   |
| C11-00558 | GOMEZ, ISMAEL | E11490736 | GOMEZ, ISMAEL | 05/06/1974 | GEMCAR GCX663521250 / person 02 | Amlodipine, Tamsulosin | nothing recorded | E16114096 | GOMEZ, ISMAEL | GEMCAR GCX663521250 / person 02 | none active | nothing recorded |   |
| C11-00318 | GARCIA, ISMAEL W | E14360235 | GARCIA, ISMAEL W | 08/22/1983 | GEMCAR GCX834186966 / person 01 | Cetirizine, Lamotrigine | nothing recorded | E15210063 | GARCIA, ISMAEL | GEMCAR GCX834186966 / person 01 | none active | nothing recorded |   |
| C01-00962 | CROCKETT, HANNAH | E14642847 | CROCKETT, HANNAH | 06/11/1970 | IDMCD 47381763 / person 01 | none active | nothing recorded | E14474348 | CROCKETT, HANNAH T | IDMCD 47381763 / person 01 | none active | nothing recorded |   |
| C10-00626 | ROBERTS, MATTHEW P | E14919307 | ROBERTS, MATTHEW P | 12/01/2020 | MTNWES MWB461013442 / person 03 | Ferrous sulfate, Nystatin | nothing recorded | E15534729 | ROBERTS, MATTHEW | MTNWES MWB461013442 / person 03 | none active | nothing recorded |   |
| C10-00869 | HARRIS, LYDIA N | E15709324 | HARRIS, LYDIA | 07/17/1967 | none on file | none active | NSAID | E15301101 | HARRIS, LYDIA N | none on file | none active | NSAID |   |
| C09-00476 | DALTON, TREVOR | E16574332 | DALTON, TREVOR | 06/03/1966 | GEMCAR GCX795536327 / person 02 | Lamotrigine, Levetiracetam | none known | E12249494 | DALTON, TREVOR | GEMCAR GCX795536327 / person 02 | none active | none known |   |
| C01-00835 | JOHNSON, LORI | E16953591 | JOHNSON, LORI | 02/06/1982 | none on file | none active | nothing recorded | E10917803 | JOHNSON, LORI M | none on file | none active | nothing recorded |   |
| C04-01316 | TURNER, DAVID | E18397451 | TURNER, DAVID | 09/23/1966 | MTNWES MWB141750620 / person 01 | Atorvastatin | none known | E13754857 | TURNER, DAVID | MTNWES MWB141750620 / person 01 | none active | none known |   |
