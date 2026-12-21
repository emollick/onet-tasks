# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DMS132\_HW5\_Key\_Su26.docx

[Open the file](output/DMS132_HW5_Key_Su26.docx) · Word document, 40 KB

Sycamore Canyon College of Medical Imaging

#### DMS 132 Homework 5: ANSWER KEY

Pulsed Ultrasound, Range and Axial Resolution · Summer 2026 · Due Thursday, June 25 · 50 points

| **Grading notes for Dennis.** Points are in brackets at the right. Accept answers within 2% of the key. Take off 1 point per problem, once, for a missing or wrong unit, unless a conversion point is already lost for it. If an early part is wrong but carried forward correctly, give full credit for the later parts. A bare correct number with no setup gets half. Where a “common slip” line gives a score, use that score. The 13 µs rule, 77/depth and *c* = 1.54 mm/µs agree to within 1%, so accept any of them. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### Part A

**1.** **Pulse duration and length (4) · Outcome 5.1**

> PD = *n* / *f* = 3 / 7.0 MHz = 0.429 µs **\[2\]**
>
> *λ* = *c* / *f* = (1.54 mm/µs) / 7.0 MHz = 0.220 mm **\[1\]**
>
> SPL = *n* × *λ* = 3 × 0.220 mm = 0.660 mm **\[1\]**

**2.** **PRP, PRF and the control (4) · Outcome 5.2**

> PRP = 0.16 ms × 1000 µs/ms = 160 µs **\[1\]**
>
> PRF = 1000 / 160 µs = 6.25 kHz **\[2\]**
>
> The depth control. **\[1\]**
>
> Frequency, gain or focus gets no credit for the last point.
>
> Common slip: 1000 / 0.16 = 6250 kHz (ms not converted). Give 1 of the 3 calculation points; the control is scored separately.
>
> 6250 Hz is the right value in the wrong unit. Take off 1.

**3.** **Aorta walls (4) · Outcome 5.3**

> Front wall: 97.5 µs / (13 µs/cm) = 7.50 cm **\[1\]**
>
> Back wall: 123.5 µs / (13 µs/cm) = 9.50 cm **\[1\]**
>
> Width: 9.50 − 7.50 = 2.00 cm **\[1\]**
>
> = 20.0 mm **\[1\]**
>
> Timing the gap directly, 26.0 µs / (13 µs/cm) = 2.00 cm, is fine for the width.
>
> Common slip: dividing by 2 again (3.75 cm, 4.75 cm, 10.0 mm). Give 2 of 4.

**4.** **Duty factor (4) · Outcome 5.5**

> Same unit first: PRP = 0.24 ms = 240 µs **\[1\]**
>
> DF = 0.72 µs / 240 µs = 0.00300, or 0.300% **\[1\]**
>
> Sending: 0.00300 × 1000 ms = 3.00 ms **\[1\]**
>
> Listening: 1000 − 3.00 = 997 ms **\[1\]**
>
> Common slip: 0.72 / 0.24 = 3.00, or 300% (µs over ms). Give 2 of 4. A duty factor can’t be over 100%.

**5.** **Review: unit conversions (4) · Week 1**

> 14.6 cm × 10 mm/cm = 146 mm **\[1\]**
>
> 4.20 mm × (1 cm / 10 mm) = 0.420 cm **\[1\]**
>
> 0.350 ms × 1000 µs/ms = 350 µs **\[1\]**
>
> 48.0 µs × (1 ms / 1000 µs) = 0.0480 ms **\[1\]**
>
> A decimal point in the wrong place gets no credit for that line.

##### Part B

**6.** **ABD-GEN and the depth control (8) · Outcomes 5.2, 5.3, 5.4**

> \(a\) PRP = 1000 / 4.5 kHz = 222 µs **\[2\]**
>
> \(b\) *t* = 13 µs/cm × 16 cm = 208 µs **\[1\]**
>
> Yes. 208 µs is less than 222 µs, so the echo is back before the next pulse. **\[1\]**
>
> \(c\) PRF_(max) = 77 / 22 = 3.50 kHz **\[1\]**
>
> No. 4.5 kHz is over the limit, so the machine has to slow down. **\[1\]**
>
> \(d\) Echo time = 13 × 20 = 260 µs. It arrives 260 − 222 = 38 µs after the second pulse. **\[1\]**
>
> Drawn at 37.8 / 13 = 2.91 cm (2.92 cm if 38 is used) **\[1\]**
>
> Also right in (d): the farthest depth one pulse can cover is 222/13 = 17.1 cm, and 20 − 17.1 = 2.9 cm.
>
> Common slip in (b): doubling the 13 µs rule (416 µs, “no”). Give 1 of 2.
>
> Common slip in (d): stopping at 17.1 cm, or answering 20 cm. Give 1 of 2 if 260 µs is shown, otherwise 0.

**7.** **Pulse duration and duty factor (8) · Outcomes 5.1, 5.2, 5.5**

> \(a\) ABD-GEN: PD = 3 / 3.5 MHz = 0.857 µs **\[1\]**
>
> CAROTID: PD = 3 / 7.5 MHz = 0.400 µs **\[1\]**
>
> \(b\) CAROTID: PRP = 1000 / 15 kHz = 66.7 µs (ABD-GEN is 222 µs, from 6a) **\[1\]**
>
> ABD-GEN: DF = 0.857 / 222 = 0.00386, or 0.386% **\[1\]**
>
> CAROTID: DF = 0.400 / 66.7 = 0.00600, or 0.600% **\[1\]**
>
> \(c\) PD stays the same. Frequency and number of cycles set it, and depth changes neither. **\[1\]**
>
> PRP goes up. The machine waits for echoes from 6 cm, at least 13 × 6 = 78.0 µs. **\[1\]**
>
> DF goes down. The same PD is divided by a longer PRP. **\[1\]**
>
> Reasons in words are enough in (c). All three directions right with no reasons: give 1 of 3.
>
> DF = PD × PRF is also fine in (b), with kHz changed to Hz and µs to s. It earns the PRP point.

**8.** **Axial resolution: frequency and cycles (8) · Outcome 5.6**

> \(a\) CAROTID: *λ* = 1.54 / 7.5 = 0.205 mm; SPL = 3*λ* = 0.616 mm; SPL/2 = 0.308 mm **\[1\]**
>
> BREAST: *λ* = 1.54 / 10 = 0.154 mm; SPL = 3*λ* = 0.462 mm; SPL/2 = 0.231 mm **\[1\]**
>
> THYROID: *λ* = 0.154 mm; SPL = 2*λ* = 0.308 mm; SPL/2 = 0.154 mm **\[1\]**
>
> \(b\) BREAST and THYROID show two pins. CAROTID shows one. **\[1\]**
>
> Reason: 0.25 mm is more than 0.231 and 0.154 mm, but less than 0.308 mm. **\[1\]**
>
> \(c\) CAROTID to BREAST: frequency goes up (7.5 to 10 MHz), so the wavelength and pulse are shorter. **\[1\]**
>
> BREAST to THYROID: cycles go down (3 to 2) at the same frequency, so the pulse is shorter. **\[1\]**
>
> \(d\) Nothing. It stays 0.154 mm; the pulse length doesn’t depend on depth. **\[1\]**
>
> “Depth” or “PRF” as the setting in (c) gets no credit. Neither one affects axial resolution.
>
> Common slip in (a): not halving (0.616, 0.462, 0.308). Give 1 of 3. Carried into (b), no preset shows two pins: full credit there.
>
> Common slip in (a): leaving out the cycles and using *λ*/2 (0.103, 0.077, 0.077). Give 1 of 3. Carried into (b), all three show two pins: full credit there.

##### Part C

**9.** **Why the PRF comes down (3) · Outcomes 5.2, 5.4**

> The machine waits for the echo from the bottom of the image before it pulses again, and a deeper image means a longer round trip (13 µs more for every cm). **\[1\]**
>
> So the PRP gets longer, and the PRF, its reciprocal, gets lower. **\[1\]**
>
> If it didn’t, late echoes would be timed from the wrong pulse and drawn too shallow: range ambiguity. **\[1\]**
>
> Give the last point for a correct description even without the term. The term alone, with no description, gets no point.
>
> “Sound is weaker at depth” or “the frame rate drops” does not answer the question; no credit for either alone.

**10.** **“Its frequency is higher” (3) · Outcomes 5.1, 5.6**

> Not right. OB-2T has the better (smaller) axial resolution. **\[1\]**
>
> Axial resolution is half the pulse length, and pulse length is cycles × wavelength. Both count, not just frequency. **\[1\]**
>
> RENAL’s wavelength is a little shorter, but it sends a third cycle, so its pulse is longer overall. **\[1\]**
>
> Check: RENAL 3 × 0.385 / 2 = 0.578 mm. OB-2T 2 × 0.440 / 2 = 0.440 mm.
>
> Numbers are not required if the reasoning is complete. Numbers alone, with no sentence, get 1 of 3.

## DMS132\_HW5\_Su26.docx

[Open the file](output/DMS132_HW5_Su26.docx) · Word document, 39 KB

Sycamore Canyon College of Medical Imaging

#### DMS 132 Homework 5: Pulsed Ultrasound, Range and Axial Resolution

Summer 2026 · Out Thursday, June 18 · **Due Thursday, June 25, start of class** · 50 points · Reader Chapter 5

Name \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Section ☐ 01 (day) ☐ 02 (evening)

| **Use unless a problem says otherwise:** speed of sound in soft tissue 1540 m/s (1.54 mm/µs); the 13 µs rule for go-return time. Show the setup with units. Give answers to three significant figures, in the unit asked for. Work on your own paper and staple this sheet on top. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### Part A. Basics (4 points each)

**1.** A 7.0 MHz pulse has 3 cycles. Find its pulse duration, in µs, and its spatial pulse length in soft tissue, in mm. *(4)*

**2.** A machine starts a new pulse every 0.16 ms. Write the pulse repetition period in µs, then find the pulse repetition frequency in kHz. Which control on the console would you use to change it? *(4)*

**3.** On an abdominal aorta, the echo from the front wall gets back 97.5 µs after the pulse goes out. The back-wall echo gets back at 123.5 µs. How deep is each wall, in cm? How wide is the aorta, front to back, in mm? *(4)*

**4.** A pulse lasts 0.72 µs, and the pulse repetition period is 0.24 ms. Find the duty factor, as a percentage. In one second of scanning, how many milliseconds does the machine spend sending sound, and how many listening? *(4)*

**5.** **Review, Week 1.** Convert, showing each conversion factor: a liver 14.6 cm long, to mm; a bile duct 4.20 mm wide, to cm; 0.350 ms to µs; 48.0 µs to ms. *(4)*

##### Part B. At the machine (8 points each)

These are our own scan lab presets, read off the consoles on June 8. PRF is what the machine actually runs, not the limit. Problems 6 and 7 use this table.

| **Preset** | **Exam**         | **Probe** | **Frequency (MHz)** | **Cycles per pulse** | **Depth (cm)** | **PRF (kHz)** |
|------------|------------------|-----------|---------------------|----------------------|----------------|---------------|
| ABD-GEN    | Abdomen, general | C5-2      | 3.5                 | 3                    | 16             | 4.5           |
| CAROTID    | Carotid          | L12-5     | 7.5                 | 3                    | 4              | 15.0          |

**6.** You are scanning on ABD-GEN.

> \(a\) Find the pulse repetition period, in µs. *(2)*
>
> \(b\) How long does an echo from the bottom of the 16 cm image take to get back, in µs? Is it back before the next pulse goes out? *(2)*
>
> \(c\) The patient is large, so you turn the depth up to 22 cm. Find the highest PRF for that depth. Can the machine keep running at 4.5 kHz? *(2)*
>
> \(d\) Suppose the PRF stayed at 4.5 kHz anyway. A strong reflector is really 20 cm deep. At what depth does the machine draw it, in cm? *(2)*

**7.** Compare ABD-GEN with CAROTID.

> \(a\) Find the pulse duration on each preset, in µs. *(2)*
>
> \(b\) Find the duty factor on each preset, as a percentage. *(3)*
>
> \(c\) On CAROTID, you turn the depth up from 4 cm to 6 cm. For pulse duration, pulse repetition period and duty factor, say whether each one goes up, goes down or stays the same. Give a reason for each. *(3)*

**8.** These three scan lab presets all use the same linear probe.

| **Preset** | **Exam** | **Probe** | **Frequency (MHz)** | **Cycles per pulse** | **Depth (cm)** | **PRF (kHz)** |
|------------|----------|-----------|---------------------|----------------------|----------------|---------------|
| CAROTID    | Carotid  | L12-5     | 7.5                 | 3                    | 4              | 15.0          |
| BREAST     | Breast   | L12-5     | 10.0                | 3                    | 5              | 13.0          |
| THYROID    | Thyroid  | L12-5     | 10.0                | 2                    | 4              | 16.0          |

> \(a\) Find the axial resolution of each preset, in mm. *(3)*
>
> \(b\) Our test phantom has two pins 0.25 mm apart, one behind the other along the beam. From your numbers, which of the three presets show two pins? *(2)*
>
> \(c\) Going from CAROTID to BREAST, which setting makes the axial resolution better, and how? Going from BREAST to THYROID, which setting does it, and how? *(2)*
>
> \(d\) On THYROID, you turn the depth up from 4 cm to 6 cm. What happens to the axial resolution? *(1)*

##### Part C. Explain it (3 points each)

Two to four sentences each. Use the vocabulary from the chapter.

**9.** You turn the depth up, and the PRF on the screen goes down. A classmate asks if something is wrong with the machine. Explain why the PRF has to come down, and what would go wrong in the image if it didn’t. *(3)*

**10.** On the curved probe, the kidney preset (RENAL) sends 3-cycle pulses at 4.0 MHz. The obstetric preset (OB-2T) sends 2-cycle pulses at 3.5 MHz. A classmate says, “RENAL has the better axial resolution, because its frequency is higher.” Is that right? Explain in terms of the length of the pulse. *(3)*
