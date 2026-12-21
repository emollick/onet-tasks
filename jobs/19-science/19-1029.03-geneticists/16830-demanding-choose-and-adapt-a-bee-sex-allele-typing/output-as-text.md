# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bench\_protocol\_csd\_typing.docx

[Open the file](output/bench_protocol_csd_typing.docx) · Word document, 46 KB

For Robert Nakamura. Big Tujunga Queens, season 2026. Goes with *csd_typing_workbook_2026.xlsx* (dates, sample list, wells, barcodes) and *csd_call.py* (allele calling).

[TABLE]

#### When you do what

| **Days**             | **Work**                                                                                                           | **Steps**         |
|----------------------|--------------------------------------------------------------------------------------------------------------------|-------------------|
| Tue 7/14 to Thu 7/16 | Leg pools and extracts as hives come in. Primers arrive: dissolve, aliquot                                         | 1                 |
| Tue 7/21             | Proof test on the May plate. **Go / stop point**                                                                   | 3                 |
| Wed 7/22, Thu 7/23   | Temperature test. Check new flow cell. Finish extracts, 28S on all 22                                              | 1, 2, 4, 9a       |
| Tue 7/28             | PCR and clean-up for library 1. Leg pools D12, D15                                                                 | 1, 6, 7           |
| Wed 7/29             | Library 1: make, run, wash, store. Worker wing tips into digest overnight                                          | 5, 8, 9           |
| Thu 7/30             | Call library 1. Extract D03, D11, D19. Worker columns. PCR for library 2                                           | 1, 2, 5, 6, 7, 10 |
| Tue 8/4, Wed 8/5     | Library 2 on Tuesday. Calls to Teresa by Wed noon                                                                  | 8, 9, 10          |
| Tue 8/25             | Flow cell check                                                                                                    | 9a                |
| Tue 9/8 to Thu 9/10  | Tubes, labels and reagents ready for the virgins                                                                   | 5a                |
| **Tue 9/15**         | Columns in the morning, PCR by 1 pm, gel, clean-up                                                                 | 5c, 6, 7          |
| **Wed 9/16**         | Libraries 3 and 4 side by side. Aim: 3 loaded by 2 pm, washed and 4 loaded by 5 pm, runs overnight                 | 8, 9              |
| **Thu 9/17**         | Calls first thing. Repeats: PCR by 10 am, library 5 loaded by 5 pm. Fri 9/18: Alexander reads it (to be confirmed) | 6 to 10           |

#### Do not "correct" these back to the papers

The library steps follow Duarte et al. 2023, which used a 1.9 kb product. Ours is about 350 bp, so these numbers differ on purpose:

| **Step**            | **Duarte**                 | **Here**                                                |
|---------------------|----------------------------|---------------------------------------------------------|
| PCR clean-up beads  | 0.6x                       | **1.2x** (0.6x loses our product)                       |
| DNA into end-prep   | 235 ng (200 fmol)          | **43 ng** (the same 200 fmol)                           |
| Beads after pooling | 0.6x                       | **1.0x**                                                |
| Last clean-up       | 0.5x, Long Fragment Buffer | **1.0x, Short Fragment Buffer (SFB)**                   |
| Load on flow cell   | 24 ng (20 fmol)            | **14 ng (about 50 fmol)**                               |
| Read length kept    | 1,700-2,200 bp             | Program keeps inserts of 170-600 bp between the primers |

#### What must be to hand

- **New:** primers BT-csdF, BT-csdR, csd-KF, csd-KR; high-fidelity 2x mix; Native Barcoding Kit 24 V14; enzyme bundle; flow cell FLO-MIN114; wash kit; columns.

- **Shelf:** Taq 2x mix, 28S-F/R, MF1/MR1, resin, proteinase K 20 mg/mL, magnetic beads, dsDNA HS assay, May plate 1 (-20, shelf 2, yellow lid).

- **Do not use:** the two R9.4.1 flow cells, kit LSK109, or the Rapid Barcoding Kit. The first two do not fit V14 chemistry; the rapid kit cuts our short product in pieces.

- Primers: dissolve to 100 µM, then make 10 µM working aliquots of 100 µL. Keep the PCR set-up place and pipettes away from gels and finished PCRs.

#### Step 1. Leg pools from drone pupae

Input: a bag of frozen capped drone comb, one hive per bag. **No adult drones.** They wander between hives.

**1.** Check hive number and date against the sheet *Hives*. Reject D12 and D15 bags dated before 7/28, and any bag from D07.

**2.** Keep the comb on ice. Wipe forceps with ethanol and flame between hives. Uncap cells and lift out **16 pupae**, one per cell. Skip any that are mouldy or collapsed; pick off mites.

**3.** Take **one hind leg from each** into one 1.5 mL tube. Count them out loud: 16. If the legs are not formed yet (D03, D11, D19 may be this young), cut a slice the size of a rice grain from each body instead, all about equal. Unequal pieces hide an allele.

**4.** Put the rest of the comb back at -20, labelled. It is the backup.

**5.** Add 200 µL of 5 % chelating resin (stir while pipetting) and 10 µL proteinase K. Crush with a pestle. Make one blank per batch with no legs.

**6.** 55 °C 1 h, shaking. Vortex. 99 °C 15 min. Spin 3 min at full speed.

**7.** Move 100 µL of clear liquid to a new tube. **No resin beads may come across;** they kill the PCR. Measure 1 µL. Make a 50 µL working dilution at about 10 ng/µL.

**8.** Practice workers, leg: one leg, 100 µL resin, 5 µL proteinase K, same times.

#### Step 2. 28S check (leg extracts only)

20 µL Taq reaction: 10 µL 2x mix, 0.8 µL each of 28S-F and 28S-R (10 µM), 7.4 µL water, 1 µL extract. Program as in May: 94 °C 3 min; 35 x (94 °C 30 s, 54 °C 30 s, 72 °C 45 s); 72 °C 7 min. Run on 1.5 % agarose. No band: spin the extract again, dilute 1:10, retry; then make a new pool from the backup comb. Do not spend virgin extract on 28S.

#### Step 3. Proof test of the new primers (Tue 7/21)

The 20 May samples with good DNA and no csd band are the test. Only the primers change. 20 µL Taq reactions as in step 2, but with **BT-csdF and BT-csdR**, same program, 1 µL extract.

| **May plate 1 wells**   | **What they are**                         | **Expect**     |
|-------------------------|-------------------------------------------|----------------|
| B2 C2 F2 H2             | D02 blanks                                | band           |
| A5 C5 D5 F5 G5          | D09 blanks                                | band           |
| A9 D9 F9                | D17 blanks                                | band           |
| A10 to H10              | D20, all eight                            | band           |
| B3, A4                  | D06-2 (faint in May), D08-1 (fine in May) | two good bands |
| A10 again, with MF1/MR1 | the May primers                           | no band        |
| Water                   |                                           | no band        |

Run on 2 % agarose beside the ladder. Bands lie between 318 and 375 bp.

- **18 to 20 of the 20 show a band: go on.**

- **15 to 17:** repeat the missing ones once, then go on if 18 or more work.

- **Under 15: stop.** Tell Teresa. Make no library. Keep the flow cell sealed.

#### Step 4. Temperature test (Wed 7/22)

Template: May wells A10 (D20-1) and A4 (D08-1), mixed 1:1, 10 ng/µL. Use the pool recipe in step 6, 28 cycles, eight wells across 54 to 64 °C on the gradient block, plus one water. Use the **highest temperature that still gives a full-strength single band**. Write it here: ............ °C. If in doubt, use **58 °C**. All later PCRs use this one temperature.

#### Step 5. Wing tips

**Practise first** on three workers from QM1 (7/29 to 7/30): cut the outer third of both forewings of one worker into one tube, and a leg into another. Digest, column and PCR exactly as below. Wing and leg of the same worker must give the same two alleles.

##### 5a. Before the day (by Thu 9/10)

Label 42 tubes V01 to V40, Blank A, Blank B. Put in 180 µL of the column kit's tissue digest buffer. Set the rack by the incubator with iris scissors, flame, ethanol, number discs and glue. If the column kit leaflet gives other volumes, follow the leaflet.

##### 5b. Clip (Mon 9/14, 3 to 6 pm, Hannah) and digest (Alexander, to be confirmed)

**1.** One queen at a time. Read the cage card aloud and match the tube.

**2.** Brief CO2. Cut the **outer third of the right forewing**, about 3 mm². Nothing else of her is touched.

**3.** Drop the tip into **her** tube and see it in the liquid. Glue on her disc. Write the disc number on the sheet *Virgins*. Back in her own cage.

**4.** Flame the scissors. Next queen. She is not handled again before insemination.

**5.** Spin the tubes briefly. Add 20 µL proteinase K to all 42. 56 °C, shaking, overnight.

##### 5c. Columns (Tue 9/15, first thing)

Use the micro-elution kit as its leaflet says, with these points: spin the tube before opening; warm the elution buffer to 56 °C; put **20 µL** on the middle of the membrane, wait 2 min, spin. Expect about 9 ng in all, often too little to measure well. Do not measure it and do not concentrate it. Keep on ice, then at -20.

#### Step 6. csd PCR

High-fidelity 2x mix, **12.5 µL** reactions, primers BT-csdF and BT-csdR at 10 µM. Set up on ice.

|                           | **Hive pools and worker legs**                                                 | **Wing tips**                                                           |
|---------------------------|--------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| 2x mix                    | 6.25 µL                                                                        | 6.25 µL                                                                 |
| Each primer               | 0.5 µL + 0.5 µL                                                                | 0.5 µL + 0.5 µL                                                         |
| Water                     | 4.25 µL                                                                        | 1.25 µL                                                                 |
| Extract                   | **1 µL** at 10 ng/µL                                                           | **4 µL**, undiluted                                                     |
| Reactions per sample      | 1                                                                              | **2, in separate wells**                                                |
| Cycles                    | **28**                                                                         | **30. Never more**                                                      |
| Master mix for a full set | Library 1 (x 27): 168.8 mix, 13.5 + 13.5 primer, 114.8 water; 11.5 µL per well | Virgins (x 98): 612.5 mix, 49 + 49 primer, 122.5 water; 8.5 µL per well |

**Program:** 98 °C 30 s; cycles of (98 °C 10 s, 58 °C or your step 4 value 20 s, **65 °C 60 s**); 65 °C 2 min; hold 10 °C. The 65 °C and the long 60 s are deliberate: this DNA is rich in A and T, and short extension makes mixed-up hybrid copies.

Include the library's blank, its known pair (May wells B3 and B4 mixed 1:1 at 10 ng/µL; 1 µL) and one water. For the known pair in the virgin plate, use 1 µL plus 3 µL water. Virgin wells are on the sheet *Virgins*: first PCR in columns 1 to 6, second in 7 to 12.

**Gel:** 2 µL of each on 2 % agarose. One band or two close ones at 318-375 bp is right. A smear under 80 bp is primer and goes in the clean-up. **A virgin with no band in both wells:** one more 12.5 µL PCR the same afternoon with 4 µL extract. **A band in water or blank:** stop, new aliquots, repeat the set.

#### Step 7. Clean up and measure

**1.** Virgins: pool the two PCRs of the same queen (about 21 µL). Others: bring to 21 µL with water.

**2.** Beads at room temperature, well mixed. Add **25 µL (1.2x)**. Mix, 5 min. Magnet until clear, discard liquid.

**3.** Two washes with 150 µL fresh 80 % ethanol on the magnet. Dry 1 min, no longer.

**4.** Elute in 15 µL water, 3 min, magnet, keep the liquid. Measure 1 µL.

**5.** Take **43 ng (200 fmol)** to the next step in 12.5 µL. Volume = 43 / (ng per µL); fill up with water. At 350 bp, 1 ng is 4.6 fmol. From 22 to 43 ng, use all of it. Under 22 ng, repeat the PCR. Blanks: take 12.5 µL whatever they measure.

#### Step 8. Library

Barcodes are fixed on the sheet *Libraries*. Read sample and barcode aloud for each well. Libraries 3 and 4 are made at the same time and use the same barcodes, so **keep them in two racks and never pool them together**.

|     | **What**              | **Amounts and conditions**                                                                                                                                                                            |
|-----|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| a   | End-prep, each sample | 12.5 µL DNA + 1.75 µL end-prep buffer + 0.75 µL enzyme mix = 15 µL. 20 °C 5 min, 65 °C 5 min. Ice                                                                                                     |
| b   | Barcode, each sample  | New plate: 0.75 µL end-prepped DNA + 1.25 µL its barcode + 3 µL water + 5 µL blunt/TA ligase mix = 10 µL. 20 °C 20 min. Then **1 µL EDTA in every well**, mix                                         |
| c   | Pool                  | All 11 µL of every well of **one** library into one tube (24 wells: 264 µL)                                                                                                                           |
| d   | Clean the pool        | Same volume of beads (**1.0x**), 10 min, mixing. Two washes 700 µL 80 % ethanol. Elute 32 µL water                                                                                                    |
| e   | Adapter               | 30 µL pool + 5 µL native adapter + 10 µL 5x ligase buffer + 5 µL quick T4 ligase = 50 µL. 20 °C 20 min                                                                                                |
| f   | Last clean-up         | 50 µL beads (**1.0x**), 10 min. Two washes 125 µL **Short Fragment Buffer**: flick the beads loose each time. **No ethanol here**, it destroys the adapter. Elute 15 µL elution buffer, 37 °C, 10 min |
| g   | Measure               | 1 µL. Make 12 µL holding **14 ng**. Down to 6 ng is usable. Ice; load the same day                                                                                                                    |

#### Step 9. Flow cell

Follow the kit card if it differs from the volumes here.

**9a. Check.** MinKNOW, Flow cell check. On arrival (by 7/23): 800 pores or more, otherwise claim on the warranty that day. On 8/25: **50 or more** is enough, as we need only some 50,000 reads a library. Under 50: tell Teresa the same day.

**9b. Prime and load.** Mix 1,170 µL flush buffer and 30 µL flush tether. Open the priming port and draw back a few µL until you see yellow. **No air bubble may go in.** Load 800 µL, wait 5 min. Meanwhile mix 37.5 µL sequencing buffer, 25.5 µL library beads (shake first) and 12 µL library. Open the SpotON cover, load 200 µL more prime by the priming port, then the 75 µL library drop by drop on SpotON. Close. Light shield on.

**9c. Run settings.** Kit SQK-NBD114-24. Basecalling **super accuracy (SUP)**. Barcoding on, **barcodes required at both ends**. Minimum Q-score **12**. Minimum read length 200 bp. FASTQ output on. Time limit 4 h. Name the run L1, L2 and so on.

**9d. Stop** when every sample barcode has **2,000 reads** (usually well under 4 h). One weak barcode is no reason to wait; blanks should stay near zero.

**9e. Wash at once** (library 4 ends at night: wash it first thing Thursday). Mix 2 µL wash mix and 398 µL wash diluent. Take the waste out of the waste port, load 400 µL by the priming port, wait 60 min. Then either prime and load the next library (3 to 4), or fill with 500 µL storage buffer and put the cell in the fridge. Write date, pores and number of washes on the bag.

#### Step 10. From reads to an allele

**Set up once.** On the desktop make a folder csd with csd_call.py and Folake's LAbasin_csd_fem_panel_v3.fasta. The program needs Python 3.8 or newer and nothing else.

**1.** From the sheet *Libraries* copy the rows of this library into L1_samples.csv with the headings barcode, sample, type. Delete barcodes you did not use.

**2.** Open a terminal in the folder and type on one line (use your run's folder; on Windows py may replace python):

python csd_call.py --reads \<run folder\>/fastq_pass --samples L1_samples.csv --panel LAbasin_csd_fem_panel_v3.fasta --out L1

For later libraries add the new-allele files so far, for example --new L1_new.fasta L2_new.fasta.

**3.** Open L1_calls.csv (the program takes some minutes). **Look at the controls first.** The known pair must read LAcsd16 and LAcsd01, CALLED. The blank must say BLANK OK. If either fails, call nothing: make the library again.

**What counts as a call** (the program applies this; check it by eye):

- At least 200 csd reads in the sample and at least 50 for each allele. Reads nearer to fem are already out.

- **Virgin or worker:** exactly two alleles, each with 20 % or more of the csd reads.

- **Hive pool:** exactly two alleles, each with 10 % or more. Anything extra from 3 to 10 % is flagged.

- The variable region must be in frame with no stop. The two alleles must fall in different groups.

- **Virgin:** one of her two alleles must be her mother's. The workbook checks that.

| **Result**              | **Means**                                          | **Do**                                                                                                                                                                                                    |
|-------------------------|----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CALLED                  | Two good alleles                                   | Type both names in the sheet *Calls*                                                                                                                                                                      |
| CALLED, with NEWnn      | An allele not in Folake's file                     | Add name and group to the sheet *Alleles*. Send the sequence to Folake. Hive: confirm in a new PCR in the next library. Virgin: usable as it stands (it came from two PCRs); repeat if library 5 has room |
| REPEAT, one allele only | The second was missed. **Not homozygous**          | Hive: new PCR with BT primers, and one with the rescue pair (below). Virgin: repeat PCR, both primer pairs if extract allows                                                                              |
| REPEAT, too few reads   | Weak sample                                        | New PCR from the same extract                                                                                                                                                                             |
| REPEAT, same group      | Not expected in a queen                            | Check for a mix-up, repeat                                                                                                                                                                                |
| CHECK, more than two    | Hive: brood from another queen. Virgin: mixed tube | Hive: type 8 single pupae from the backup comb, one leg each. Virgin: repeat from the extract; if it stays, drop her                                                                                      |
| Hive, extra at 3-10 %   | One stray pupa, or a rare second allele            | 8 single pupae as above                                                                                                                                                                                   |

Single pupae can go to the Core by Sanger: BT primers, Taq, 8 reads at \$7. Read from BT-csdR. Drop box Mon to Thu before 2 pm, 5-7 business days, so **only for hives, never for virgins**.

**Rescue pair csd-KF / csd-KR.** Same recipe, same program, product 526-583 bp, so take 70 ng to end-prep in place of 43. About half the reads will be fem; that is normal. Give these samples their own barcodes and their own samples file, and add --primers K (leave out --new).

**After one repeat, a virgin without two clear alleles is not used.** Do not guess from her sisters.

#### If something goes wrong

| **You see**                                  | **Likely cause**                                  | **Do**                                                            |
|----------------------------------------------|---------------------------------------------------|-------------------------------------------------------------------|
| Pool fails, 28S fine                         | Resin carried over                                | Spin again, dilute extract 1:5, repeat                            |
| Yield under 22 ng from a wing tip            | Little DNA                                        | Third PCR and pool it in. **Not** more cycles                     |
| Library under 6 ng                           | Beads over-dried, or ethanol in the last clean-up | Go back to the end-prepped plate (keeps at -20) and barcode again |
| Many reads, few with both barcodes           | Weak barcode ligation                             | Fresh ligase mix, repeat from step 8b                             |
| Pores die quickly                            | Air bubble, or ethanol in the library             | Stop, wash, reload                                                |
| Same new allele in many samples at low share | Carry-over or contamination                       | Look at the blank; new aliquots                                   |

**Call Teresa, and go no further, if:** the proof test gives under 15 of 20; a control fails twice; the flow cell is under 50 pores; or a bag and its hive do not match.

## csd\_call.py

[Open the file](output/csd_call.py) · Python code, 13 KB

```
#!/usr/bin/env python3
"""
csd_call.py - turn one nanopore library into csd allele calls.  Needs Python 3.8+ only.

  python csd_call.py --reads  <run folder>/fastq_pass
                     --samples L1_samples.csv
                     --panel  LAbasin_csd_fem_panel_v3.fasta
                     --out    L1

--reads    folder holding barcode01, barcode02 ... (FASTQ or FASTQ.GZ inside)
--samples  csv with the header  barcode,sample,type   type = pool | single | blank
             pool   = many drones of one hive in one tube
             single = one virgin or one worker
             blank  = any control that should be empty
--new      optional: the new-allele file(s) this program wrote for earlier libraries
             (L1_new.fasta L2_new.fasta ...); those alleles are then known by name

Writes <out>_calls.csv and <out>_new.fasta.

What it does to each barcode
  1 keeps reads that start and end with the csd primers, turns them the same way
    round and cuts the primers off
  2 throws away reads nearer to fem than to csd
  3 sorts the rest into groups of like reads and builds a consensus for each
  4 applies the share rule: single >= 20 % of csd reads; pool >= 10 % is called,
    3-10 % is flagged
  5 translates the hypervariable region (HVR) and gives the specificity group:
    same protein, or same length with 4 or fewer changes = same group
"""
import argparse, csv, gzip, glob, os, random, re, sys
from collections import Counter, defaultdict

PRIMERS = {"BT": ("AAAMGCRTTAGAATCCATTGATTC", "TGGTGGACCAATATATCTAAATCTT"),
           "K":  ("GCAAACTTGATGCATCGTAATGTC", "GGTCTGAATCGATAAGCATTAGGTG")}
MAXREADS, MINREADS, MINALLELE = 500, 200, 50
SINGLE_MIN, POOL_CALL, POOL_FLAG = 0.20, 0.10, 0.03
BLANK_MAX = 0.02          # a blank may hold up to 2 % of the median sample's reads
CLOSE = 4                 # this many HVR changes or fewer, same length = same group

IUPAC = {'A':'A','C':'C','G':'G','T':'T','R':'AG','Y':'CT','M':'AC','K':'GT','S':'CG','W':'AT'}
COMP = str.maketrans('ACGTRYMKSWN', 'TGCAYRKMSWN')
def rc(s): return s.translate(COMP)[::-1]
_b = 'TCAG'; _a = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
CODON = {x+y+z: _a[16*i+4*j+k] for i,x in enumerate(_b) for j,y in enumerate(_b) for k,z in enumerate(_b)}
def translate(s): return ''.join(CODON.get(s[i:i+3], 'X') for i in range(0, len(s)-2, 3))

def peq(p):
    d = {'A':0,'C':0,'G':0,'T':0,'N':0}
    for i, c in enumerate(p):
        for b in IUPAC.get(c, ''): d[b] |= 1 << i
    return d
def myers(eq, m, text, semi):
    """edit distance; semi=True finds the pattern anywhere -> (distance, end position)"""
    mask = (1 << m) - 1; top = 1 << (m-1)
    pv, mv, sc = mask, 0, m; best, end = m, 0
    for j, c in enumerate(text):
        e = eq.get(c, 0); xv = e | mv
        xh = ((((e & pv) + pv) ^ pv) | e) & mask
        ph = mv | (~(xh | pv) & mask); mh = pv & xh
        if ph & top: sc += 1
        elif mh & top: sc -= 1
        ph = (ph << 1) & mask; mh = (mh << 1) & mask
        if not semi: ph |= 1
        pv = mh | (~(xv | ph) & mask); mv = ph & xv
        if semi and sc < best: best, end = sc, j + 1
    return (best, end) if semi else sc
class Pat:
    def __init__(s, p): s.p, s.m, s.eq = p, len(p), peq(p)
    def find(s, t): return myers(s.eq, s.m, t, True)
    def dist(s, t): return myers(s.eq, s.m, t, False)

def align(ref, q, band=45):
    """global banded alignment; returns query bases placed on each ref base and insertions after it"""
    n, m = len(ref), len(q); band = max(band, abs(n-m)+25); INF = 10**9
    back, prev = [], None
    for i in range(n+1):
        lo, hi = max(0, i-band), min(m, i+band); cur = {}; bk = {}
        for j in range(lo, hi+1):
            if i == 0: cur[j] = j; bk[j] = 2; continue
            b, w = INF, 0
            if j and j-1 in prev:
                b = prev[j-1] + (ref[i-1] != q[j-1])
            if j in prev and prev[j]+1 < b: b, w = prev[j]+1, 1
            if j and j-1 in cur and cur[j-1]+1 < b: b, w = cur[j-1]+1, 2
            cur[j] = b; bk[j] = w
        back.append(bk); prev = cur
    col, ins = ['-']*n, ['']*(n+1); i, j = n, m
    while i or j:
        w = back[i][j] if i else 2
        if w == 0: i -= 1; j -= 1; col[i] = q[j]
        elif w == 1: i -= 1
        else: j -= 1; ins[i] = q[j] + ins[i]
    return col, ins

def consensus(seed, reads):
    for _ in range(2):
        cols, inss = [Counter() for _ in seed], [Counter() for _ in range(len(seed)+1)]
        for r in reads[:120]:
            c, ins = align(seed, r)
            for k, b in enumerate(c): cols[k][b] += 1
            for k, b in enumerate(ins): inss[k][b] += 1
        out = [inss[0].most_common(1)[0][0]]; split = 0; n = len(reads[:120])
        for k, c in enumerate(cols):
            out.append(c.most_common(1)[0][0].replace('-', '')); out.append(inss[k+1].most_common(1)[0][0])
            subs = [v for b, v in c.most_common() if b != '-']
            if len(subs) > 1 and subs[1] > 0.25*n: split += 1
        new = ''.join(out)
        if new == seed: break
        seed = new
    return seed, split

def load_panel(path):
    P, name = {}, None
    for l in open(path):
        l = l.strip()
        if l.startswith('>'):
            name = l[1:].split()[0]; h = re.search(r'HVR(?:-like)?=(\d+)-(\d+)', l)
            P[name] = [int(h.group(1)), int(h.group(2)), '']
        elif name: P[name][2] += l.upper()
    return P
def insert_of(full, F, R):
    d1, e = F.find(full); d2, e2 = Pat(rc(R.p)).find(full)
    return e, e2 - R.m
def close_prot(a, b):
    return a == b or (len(a) == len(b) and sum(x != y for x, y in zip(a, b)) <= CLOSE)

def reads_in(folder):
    for f in sorted(glob.glob(os.path.join(folder, '*.fastq*')) + glob.glob(os.path.join(folder, '*.fq*'))):
        with (gzip.open(f, 'rt') if f.endswith('.gz') else open(f)) as h:
            for k, l in enumerate(h):
                if k % 4 == 1: yield l.strip().upper()

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for a in ('reads', 'samples', 'panel', 'out'): ap.add_argument('--'+a, required=True)
    ap.add_argument('--new', nargs='*', default=[]); ap.add_argument('--primers', choices=PRIMERS, default='BT',
        help='BT = normal pair, K = rescue pair KF/KR')
    o = ap.parse_args(); random.seed(1)
    F, R = (Pat(p) for p in PRIMERS[o.primers]); Frc, Rrc = Pat(rc(F.p)), Pat(rc(R.p))
    refs = {}                                   # name -> (insert, hvr start, hvr end)
    for n, (a, b, s) in load_panel(o.panel).items():
        i, j = insert_of(s, F, R); refs[n] = (s[i:j], a-1-i, b-i)
    for path in o.new:
        for n, (a, b, s) in load_panel(path).items(): refs[n] = (s, a-1, b)
    group, prot = {}, {}
    def add_group(n):
        s, a, b = refs[n]; prot[n] = translate(s[a:b])
        for k in group:
            if close_prot(prot[k], prot[n]): group[n] = group[k]; return
        group[n] = ('S' + n[5:]) if n.startswith('LAcsd') else ('S-' + n)
    for n in sorted(refs):
        if 'fem' not in n.lower(): add_group(n)
    pats = {n: Pat(r[0]) for n, r in refs.items()}
    newfa, newnum = [], sum(n.startswith('NEW') for n in refs)
    rows, csdcount = [], {}
    samples = [r for r in csv.DictReader(open(o.samples, encoding='utf-8-sig')) if (r.get('barcode') or '').strip()]
    for rec in samples:
        bc = rec['barcode'].strip().lower(); typ = rec['type'].strip().lower(); name = rec['sample'].strip()
        bc = 'barcode%02d' % int(re.sub(r'\D', '', bc))
        if typ not in ('pool', 'single', 'blank'): sys.exit('type must be pool, single or blank: ' + name)
        total, ins = 0, []
        for s in reads_in(os.path.join(o.reads, bc)):
            total += 1
            for q, fw, rv in ((s, F, Rrc), (rc(s), F, Rrc)):
                d, e = fw.find(q[:160]); tail = q[-160:]; d2, e2 = rv.find(tail)
                if d <= 5 and d2 <= 5:
                    a, b = e, len(q) - len(tail) + e2 - R.m
                    if 170 < b-a < 600: ins.append(q[a:b])
                    break
        kept = len(ins); random.shuffle(ins); ins = ins[:MAXREADS]
        known, loose, fem = defaultdict(list), [], 0
        for s in ins:
            d, n = min((p.dist(s), n) for n, p in pats.items())
            if 'fem' in n.lower(): fem += 1
            elif d <= 0.03*len(s): known[n].append(s)
            else: loose.append((n, s))
        clusters = [(refs[n][0], v) for n, v in known.items() if len(v) >= 3]
        loose += [(n, s) for n, v in known.items() if len(v) < 3 for s in v]
        left = [s for _, s in loose]
        while len(left) >= 6:                   # groups that match nothing in the panel
            probe = left[:40]; best, mem = None, []
            for c in probe[:20]:
                p = Pat(c); g = [s for s in left if p.dist(s) <= 0.06*len(c)]
                if len(g) > len(mem): best, mem = c, g
            if len(mem) < max(6, 0.02*len(ins)): break
            clusters.append((best, mem)); ms = set(map(id, mem)); left = [s for s in left if id(s) not in ms]
        ncsd = len(ins) - fem
        est = round(kept * ncsd / len(ins)) if ins else 0
        csdcount[name] = est
        merged = {}
        for seed, v in clusters:
            c, split = consensus(seed, v)
            hit = None
            for k in merged:
                if Pat(k).dist(c) <= 2: hit = k; break
            if hit: merged[hit][0].extend(v); merged[hit][1] = max(split, merged[hit][1])
            else: merged[c] = [list(v), split]
        # stray reads beyond the 3 % door go to the nearest consensus
        for s in left:
            if merged:
                d, k = min((Pat(k).dist(s), k) for k in merged)
                if d <= 0.08*len(s): merged[k][0].append(s)
        found, notes = [], []
        for c, (v, split) in sorted(merged.items(), key=lambda x: -len(x[1][0])):
            share = len(v)/ncsd if ncsd else 0
            if share < (POOL_FLAG if typ == 'pool' else 0.05): continue
            d, n = min((p.dist(c), n) for n, p in pats.items() if 'fem' not in n.lower())
            ref, a, b = refs[n]; col, insr = align(ref, c)
            hv = ''.join((insr[k] if k > a else '') + (col[k] if col[k] != '-' else '') for k in range(a, b))
            p = translate(hv); bad = len(hv) % 3 or '*' in p
            if d == 0: lab, grp = n, group[n]
            else:
                ok = share >= (POOL_CALL if typ == 'pool' else SINGLE_MIN)
                lab = 'new?'; grp = next((group[k] for k in sorted(group) if close_prot(prot[k], p)), '?')
                if ok and not bad and len(v) >= MINALLELE and typ != 'blank':
                    newnum += 1; lab = 'NEW%02d' % newnum
                    start = len(''.join(insr[k] + (col[k] if col[k] != '-' else '') for k in range(a))) + 1 + len(insr[a])
                    if c[start-1:start-1+len(hv)] != hv: start = c.find(hv) + 1
                    refs[lab] = (c, start-1, start-1+len(hv)); pats[lab] = Pat(c); add_group(lab); grp = group[lab]
                    newfa.append('>%s found_in=%s|HVR=%d-%d|nearest=%s,%d changes|group=%s\n%s\n' %
                                 (lab, name, start, start+len(hv)-1, n, d, grp, c))
                    notes.append('%s is new: confirm it in a second PCR' % lab)
            if bad: notes.append('%s HVR not in frame: repeat' % lab)
            if split >= 2: notes.append('%s may be two close alleles' % lab)
            found.append([lab, share, grp, p, len(v)])
        line = [bc, name, typ, total, est, '%.1f' % (100*fem/len(ins)) if ins else '']
        rows.append([line, found, notes, ncsd])
    med = sorted(csdcount[r['sample'].strip()] for r in samples if r['type'].strip().lower() != 'blank') or [0]
    med = med[len(med)//2]
    out = csv.writer(open(o.out + '_calls.csv', 'w', newline=''))
    out.writerow(['barcode','sample','type','reads','csd_reads','fem_%','RESULT','allele_1','share_1_%','group_1',
                  'allele_2','share_2_%','group_2','other_alleles','notes','HVR_protein_1','HVR_protein_2'])
    for line, found, notes, ncsd in rows:
        typ = line[2]; cut = POOL_CALL if typ == 'pool' else SINGLE_MIN
        hit = [f for f in found if f[1] >= cut]; rest = [f for f in found if f[1] < cut]
        if typ == 'blank':
            res = 'BLANK OK' if line[4] <= max(20, BLANK_MAX*med) else 'BLANK DIRTY'
        elif ncsd < MINREADS: res = 'REPEAT'; notes.append('too few csd reads')
        elif len(hit) == 2:
            low = min(f[4] for f in hit) < MINALLELE or any('repeat' in n for n in notes)
            res = 'REPEAT' if low else 'CALLED'
            if hit[0][2] == hit[1][2]: res = 'REPEAT'; notes.append('both alleles fall in one specificity group: not expected in a queen')
            if any('two close' in n for n in notes): res = 'CHECK'
        elif len(hit) == 1: res = 'REPEAT'; notes.append('one allele only: the second was missed, NOT homozygous')
        elif len(hit) > 2: res = 'CHECK'; notes.append('more than two alleles: foreign brood or a mixed tube')
        else: res = 'REPEAT'
        if typ == 'pool' and rest:
            if res == 'CALLED': res = 'CHECK'
            notes.append('extra sequence at 3-10 %: type 8 single drones')
        pad = lambda k: ([hit[k][0], '%.0f' % (100*hit[k][1]), hit[k][2]] if len(hit) > k else ['', '', ''])
        oth = '; '.join('%s %.0f%%' % (f[0], 100*f[1]) for f in hit[2:] + rest)
        out.writerow(line + [res] + pad(0) + pad(1) + [oth, '; '.join(notes)] + [hit[k][3] if len(hit) > k else '' for k in (0, 1)])
        print('%-10s %-14s %-12s %s' % (line[0], line[1], res, ' / '.join('%s %.0f%%' % (f[0], 100*f[1]) for f in hit)))
    open(o.out + '_new.fasta', 'w').write(''.join(newfa))

if __name__ == '__main__': main()
```

## csd\_typing\_workbook\_2026.xlsx

[Open the file](output/csd_typing_workbook_2026.xlsx) · Excel workbook, 68 KB

**Sheet: Hannah**

| Hannah: which hives, which day |   |   |   |   |
|---|---|---|---|---|
| July and early August first, then comb, then the virgins. Any Tuesday or Thursday you can make; nothing is planned for 7/22 to 7/26. |   |   |   |   |
| EVERY time the lid is off: look for the queen's mark. If you see an unmarked queen, no queen, or several eggs per cell, take no sample and write it on the bag tag instead. |   |   |   |   |
| Date | Job | Hives | What to do | If it does not work out |
| 2026-07-14 | Samples<br>(11 hives) | D01  D02  D04  D05  D06  D08<br>D09  D10  D13  D14  D16 | Cut one piece of CAPPED DRONE comb about 2 x 2 in (25 cells or more) from each hive. One bag per hive, hive number and date on the bag, into the -20 chest within the hour. No adult drones. | Too little drone brood: do it Thu 7/16 or Tue 7/21. |
| 2026-07-14 | Drone frames in<br>(3 hives) | D03  D11  D19 | One drone frame into each, next to open brood, and feed. Write the hive number on the frame. | No eggs in the frame by Tue 7/21: tell Teresa. The hive then drops out as a drone hive this year. |
| 2026-07-16 | Samples<br>(11 hives) | D17  D18  D20  D21  D22  D23  D24<br>QM1  QM2  QM3  QM4 | Cut one piece of CAPPED DRONE comb about 2 x 2 in (25 cells or more) from each hive. One bag per hive, hive number and date on the bag, into the -20 chest within the hour. No adult drones. | Tue 7/21. |
| 2026-07-21 | Catch-up | Any hive missed above; check the frames in D03, D11, D19 for eggs | As above. | Last catch-up day for library 1. |
| 2026-07-28 | Samples<br>(2 hives)<br>+ workers | D12  D15<br>and 3 workers from QM1 | Same capped drone patch. NOT before today: D12 was given two frames of D09's brood on 7/1, and D15 changed queens in June. By 7/28 all the old drone brood has hatched out. Mark D15's new queen while you are in there. Workers: 3 young ones off the brood comb, alive in a cage, for Robert to practise … | Thu 7/30. |
| 2026-07-30 | Samples<br>(3 hives) | D03  D11  D19 | Take the whole drone frame out, cut the patch, and put the rest of the frame in the freezer for 48 h. You need these frames back empty: 12 frames, ten hives. | Not capped yet: the hive drops out this year. It cannot be typed in time. |
| 2026-08-06 | DRONE COMB IN<br>(the ten) | Teresa gives you the ten by the end of Wed 8/5 | First find the marked queen in each of the ten; no mark, no comb, call Teresa for the next hive on the list. Then one drone frame each, and feed. | Tue 8/11 is the LAST day that still gives drones two weeks old on 9/21. |
| 2026-08-27 | Hold the drones | The ten | Before the first drones hatch (from about 8/30): keep each drone frame behind excluder or in a cage, and paint the new drones with a colour for their hive. Only painted drones go to Sharon. The hives are 3 ft apart and drones drift; May most likely caught one. | If you cannot cage them, mark as many as you can on the comb as they hatch. |
| 2026-09-01 | Graft | QM1  QM2  QM3  QM4 | Ten good cells each. Look for each queen's mark again. | A later graft does not leave time to type them. |
| 2026-09-11 | Cage the cells | 40 cells | Single cages, incubator. Cage card V01-V40: QM1 = V01-10, QM2 = V11-20, QM3 = V21-30, QM4 = V31-40. No workers in the cages. |   |
| 2026-09-14 | CLIP<br>(the one handling) | All 40 virgins, 3 to 6 pm | One go per queen: brief CO2, cut the outer third of the RIGHT FOREWING (about 3 mm2), drop it in the tube with her number, glue on the number disc, back in her own cage. Flame the scissors between queens. Leave the left wing, legs and antennae alone. | Wings still soft: do her last. Anything wrong with a tip: write it on the tube, do not handle her again. |
| 2026-09-18 | Pairing list |   | You get the list: each virgin by number, and the drone hives allowed for her. A virgin without a full result is not used. |   |
| 2026-09-21 | Insemination | Mon 9/21 to Wed 9/23 | Before semen: read her disc, check the hive against the list, use painted drones of that hive only. | No partner on the day: take another "ok" hive from the same list. |
| Leave alone: D07. |   |   |   |   |
| Several eggs per cell, eggs on the cell walls, bullet cappings on worker comb and no queen seen since 6/9 means laying workers. Its drones are workers' sons, not blue 07's, so there is no drone mother to type. |   |   |   |   |

**Sheet: Calendar**

| Calendar, July 10 to September 23, 2026 |   |   |   |
|---|---|---|---|
| Robert works Tue to Thu. Yellow rows are dates with no give. Lead times are the supplier's, counted in business days from Mon 7/13. |   |   |   |
| Date | Who | What | Why then / if it slips |
| 2026-07-10 | Teresa, Alexander | Read the memo and say yes or no. Give Hannah her page. Alexander: run the two BT primers through Primer-BLAST against the honey bee genome (15 minutes, free online). | The primers were checked against our 30 sequences, not the whole genome. An unintended product under about 1 kb means hold the primers and ask. |
| 2026-07-13 | Gloria | Place the whole order as ONE order (sheet Order). | Barcoding kit takes 10 business days and is needed 7/28. Quote runs out 7/31. |
| 2026-07-14 | Hannah | Samples: D01 D02 D04 D05 D06 D08 D09 D10 D13 D14 D16. Drone frames into D03 D11 D19. |   |
| 2026-07-14 | Robert | Bags to -20. Start the leg pools from frozen comb (protocol step 1). |   |
| 2026-07-16 | Hannah | Samples: D17 D18 D20 D21 D22 D23 D24, QM1-QM4. | Catch-up Tue 7/21. |
| 2026-07-16 | Robert | Primers due (3 business days). Dissolve, aliquot. Carry on with leg pools and extracts. |   |
| 2026-07-21 | Robert | PROOF TEST: new primers on the 20 blank wells from May (protocol step 3). | Pass = 18 of 20 or more show a band. Below 15, stop and tell Teresa before any library is made. |
| 2026-07-22 | Robert | Temperature test with the high-fidelity mix (step 4). Flow cell due (7 business days). | Hannah away 7/22-7/26; no one opens the breeder rows. |
| 2026-07-23 | Robert | Flow cell check on arrival. 28S check on the 22 hive extracts. | Under 800 pores on arrival: warranty claim the same day. |
| 2026-07-27 | Gloria | Barcoding kit due. Chase the supplier on Thu 7/23. | If late: libraries 1 and 2 are both made 8/4-8/5. Beyond that the 8/6 comb date moves to 8/11. |
| 2026-07-28 | Hannah | Samples: D12, D15. Three workers from QM1. | Old brood from before the frame swap and the queen change has hatched by now. |
| 2026-07-28 | Robert | csd PCR on 22 hive pools, gel, clean-up. Pools of D12 and D15. |   |
| 2026-07-29 | Robert | LIBRARY 1: make, run, wash, store the flow cell. Worker wing tips and legs into digest overnight. |   |
| 2026-07-30 | Hannah | Samples: D03, D11, D19. Those frames to the freezer for 48 h. |   |
| 2026-07-30 | Robert | Call library 1. Extract D03, D11, D19 and the worker tips. PCR for library 2, with any library 1 repeats. |   |
| 2026-08-04 | Robert | LIBRARY 2: make, run, wash, store. | A hive with no result after this is out for this year. |
| 2026-08-05 | Robert, Teresa | Call library 2. Fill in sheet Calls. Teresa picks the ten and two reserves, and tells Hannah the same day. |   |
| 2026-08-06 | Hannah | Drone comb into the ten, marked queen seen in each. | Eggs by 8/9, drones out by 9/2, 19 days old or more on 9/21. Last safe day is Tue 8/11. |
| 2026-08-25 | Robert | Flow cell check. 50 live pores are enough for what is left. | Under 50: tell Teresa that day. A new cell (\$1,045.75 with tax and cold shipping) must be ordered by Tue 9/1 to be here by 9/11. It would break the \$3,200. |
| 2026-08-27 | Hannah | Drone frames behind excluder or caged; paint drones as they hatch. | First drones from about 8/30. |
| 2026-09-01 | Hannah | Graft, ten cells each from QM1-QM4. |   |
| 2026-09-08 | Robert | To Thu 9/10: label 42 tubes (V01-V40, two blanks), put digest buffer in, lay out scissors and discs, check every reagent volume against sheet Order. Mon 9/7 is Labor Day. |   |
| 2026-09-11 | Hannah | Cells into single cages in the incubator. |   |
| 2026-09-13 |   | All virgins out by the end of the day. |   |
| 2026-09-14 | Hannah | 3 to 6 pm: clip and number all 40, wing tips into the tubes. | The only handling before insemination. |
| 2026-09-14 | Alexander\* | Evening: proteinase K into the 42 tubes, 56 C shaker overnight (10 minutes). | \*My assumption. Robert is not in on Mondays; somebody has to do this. |
| 2026-09-15 | Robert | Columns, two PCRs per virgin, gel. | A virgin with no band gets a third PCR the same afternoon. |
| 2026-09-16 | Robert | LIBRARY 3 (V01-V20) and LIBRARY 4 (V21-V40), side by side. Run 3, wash, run 4 overnight. |   |
| 2026-09-17 | Robert | Call both. Repeat what needs it: PCR in the morning, LIBRARY 5 loaded by late afternoon. |   |
| 2026-09-18 | Alexander\*, Teresa | Read library 5. Pairing list final and printed, to Hannah and Sharon Meyer. | Sat and Sun are the only slack left. |
| 2026-09-21 | Sharon, Hannah | Inseminations, Mon 9/21 to Wed 9/23. Virgins are 8 to 11 days old. |   |

**Sheet: Hives**

| Sampling plan, hive by hive |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Drone mothers: 16 capped drone pupae per hive, one hind leg each, pooled in one tube. With 16 sons the chance of never sampling one of the queen's two alleles is 2 x (1/2)^16 = 0.003 % per hive (8 sons: 0.8 %). |   |   |   |   |   |   |   |
| The four queen mothers are added to the list. It costs no extra money, lets you pick the ten drone hives before the virgins exist, and gives a check on every virgin: one of her alleles must be her mother's. |   |   |   |   |   |   |   |
| Hive | Stand | Queen | Stock | Sample on | Plan | What May said, and what I make of it | Library / barcode |
| D01 | A1 | blue 01 | Italian, Central Valley breeder | 2026-07-14 | Standard patch of capped drone comb. | LAcsd02 x5, LAcsd10 x3. Believable; confirm. | L1 / NB01 |
| D02 | A2 | blue 02 | daughter of Elysian Park swarm | 2026-07-14 | Standard patch of capped drone comb. | "Homozygous" LAcsd04 x4, 4 blank. Second allele missed by the primer. | L1 / NB02 |
| D03 | A3 | blue 03 | Carniolan, bought in | 2026-07-30 | No drone brood. Drone frame in and feed 7/14; take pupae from that frame. | not done | L2 / NB01 |
| D04 | A4 | green 04 | Ventura Co. queen line | 2026-07-14 | Standard patch of capped drone comb. | not done | L1 / NB03 |
| D05 | A5 | green 05 | Ventura Co. queen line | 2026-07-14 | Standard patch of capped drone comb. | not done | L1 / NB04 |
| D06 | A6 | green 06 | Ventura Co. queen line | 2026-07-14 | Standard patch of capped drone comb. | LAcsd16 x4 (faint), LAcsd28 x4. Believable. Faint = one mismatch under primer MR1. | L1 / NB05 |
| D07 | A7 | blue 07 | San Pedro swarm | never | DO NOT SAMPLE. Laying workers, no queen. There is no drone mother here to type. | not done | none |
| D08 | A8 | blue 08 | Italian, Central Valley breeder | 2026-07-14 | Standard patch of capped drone comb. | LAcsd01 x4, LAcsd15 x4. Believable; confirm. | L1 / NB06 |
| D09 | B1 | blue 09 | Griffith Park cut-out | 2026-07-14 | Standard patch. | "Homozygous" LAcsd11 x3, 5 blank. Second allele missed by the primer. | L1 / NB07 |
| D10 | B2 | blue 10 | Griffith Park cut-out | 2026-07-14 | Standard patch of capped drone comb. | not done | L1 / NB08 |
| D11 | B3 | green 11 | Carniolan, bought in | 2026-07-30 | No drone brood. Drone frame in and feed 7/14; take pupae from that frame. | not done | L2 / NB02 |
| D12 | B4 | blue 12 | daughter of San Pedro swarm | 2026-07-28 | Wait until 7/28. Two unmarked frames of D09's brood went in 7/1; any drone in them is out by about 7/25. Sampled earlier, D12 would show D09's alleles. | not done | L2 / NB03 |
| D13 | B5 | blue 13 | Altadena cut-out | 2026-07-14 | Standard patch of capped drone comb. | LAcsd06 x3, LAcsd25 x4. Believable. D13-5 is the one true bad extract. | L1 / NB09 |
| D14 | B6 | blue 14 | Italian x local | 2026-07-14 | Standard patch of capped drone comb. | LAcsd08 x4, LAcsd13 x3. The odd LAcsd18 is most likely a drone drifted from D15 next door. | L1 / NB10 |
| D15 | B7 | blue 15 | Italian, Central Valley breeder | 2026-07-28 | Wait until 7/28. Blue 15 last seen 6/6, unmarked queen laying 6/28. Types the NEW queen. Mark her. | LAcsd05 x3, LAcsd18 x5. That was blue 15. She is gone: void. | L2 / NB04 |
| D16 | B8 | green 16 | Carniolan, bought in | 2026-07-14 | Standard patch of capped drone comb. | not done | L1 / NB11 |
| D17 | C1 | blue 17 | Boyle Heights cut-out | 2026-07-16 | Standard patch of capped drone comb. | "Homozygous" LAcsd10 x5, 3 blank. Second allele missed by the primer. | L1 / NB12 |
| D18 | C2 | blue 18 | Sunland hobby yard | 2026-07-16 | Standard patch of capped drone comb. | not done | L1 / NB13 |
| D19 | C3 | green 19 | Ventura Co. queen line | 2026-07-30 | No drone brood. Drone frame in and feed 7/14; take pupae from that frame. | not done | L2 / NB05 |
| D20 | C4 | blue 20 | San Pedro swarm x Compton cut-out | 2026-07-16 | Standard patch of capped drone comb. | All 8 blank. BOTH alleles missed by the primer. The extracts are good. | L1 / NB14 |
| D21 | C5 | blue 21 | Baldwin Hills swarm | 2026-07-16 | Standard patch of capped drone comb. | not done | L1 / NB15 |
| D22 | C6 | blue 22 | Italian x local | 2026-07-16 | Standard patch of capped drone comb. | not done | L1 / NB16 |
| D23 | C7 | blue 23 | Pacoima cut-out | 2026-07-16 | Standard patch of capped drone comb. | not done | L1 / NB17 |
| D24 | C8 | green 24 | La Crescenta hobby yard | 2026-07-16 | Standard patch of capped drone comb. | not done | L1 / NB18 |
| QM1 | H1 | white 1 | own line, gen 4 | 2026-07-16 | Standard patch of capped drone comb. | not done | L1 / NB19 |
| QM2 | H2 | green 2 | own line, gen 5 | 2026-07-16 | Standard patch of capped drone comb. | not done | L1 / NB20 |
| QM3 | H3 | green 3 | Elysian Park swarm, own daughter | 2026-07-16 | Standard patch of capped drone comb. | not done | L1 / NB21 |
| QM4 | H4 | blue 4 | own line x Topanga swarm | 2026-07-16 | Standard patch of capped drone comb. | not done | L1 / NB22 |

**Sheet: Virgins**

| Sampling plan, the 40 virgins |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Clip all on Mon 9/14, 3 to 6 pm, when the last to hatch are about a day old. One wing tip per queen, micro-elution column, two separate PCRs of 4 uL extract each. About 10 uL is left for a repeat. |   |   |   |   |   |   |
| A virgin that still has only one allele after the repeat is not used. You need about 30 of the 40. |   |   |   |   |   |   |
| Virgin | Mother | Clip | Disc no. / cage (write in) | PCR well, 1st | PCR well, 2nd | Library / barcode |
| V01 | QM1 | 2026-09-14 |   | A1 | A7 | L3 / NB01 |
| V02 | QM1 | 2026-09-14 |   | B1 | B7 | L3 / NB02 |
| V03 | QM1 | 2026-09-14 |   | C1 | C7 | L3 / NB03 |
| V04 | QM1 | 2026-09-14 |   | D1 | D7 | L3 / NB04 |
| V05 | QM1 | 2026-09-14 |   | E1 | E7 | L3 / NB05 |
| V06 | QM1 | 2026-09-14 |   | F1 | F7 | L3 / NB06 |
| V07 | QM1 | 2026-09-14 |   | G1 | G7 | L3 / NB07 |
| V08 | QM1 | 2026-09-14 |   | H1 | H7 | L3 / NB08 |
| V09 | QM1 | 2026-09-14 |   | A2 | A8 | L3 / NB09 |
| V10 | QM1 | 2026-09-14 |   | B2 | B8 | L3 / NB10 |
| V11 | QM2 | 2026-09-14 |   | C2 | C8 | L3 / NB11 |
| V12 | QM2 | 2026-09-14 |   | D2 | D8 | L3 / NB12 |
| V13 | QM2 | 2026-09-14 |   | E2 | E8 | L3 / NB13 |
| V14 | QM2 | 2026-09-14 |   | F2 | F8 | L3 / NB14 |
| V15 | QM2 | 2026-09-14 |   | G2 | G8 | L3 / NB15 |
| V16 | QM2 | 2026-09-14 |   | H2 | H8 | L3 / NB16 |
| V17 | QM2 | 2026-09-14 |   | A3 | A9 | L3 / NB17 |
| V18 | QM2 | 2026-09-14 |   | B3 | B9 | L3 / NB18 |
| V19 | QM2 | 2026-09-14 |   | C3 | C9 | L3 / NB19 |
| V20 | QM2 | 2026-09-14 |   | D3 | D9 | L3 / NB20 |
| V21 | QM3 | 2026-09-14 |   | E3 | E9 | L4 / NB01 |
| V22 | QM3 | 2026-09-14 |   | F3 | F9 | L4 / NB02 |
| V23 | QM3 | 2026-09-14 |   | G3 | G9 | L4 / NB03 |
| V24 | QM3 | 2026-09-14 |   | H3 | H9 | L4 / NB04 |
| V25 | QM3 | 2026-09-14 |   | A4 | A10 | L4 / NB05 |
| V26 | QM3 | 2026-09-14 |   | B4 | B10 | L4 / NB06 |
| V27 | QM3 | 2026-09-14 |   | C4 | C10 | L4 / NB07 |
| V28 | QM3 | 2026-09-14 |   | D4 | D10 | L4 / NB08 |
| V29 | QM3 | 2026-09-14 |   | E4 | E10 | L4 / NB09 |
| V30 | QM3 | 2026-09-14 |   | F4 | F10 | L4 / NB10 |
| V31 | QM4 | 2026-09-14 |   | G4 | G10 | L4 / NB11 |
| V32 | QM4 | 2026-09-14 |   | H4 | H10 | L4 / NB12 |
| V33 | QM4 | 2026-09-14 |   | A5 | A11 | L4 / NB13 |
| V34 | QM4 | 2026-09-14 |   | B5 | B11 | L4 / NB14 |
| V35 | QM4 | 2026-09-14 |   | C5 | C11 | L4 / NB15 |
| V36 | QM4 | 2026-09-14 |   | D5 | D11 | L4 / NB16 |
| V37 | QM4 | 2026-09-14 |   | E5 | E11 | L4 / NB17 |
| V38 | QM4 | 2026-09-14 |   | F5 | F11 | L4 / NB18 |
| V39 | QM4 | 2026-09-14 |   | G5 | G11 | L4 / NB19 |
| V40 | QM4 | 2026-09-14 |   | H5 | H11 | L4 / NB20 |
| Blank A |   | 2026-09-14 |   | A6 | A12 | L3 / NB21 |
| Known pair |   |   |   | B6 | B12 | L3 / NB22 |
| Blank B |   | 2026-09-14 |   | C6 | C12 | L4 / NB21 |
| Known pair |   |   |   | D6 | D12 | L4 / NB22 |
| PCR water |   |   |   | E6 | E12 | gel only |

**Sheet: Primers**

| Primers to order, and the check behind them |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sequences are 5' to 3'. Order unmodified, 25 nmol, desalted. M = A or C, R = A or G (mixed bases, no charge). Copy from here, do not retype. |   |   |   |   |   |   |   |
| Name | Sequence | Bases | Price \$ | Where it sits and why |   |   |   |
| BT-csdF | AAAMGCRTTAGAATCCATTGATTC | 24 | 10.08 | Intron just before exon 8, bases -75 to -52. All 28 alleles match; its last 16 bases never vary. 7 mismatches to fem, one of them the very last base. |   |   |   |
| BT-csdR | TGGTGGACCAATATATCTAAATCTT | 25 | 10.5 | Conserved stretch in exon 8, 117 to 141 bases after the HVR. No variation in any of the 28. 4 mismatches to fem, including the last base. Four bases along from MR1, so its end avoids the spot that made D06 faint. |   |   |   |
| csd-KF | GCAAACTTGATGCATCGTAATGTC | 24 | 10.08 | RESCUE pair only, from Kessler et al. Matches all 28 but also fem, so about half the reads are thrown away. For a hive or virgin that keeps showing one allele. Product 526 to 583 bp. |   |   |   |
| csd-KR | GGTCTGAATCGATAAGCATTAGGTG | 25 | 10.5 | Rescue pair, as above. |   |   |   |
| Total |   | 98 | 41.16 | Carried to sheet Order. |   |   |   |
| Already on the shelf: 28S-F and 28S-R (control for every leg extract), MF1 and MR1 (one comparison well in the proof test, then retire them). |   |   |   |   |   |   |   |
| How each published pair, and ours, fits Folake's v3 sequences |   |   |   |   |   |   |   |
| Allele | Found in | HVR bp | May primer MF1: mismatches | What that means with Taq | Our product bp | Our mismatches F + R | Kessler product bp |
| LAcsd01 | Glassell Park cut-out | 57 | 0 | works | 318 | 0 + 0 | 526 |
| LAcsd02 | commercial Italian, Central Valley | 66 | 1 | works | 327 | 0 + 0 | 535 |
| LAcsd03 | Elysian Park swarm | 78 | 2 | NO PRODUCT: last base and 3rd-last base wrong | 339 | 0 + 0 | 547 |
| LAcsd04 | commercial Carniolan | 66 | 0 | works | 327 | 0 + 0 | 535 |
| LAcsd05 | commercial Italian, Central Valley | 57 | 0 | works | 318 | 0 + 0 | 526 |
| LAcsd06 | San Pedro swarm | 93 | 0 | works | 354 | 0 + 0 | 562 too long to merge |
| LAcsd07 | Ventura Co. queen line | 72 | 0 | works, faint: MR1 has a mismatch 2nd from its end | 333 | 0 + 0 | 541 |
| LAcsd08 | commercial Italian, Georgia | 78 | 0 | works | 339 | 0 + 0 | 547 |
| LAcsd09 | Griffith Park cut-out | 93 | 2 | NO PRODUCT: last base and 3rd-last base wrong | 354 | 0 + 0 | 562 too long to merge |
| LAcsd10 | Whittier swarm | 78 | 0 | works | 339 | 0 + 0 | 547 |
| LAcsd11 | Sunland hobby yard | 66 | 0 | works | 327 | 0 + 0 | 535 |
| LAcsd12 | Baldwin Hills swarm | 87 | 2 | NO PRODUCT: last base and 3rd-last base wrong | 348 | 0 + 0 | 556 |
| LAcsd13 | commercial Italian, Georgia | 57 | 1 | works | 318 | 0 + 0 | 526 |
| LAcsd14 | San Pedro swarm | 114 | 2 | NO PRODUCT: last base and 3rd-last base wrong | 375 | 0 + 0 | 583 too long to merge |
| LAcsd15 | Altadena cut-out | 72 | 0 | works | 333 | 0 + 0 | 541 |
| LAcsd16 | Ventura Co. queen line | 105 | 0 | works, faint: MR1 has a mismatch 2nd from its end | 366 | 0 + 0 | 574 too long to merge |
| LAcsd17 | Boyle Heights cut-out | 78 | 2 | NO PRODUCT: last base and 3rd-last base wrong | 339 | 0 + 0 | 547 |
| LAcsd18 | Sunland hobby yard | 72 | 0 | works | 333 | 0 + 0 | 541 |
| LAcsd19 | Pacoima cut-out | 57 | 0 | works | 318 | 0 + 0 | 526 |
| LAcsd20 | Griffith Park cut-out | 114 | 2 | NO PRODUCT: last base and 3rd-last base wrong | 375 | 0 + 0 | 583 too long to merge |
| LAcsd21 | Wilmington swarm | 93 | 2 | NO PRODUCT: last base and 3rd-last base wrong | 354 | 0 + 0 | 562 too long to merge |
| LAcsd22 | La Crescenta hobby yard | 78 | 0 | works | 339 | 0 + 0 | 547 |
| LAcsd23 | commercial Carniolan | 66 | 0 | works, faint: MR1 has a mismatch 2nd from its end | 327 | 0 + 0 | 535 |
| LAcsd24 | Elysian Park swarm | 87 | 2 | NO PRODUCT: last base and 3rd-last base wrong | 348 | 0 + 0 | 556 |
| LAcsd25 | Altadena cut-out | 66 | 1 | works | 327 | 0 + 0 | 535 |
| LAcsd26 | Topanga swarm | 66 | 0 | works | 327 | 0 + 0 | 535 |
| LAcsd27 | Compton cut-out | 105 | 2 | NO PRODUCT: last base and 3rd-last base wrong | 366 | 0 + 0 | 574 too long to merge |
| LAcsd28 | commercial Carniolan | 72 | 0 | works | 333 | 0 + 0 | 541 |
| LAfem01 | fem paralogue | 36 | 5 | paralogue, not wanted | 297 | 7 + 4 | 505 |
| LAfem02 | fem paralogue | 36 | 5 | paralogue, not wanted | 297 | 7 + 4 | 505 |
| May primers cannot see 9 of 28 alleles. Kessler's product is longer than 560 bp in 7 of 28; two 300-base reads with a 40-base overlap stop at 560, so those alleles would drop out unseen. |   |   |   |   |   |   |   |

**Sheet: Order**

| Order list, Los Feliz Scientific Supply, quote LF-26-0718 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Place Mon 7/13/26 as one order, so cold shipping is paid once. Enzymes and flow cells cannot be returned once shipped. |   |   |   |   |   |   |
| Item | Catalog | Qty | Unit \$ | Line \$ | Due by | Why / does it stretch |
| Flow cell R10.4.1 | FLO-MIN114 | 1 | 900 | 900 | 2026-07-22 | One cell carries all libraries, washed in between. Warranty 12 weeks from receipt, to about 10/14. The two R9.4.1 cells in the fridge do not work with V14 kits. |
| Native Barcoding Kit 24 V14 | SQK-NBD114.24 | 1 | 700 | 700 | 2026-07-27 | 6 libraries; we plan 4 and keep 1 for repeats and 1 spare. |
| Enzyme bundle for native barcoding | LFS-4471 | 1 | 420 | 420 | in stock | 96 samples, 8 libraries. We plan 82; 14 left for repeats. |
| Flow cell wash kit, 6 washes | EXP-WSH004 | 1 | 115 | 115 | 2026-07-20 | 4 washes planned (3 if no repeats). |
| High-fidelity 2x master mix, hot start | LFS-2210 | 1 | 198 | 198 | in stock | 100 x 25 uL = 200 of our 12.5 uL reactions. See count below. |
| Micro-elution DNA columns, 50 | LFS-1050 | 1 | 212 | 212 | in stock | 46 needed, 22 on the shelf. |
| Four primers (sheet Primers), 25 nmol desalted | per base | 98 | 0.42 | 41.16 | 2026-07-16 | 98 bases. |
| Goods |   |   |   | 2586.16 |   |   |
| Sales tax 9.75 % on goods |   |   |   | 252.15 |   |   |
| Cold shipping, flat, one order, not taxed |   |   |   | 58 |   |   |
| TOTAL |   |   |   | 2896.31 |   |   |
| Ceiling |   |   |   | 3200 |   |   |
| Left |   |   |   | 303.69 |   |   |
| Keep the remainder in hand. Uses, in order: (a) 8 single drones by Sanger at the Core for a hive that stays unclear, 8 x \$7 = \$56; (b) a second high-fidelity mix, \$217.31 with tax, plus \$58 if it ships cold. |   |   |   |   |   |   |
| It does not cover a second flow cell (\$900 + tax + \$58 = \$1,045.75). |   |   |   |   |   |   |
| Not ordered on purpose: Flongle cells (ship 8/24, too late for the hives), 96-barcode kit (total would be \$3,291.41), TA cloning, FAM primer, any MiSeq run. |   |   |   |   |   |   |
| Does it stretch? |   |   |   |   |   |   |
| Reagent | Have + order |   | Planned | Spare |   | Count |
| High-fidelity reactions, 12.5 uL | 200 |   | 169 | 31 |   | 9 temperature test + 24 library 1 + 18 library 2 (wing tips twice) + 2 x 45 virgins and controls + 28 repeats |
| Barcoded samples (enzyme bundle) | 96 |   | 82 | 14 |   | 24 + 14 + 22 + 22. What is left is for virgin repeats |
| Micro-elution columns | 72 |   | 46 | 26 |   | 40 virgins + 2 blanks + 3 worker tips + 1 blank |
| Proteinase K, uL | 2500 |   | 1215 | 1285 |   | 27 leg pools and a blank x 10 + 46 column digests x 20 + 3 worker legs x 5 |
| Taq reactions (shelf) | 400 |   | 64 | 336 |   | 24 proof test + 30 for 28S + 10 repeats |
| Library kit, libraries | 6 |   | 5 | 1 |   | 4 planned + 1 repeat |
| Assumed: tips, tubes, 80 % ethanol, column digest buffer (normally in the column kit), number discs, queen glue and CO2 are in the building. Robert to check by Thu 7/16. |   |   |   |   |   |   |

**Sheet: Libraries**

| Barcode map and sample sheets |   |   |   |   |
|---|---|---|---|---|
| The first three columns are the sample sheet for the calling program: for each library copy its rows, with the headings barcode, sample, type, into a csv file (L1\_samples.csv and so on). |   |   |   |   |
| barcode | sample | type | Library | Note |
| barcode01 | D01 | pool | L1 |   |
| barcode02 | D02 | pool | L1 |   |
| barcode03 | D04 | pool | L1 |   |
| barcode04 | D05 | pool | L1 |   |
| barcode05 | D06 | pool | L1 |   |
| barcode06 | D08 | pool | L1 |   |
| barcode07 | D09 | pool | L1 |   |
| barcode08 | D10 | pool | L1 |   |
| barcode09 | D13 | pool | L1 |   |
| barcode10 | D14 | pool | L1 |   |
| barcode11 | D16 | pool | L1 |   |
| barcode12 | D17 | pool | L1 |   |
| barcode13 | D18 | pool | L1 |   |
| barcode14 | D20 | pool | L1 |   |
| barcode15 | D21 | pool | L1 |   |
| barcode16 | D22 | pool | L1 |   |
| barcode17 | D23 | pool | L1 |   |
| barcode18 | D24 | pool | L1 |   |
| barcode19 | QM1 | pool | L1 |   |
| barcode20 | QM2 | pool | L1 |   |
| barcode21 | QM3 | pool | L1 |   |
| barcode22 | QM4 | pool | L1 |   |
| barcode23 | blank\_L1 | blank | L1 | Extraction blank: resin and proteinase, no legs |
| barcode24 | known\_L1 | single | L1 | May wells B3 + B4, 1:1. Must read LAcsd16 and LAcsd01 (long + short) |
| barcode01 | D03 | pool | L2 |   |
| barcode02 | D11 | pool | L2 |   |
| barcode03 | D12 | pool | L2 |   |
| barcode04 | D15 | pool | L2 |   |
| barcode05 | D19 | pool | L2 |   |
| barcode06 | W1\_wing | single | L2 | Practice worker, wing tip on column |
| barcode07 | W2\_wing | single | L2 | Practice worker, wing tip on column |
| barcode08 | W3\_wing | single | L2 | Practice worker, wing tip on column |
| barcode09 | W1\_leg | single | L2 | Same worker, leg. Wing and leg must agree, and show one of QM1's alleles |
| barcode10 | W2\_leg | single | L2 | Same worker, leg. Wing and leg must agree, and show one of QM1's alleles |
| barcode11 | W3\_leg | single | L2 | Same worker, leg. Wing and leg must agree, and show one of QM1's alleles |
| barcode12 | blank\_L2 | blank | L2 | Column blank |
| barcode13 | (repeat 1) | pool | L2 | Only if library 1 needs it; delete if unused |
| barcode14 | (repeat 2) | pool | L2 | Only if library 1 needs it; delete if unused |
| barcode01 | V01 | single | L3 |   |
| barcode02 | V02 | single | L3 |   |
| barcode03 | V03 | single | L3 |   |
| barcode04 | V04 | single | L3 |   |
| barcode05 | V05 | single | L3 |   |
| barcode06 | V06 | single | L3 |   |
| barcode07 | V07 | single | L3 |   |
| barcode08 | V08 | single | L3 |   |
| barcode09 | V09 | single | L3 |   |
| barcode10 | V10 | single | L3 |   |
| barcode11 | V11 | single | L3 |   |
| barcode12 | V12 | single | L3 |   |
| barcode13 | V13 | single | L3 |   |
| barcode14 | V14 | single | L3 |   |
| barcode15 | V15 | single | L3 |   |
| barcode16 | V16 | single | L3 |   |
| barcode17 | V17 | single | L3 |   |
| barcode18 | V18 | single | L3 |   |
| barcode19 | V19 | single | L3 |   |

… (26 more rows in the original file)

**Sheet: Alleles**

| Allele names and specificity groups |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Match on the GROUP, not the name. Folake's names follow the DNA. Two names with the same protein are one sex allele to the bee. |   |   |   |   |   |   |   |
| Rule: same HVR protein, or same length with 4 or fewer amino acid changes = same group. Beaumont 2016: 1-2 changes at the same length gave 0-35 % females; 5 or more, or a length difference as well, gave normal females. 3-4 is untested ground, so it is treated as the same. |   |   |   |   |   |   |   |
| New alleles: add name and group in the yellow rows (the calling program gives both). The sheets Calls and Pairing pick them up. Send new sequences to Folake. |   |   |   |   |   |   |   |
| Allele | Group | Source (Folake) | HVR bp | Sample | HVR protein | Seen in May | Note |
| LAcsd01 | S01 | Glassell Park cut-out | 57 | LAB25-004 | NNTNYNSNYYKYNSNYYKY | D08 |   |
| LAcsd02 | S02 | commercial Italian, Central Valley | 66 | LAB25-007 | NNNNYYNNNNYKNNKYKHYKYN | D01 |   |
| LAcsd03 | S03 | Elysian Park swarm | 78 | LAB25-011 | NNYKYNNYNYNKHYNYKNYNKNNSNY |   |   |
| LAcsd04 | S04 | commercial Carniolan | 66 | LAB25-012 | NNNYKNNNNKYNSNNNNYYNNN | D02 |   |
| LAcsd05 | S05 | commercial Italian, Central Valley | 57 | LAB25-015 | NNYKYNYKNNNYNKYNSNY | old D15 | Same protein as LAcsd19 |
| LAcsd06 | S06 | San Pedro swarm | 93 | LAB25-018 | NNSNNYNKNYKYKYNNNNSNNNYKNNNNSNN | D13 |   |
| LAcsd07 | S07 | Ventura Co. queen line | 72 | LAB25-023 | NNKYNKYNTNYKHYNYNYNKNNKY |   |   |
| LAcsd08 | S08 | commercial Italian, Georgia | 78 | LAB25-025 | NNNNYHNNYKYNSNYNYKNYNNNYKY | D14 | 1 change from LAcsd22 |
| LAcsd09 | S09 | Griffith Park cut-out | 93 | LAB25-031 | NNTNYSNNKYNSNNYNNNNYKNHNNKHYKYN |   |   |
| LAcsd10 | S10 | Whittier swarm | 78 | LAB25-033 | NNTNYNNYNYNNSNYYKYSNNNYNNY | D01, D17 |   |
| LAcsd11 | S11 | Sunland hobby yard | 66 | LAB25-036 | NNNKYSNNYKYTNYNYNNYNYN | D09 | Same HVR as LAcsd26, DNA and protein |
| LAcsd12 | S12 | Baldwin Hills swarm | 87 | LAB25-040 | NNNNYNYNTNYNNYSNNNNYKYNNKYNNN |   |   |
| LAcsd13 | S13 | commercial Italian, Georgia | 57 | LAB25-041 | NNNSNYKYNYNNNNNYYKY | D14 |   |
| LAcsd14 | S14 | San Pedro swarm | 114 | LAB25-046 | NNYNKNKYNYNNNYNNNTNYNNNTNYNYNNYNYNNSNY |   |   |
| LAcsd15 | S15 | Altadena cut-out | 72 | LAB25-052 | NNYKYNKYYKYSNNNYNNNNYNKN | D08 |   |
| LAcsd16 | S16 | Ventura Co. queen line | 105 | LAB25-055 | NNKYNHNNYNKNTNYNYNNYYKYKYNTNYKYNTNY | D06 |   |
| LAcsd17 | S17 | Boyle Heights cut-out | 78 | LAB25-058 | NNNSNYNYNTNYNYKNKYNNYKNKYN |   |   |
| LAcsd18 | S18 | Sunland hobby yard | 72 | LAB25-060 | NNKYNNNYYNNNHNNNYNKYNTNY | old D15 |   |
| LAcsd19 | S05 | Pacoima cut-out | 57 | LAB25-063 | NNYKYNYKNNNYNKYNSNY |   | Same protein as LAcsd05 |
| LAcsd20 | S20 | Griffith Park cut-out | 114 | LAB25-067 | NNKHYNYKNYKYTNYNYNNNYHNNNYNNSNYYNNNSNN |   |   |
| LAcsd21 | S21 | Wilmington swarm | 93 | LAB25-070 | NNNYNYNKNSNNYNNNKHYKYNYKYTNYNYN |   |   |
| LAcsd22 | S08 | La Crescenta hobby yard | 78 | LAB25-074 | NNNNYHNNYKYNSSYNYKNYNNNYKY |   | 1 change from LAcsd08 |
| LAcsd23 | S23 | commercial Carniolan | 66 | LAB25-079 | NNTNYSNNYKYNYNNYTNYNKY |   |   |
| LAcsd24 | S24 | Elysian Park swarm | 87 | LAB25-081 | NNNYNYNNNNNYNYKNNNNYKYYNNNNNY |   |   |
| LAcsd25 | S25 | Altadena cut-out | 66 | LAB25-088 | NNNKYTNYYNNNSNNTNYYNKN | D13 |   |
| LAcsd26 | S11 | Topanga swarm | 66 | LAB25-090 | NNNKYSNNYKYTNYNYNNYNYN |   | Same HVR as LAcsd11, DNA and protein |
| LAcsd27 | S27 | Compton cut-out | 105 | LAB25-093 | NNNYKNNNYHNNKYNTNYYNNNNYNNYNYKNNYKN |   |   |
| LAcsd28 | S28 | commercial Carniolan | 72 | LAB25-097 | NNHNNHNNNSNYNNYNNNYKYYKY | D06 |   |

**Sheet: Calls**

| Calls: type allele names here |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fill in the yellow cells with the allele names from the calling program, for samples marked CALLED only. Leave everything else empty. Groups fill themselves; '?' means the name is not on sheet Alleles. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Choosing the ten: (1) both alleles called and the marked queen seen; (2) lowest 'QMs sharing'; (3) no group in more than two of the ten. Put x under Chosen. Name two reserves. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hive | Allele 1 | Allele 2 | Group 1 | Group 2 | QMs sharing a group | Chosen (x) | Virgin | Mother | Allele 1 | Allele 2 | Group 1 | Group 2 | Mother check |
| D01 |   |   |   |   |   |   | V01 | QM1 |   |   |   |   |   |
| D02 |   |   |   |   |   |   | V02 | QM1 |   |   |   |   |   |
| D03 |   |   |   |   |   |   | V03 | QM1 |   |   |   |   |   |
| D04 |   |   |   |   |   |   | V04 | QM1 |   |   |   |   |   |
| D05 |   |   |   |   |   |   | V05 | QM1 |   |   |   |   |   |
| D06 |   |   |   |   |   |   | V06 | QM1 |   |   |   |   |   |
| D08 |   |   |   |   |   |   | V07 | QM1 |   |   |   |   |   |
| D09 |   |   |   |   |   |   | V08 | QM1 |   |   |   |   |   |
| D10 |   |   |   |   |   |   | V09 | QM1 |   |   |   |   |   |
| D11 |   |   |   |   |   |   | V10 | QM1 |   |   |   |   |   |
| D12 |   |   |   |   |   |   | V11 | QM2 |   |   |   |   |   |
| D13 |   |   |   |   |   |   | V12 | QM2 |   |   |   |   |   |
| D14 |   |   |   |   |   |   | V13 | QM2 |   |   |   |   |   |
| D15 |   |   |   |   |   |   | V14 | QM2 |   |   |   |   |   |
| D16 |   |   |   |   |   |   | V15 | QM2 |   |   |   |   |   |
| D17 |   |   |   |   |   |   | V16 | QM2 |   |   |   |   |   |
| D18 |   |   |   |   |   |   | V17 | QM2 |   |   |   |   |   |
| D19 |   |   |   |   |   |   | V18 | QM2 |   |   |   |   |   |
| D20 |   |   |   |   |   |   | V19 | QM2 |   |   |   |   |   |
| D21 |   |   |   |   |   |   | V20 | QM2 |   |   |   |   |   |
| D22 |   |   |   |   |   |   | V21 | QM3 |   |   |   |   |   |
| D23 |   |   |   |   |   |   | V22 | QM3 |   |   |   |   |   |
| D24 |   |   |   |   |   |   | V23 | QM3 |   |   |   |   |   |
| QM1 |   |   |   |   |   |   | V24 | QM3 |   |   |   |   |   |
| QM2 |   |   |   |   |   |   | V25 | QM3 |   |   |   |   |   |
| QM3 |   |   |   |   |   |   | V26 | QM3 |   |   |   |   |   |
| QM4 |   |   |   |   |   |   | V27 | QM3 |   |   |   |   |   |
|   |   |   |   |   |   |   | V28 | QM3 |   |   |   |   |   |
|   |   |   |   |   |   |   | V29 | QM3 |   |   |   |   |   |
|   |   |   |   |   |   |   | V30 | QM3 |   |   |   |   |   |
|   |   |   |   |   |   |   | V31 | QM4 |   |   |   |   |   |
|   |   |   |   |   |   |   | V32 | QM4 |   |   |   |   |   |
|   |   |   |   |   |   |   | V33 | QM4 |   |   |   |   |   |
|   |   |   |   |   |   |   | V34 | QM4 |   |   |   |   |   |
|   |   |   |   |   |   |   | V35 | QM4 |   |   |   |   |   |
|   |   |   |   |   |   |   | V36 | QM4 |   |   |   |   |   |
|   |   |   |   |   |   |   | V37 | QM4 |   |   |   |   |   |
|   |   |   |   |   |   |   | V38 | QM4 |   |   |   |   |   |
|   |   |   |   |   |   |   | V39 | QM4 |   |   |   |   |   |
|   |   |   |   |   |   |   | V40 | QM4 |   |   |   |   |   |

**Sheet: Pairing**

| Pairing: which drone hive may go to which virgin |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fills itself from sheet Calls. ok = no shared group. NO = they share one; do not use. Blank = one of them is not fully called; do not use. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns marked x are the ten hives with drones. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chosen |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Virgin | ok among the ten | D01 | D02 | D03 | D04 | D05 | D06 | D08 | D09 | D10 | D11 | D12 | D13 | D14 | D15 |
| V01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V04 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V05 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V08 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V09 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V28 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V32 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V34 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V35 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V36 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V37 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V38 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V39 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## memo\_csd\_typing\_method.docx

[Open the file](output/memo_csd_typing_method.docx) · Word document, 41 KB

**To:** Teresa Esposito **Date:** Friday, July 10, 2026 **Cc:** Hannah Soto, Robert Nakamura, Alexander Novak

#### The answer

**Neither Kessler nor Marchetti.** We use one new, short PCR on every bee and read it on our own MinION, following the library method of Duarte et al. (2023). For each drone mother we pool one leg from 16 of her drone pupae. For each virgin we use a clipped wing tip, which does her no harm. Total **\$2,896.31** with tax and shipping, \$303.69 under your ceiling. Results come in time: drone hives by Wed August 5, virgins by Fri September 18.

**What I need from you**

- **A yes by Monday**, so Gloria can place the order on the 13th. The barcoding kit takes 10 business days and we need it on July 28.

- **Someone for Monday evening 9/14 and Friday 9/18.** Robert is not in on those days. I have written in Alexander; please check with him.

- **D15:** do you still want it? Blue 15 is gone and a new, unmarked queen is laying. We would be typing her, not the queen who made last year's honey.

- **D07 comes off the list.** Several eggs per cell, eggs on the walls and no queen since June 9 mean laying workers. There is no drone mother there. So it is 23 hives, not 24. I added your four queen mothers, at no extra cost, because it lets you pick the ten drone hives before the virgins exist and gives us a check on every virgin.

#### What to make of the May results

Alexander's bench work was good. The primer was the problem. A queen cannot be homozygous for a sex allele: she would have been a drone. So the three "homozygous" hives each have a second allele we did not see. I checked the May forward primer (MF1) against Folake's sequences. **In 9 of her 28 alleles the last base and the third-last base of the primer do not fit**, and Taq hardly ever starts from that. All nine came from local swarms and cut-outs, none from bought-in stock. The Marchetti primers were designed on European bees.

The "leg prep" explanation does not hold. All 20 blank samples gave a good 28S band, and had as much DNA as the ones that worked (13.1 against 12.8 ng/µL on average). More tissue would give the same blanks. Only D13-5 was a truly bad extract.

| **Hives**          | **May call**        | **How to read it**                                                                                                                                                                 |
|--------------------|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D01, D06, D08, D13 | two alleles each    | Probably right. Use as a cross-check, not as the answer. D06 was faint because the other primer has one misfit on LAcsd16.                                                         |
| D02, D09, D17      | "homozygous"        | **Wrong.** One allele is right (LAcsd04, 11, 10). The other is missing. Acting on these would have let shot brood through.                                                         |
| D20                | "colony failed"     | Almost certainly **both** alleles are ones the primer misses. Do not re-extract.                                                                                                   |
| D14                | two + one odd drone | LAcsd08 and 13. The odd LAcsd18 is most likely a drone that drifted in from D15 next door (LAcsd05 and 18). Adults off the comb are not safe to sample at 3 ft spacing; pupae are. |
| D15                | two alleles         | Void. That was the old queen.                                                                                                                                                      |

#### Why this and not the others

| **Method**                        | **Sees our 28 known alleles?**                                                   | **Works on a live virgin?**                                                    | **Back before 9/21?**                 | **Cost**                      |
|-----------------------------------|----------------------------------------------------------------------------------|--------------------------------------------------------------------------------|---------------------------------------|-------------------------------|
| Marchetti 2014, as in May         | 19 of 28                                                                         | No. She has two alleles and Sanger prints them on top of each other            | No. Core needs 5-7 business days      | \$1,288 for 23 hives only     |
| Kessler 2019, one tube per hive   | 21 of 28. The longest 7 are too long for the two reads to meet and vanish unseen | No. It is a 30-worker pool                                                     | No. 15-20 business days               | \$2,741 for 23 hives only     |
| Brandvold 2017, fragment length   | 19 of 28 (same primers), and those 28 have only 8 lengths between them           | Two lengths, not two alleles                                                   | No. 5 business days, Tue and Fri runs | Low                           |
| Duarte 2023, as published         | 28 of 28                                                                         | Rarely. Its 1.9 kb product came up in 6 of 40 wing tips (Tanaka-Whitlock 2021) | Yes, in house                         | Fits                          |
| **Ours: Duarte with a short PCR** | **28 of 28**                                                                     | **Yes. 39 of 40 wing tips worked at 390 bp; ours is 318-375 bp**               | **Yes, in house**                     | **\$2,896.31 for everything** |

**On Kessler.** You still get your one tube per hive; only what goes in it changes. The published version is a good tool for counting alleles in a population. You need to know which two belong to the queen, and it can only guess that from read shares, because the pool holds her mates' alleles too. Also, the authors published a correction in 2020 (number 11 in your search): 14 of their 61 alleles were PCR artefacts. **On Marchetti.** The idea of reading a queen through her sons is right, and I kept it. Better primers would fix the hives, but not the virgins. Since the virgins need the MinION anyway, running the hives on it adds little to the bill.

The rest of the search gave nothing better. The melting-curve paper, which looks ideal, was retracted in 2019. SNP arrays were right only 22-46 % of the time in open populations.

#### What I changed from the published version

| **Published**                           | **Ours**                                                       | **Why**                                                                                                                        |
|-----------------------------------------|----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| 1.9 kb product (Duarte primers)         | New pair BT-csdF / BT-csdR, 318-375 bp                         | Wing-tip DNA is broken. Both primers match all 28 local alleles exactly and misfit the look-alike gene *fem* at the last base. |
| Workers, whole thorax                   | Hives: 16 drone pupae, a leg each, one tube. Virgins: wing tip | 16 sons leave a 0.003 % chance of missing an allele (8 leave 0.8 %). Pupae cannot drift.                                       |
| 0.6x and 0.5x beads, long-fragment wash | 1.2x and 1.0x beads, short-fragment wash                       | The published clean-up would throw our short product away.                                                                     |
| 235 ng per sample                       | 43 ng per sample                                               | Same number of molecules; ours are shorter.                                                                                    |
| 28 cycles, one PCR                      | 28 for hives; two separate PCRs of 30 for virgins              | One PCR in 25 loses an allele from a wing tip. A second finds it.                                                              |
| Any group under 20 % is noise           | 20 % for virgins, 10 % for pools                               | In a pool of 16 the rarer allele can fall below 20 % by chance.                                                                |
| Alleles named by DNA                    | Matched by **protein group**                                   | See below.                                                                                                                     |

**Names are not alleles.** LAcsd05 and 19 make the same protein, and so do 11 and 26. LAcsd08 and 22 differ by one amino acid. To the bees each pair is one sex allele, or close enough to give dead brood. It matters here: in May D09 showed LAcsd11 and D14 showed LAcsd08. We call two alleles "the same" if the variable region differs by four amino acids or fewer at the same length. That is on the safe side of the one study that tested it (Beaumont 2016, 14 crosses).

#### What could still go wrong

- **The new primers have not touched a bee yet.** I checked them on paper against 30 sequences. On Tue July 21 Robert runs them on the 20 blank wells from May. At least 18 should light up. If they do not, my reading of May is wrong and we stop before using the flow cell. Orders cannot wait for that test; the kit would come too late. Alexander should also check them against the whole bee genome before Monday.

- **Unknown alleles.** Folake still finds new ones. The method reads them like any other. If one hides from our primers, the queen shows a single allele, which is impossible, so we will notice. A rescue primer pair is on the order.

- **One flow cell for everything.** It is washed and reused four times if we need a repeat run; Duarte did three. Robert checks it on August 25. A replacement costs \$1,045.75 and would break the ceiling, so that would be your call.

- **The calling program is new.** Robert gets a small program that turns reads into allele names. I tested it on made-up reads covering all 28 alleles and it named every pair correctly. Real reads will be messier, so each library carries a known pair that must come out right.

- **A tight virgin week.** Clipped Monday, result Thursday, repeats Friday. Expect to lose a few; Hannah needs about 30 of 40. Any virgin without two clear alleles is dropped, never guessed.

- **Drones in the wrong hive in September.** Perfect typing is wasted if Sharon draws semen from a drifted drone. Hannah should cage the drone frames and paint the drones as they hatch.

- **Queens change.** Two of the 24 hives lost theirs in June. Hannah checks the mark at sampling and again before the comb goes in.

- **D03, D11, D19** have no drone brood. They get a drone frame on Tuesday the 14th. If they do not lay it up, they sit this year out.

**Dates that do not move:** order Mon 7/13; ten drone hives named Wed 8/5; drone comb in Thu 8/6 (last safe day Tue 8/11); graft Tue 9/1; clip Mon 9/14. Hannah's hives and days are on the **first sheet of the workbook**.
