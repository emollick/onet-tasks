# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DMS132\_HW4\_Key\_Su26.docx

[Open the file](inputs/DMS132_HW4_Key_Su26.docx) · Word document, 39 KB

Sycamore Canyon College of Medical Imaging

#### DMS 132 Homework 4: ANSWER KEY

Attenuation, Impedance and Reflection · Summer 2026 · Due Thursday, June 18 · 50 points

| **Grading notes for Dennis.** Points are in brackets at the right. Accept answers within 2% of the key. Take off 1 point per problem, once, for a missing or wrong unit. If an early part is wrong but carried forward correctly, give full credit for the later parts. A bare correct number with no setup gets half. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### Part A

**1.** **Attenuation coefficient (4) · Outcome 4.1**

> At 6.0 MHz: 0.5 dB/cm/MHz × 6.0 MHz = 3.00 dB/cm **\[2\]**
>
> At 3.0 MHz: 0.5 × 3.0 = 1.50 dB/cm **\[2\]**

**2.** **One-way attenuation (4) · Outcome 4.1**

> Coefficient: 0.5 × 4.0 = 2.00 dB/cm **\[2\]**
>
> Total: 2.00 dB/cm × 9.0 cm = 18.0 dB **\[2\]**

**3.** **Decibels to fraction (4) · Outcome 4.2**

> 9 dB is three 3-dB steps, so halve three times: 1/2 × 1/2 × 1/2 = 1/8 = 0.125 **\[3\]**
>
> Lost: 1 − 0.125 = 0.875, or 87.5% **\[1\]**
>
> The log method gives 10^(−0.9) = 0.126. Full credit.

**4.** **Impedance (4) · Outcome 4.3**

> *Z* = *ρc* = (1060 kg/m³)(1570 m/s) = 1.66 × 10⁶ Rayl **\[3\]**
>
> = 1.66 MRayl **\[1\]**

**5.** **Review: wavelength (4) · Week 2**

> *λ* = *c* / *f* = (1.54 mm/µs) / 5.0 MHz = 0.308 mm **\[3\]**
>
> Doubling the frequency halves the wavelength (to 0.154 mm). **\[1\]**

##### Part B

**6.** **Liver lesion (8) · Outcomes 4.1, 4.2**

> \(a\) 0.5 × 3.5 × 8.0 = 14.0 dB **\[2\]**
>
> \(b\) Sound goes down and back: 2 × 14.0 = 28.0 dB **\[2\]**
>
> \(c\) 10^(−28.0/10) = 10^(−2.8) = 1.58 × 10⁻³, about 1/630 **\[2\]**
>
> \(d\) New round trip: 0.5 × 5.0 × 16.0 = 40.0 dB. That is 12.0 dB more, so 10^(1.2) = 15.8 times weaker **\[2\]**
>
> Common slip in (c): using the one-way 14 dB (0.0398). Give 1 of 2.

**7.** **Reflection (8) · Outcomes 4.3, 4.4**

> \(a\) *I*_(r) / *I*_(i) = ((*Z*₂ − *Z*₁) / (*Z*₂ + *Z*₁))² = ((1.70 − 1.38) / (1.70 + 1.38))² = 0.0108, or 1.08% **\[3\]**
>
> \(b\) ((1.63 − 0.0004) / (1.63 + 0.0004))² = 0.999, or 99.9% **\[3\]**
>
> \(c\) Air under the probe reflects nearly all of the sound before it enters the patient, so that part of the image drops out. Gel removes the air. **\[2\]**

**8.** **Half-value layer (8) · Outcome 4.2**

> \(a\) Half the intensity is a 3 dB loss. Coefficient 1.25 dB/cm: 3 dB / (1.25 dB/cm) = 2.40 cm **\[2\]**
>
> \(b\) Coefficient 3.75 dB/cm: 3 / 3.75 = 0.800 cm **\[2\]**
>
> \(c\) 2.5 MHz: 12/2.40 = 5.00 HVLs. 7.5 MHz: 12/0.800 = 15.0 HVLs **\[2\]**
>
> \(d\) The 2.5 MHz probe. It loses 15 dB going down where the 7.5 MHz probe loses 45 dB, too much to get a usable echo back. **\[2\]**

##### Part C

**9.** **Shadowing and enhancement (3) · Outcome 4.4**

> The stone reflects and absorbs most of the beam, so little sound reaches the tissue behind it: shadow. **\[1\]**
>
> Bile attenuates less than the tissue on either side, so the beam behind it is stronger: enhancement. **\[1\]**
>
> Says that the machine assumes the same attenuation everywhere, or compares with neighboring tissue at the same depth. **\[1\]**

**10.** **“Turn the frequency up” (3) · Outcomes 4.1, 4.4**

> Bad advice when the target is deep. **\[1\]**
>
> Attenuation in dB rises in proportion to frequency and to path length. **\[1\]**
>
> The echo from depth becomes too weak to display; detail is no use without penetration. **\[1\]**

## DMS132\_HW4\_Su26.docx

[Open the file](inputs/DMS132_HW4_Su26.docx) · Word document, 38 KB

Sycamore Canyon College of Medical Imaging

#### DMS 132 Homework 4: Attenuation, Impedance and Reflection

Summer 2026 · Out Thursday, June 11 · **Due Thursday, June 18, start of class** · 50 points · Reader Chapter 4

Name \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Section ☐ 01 (day) ☐ 02 (evening)

| **Use unless a problem says otherwise:** speed of sound in soft tissue 1540 m/s (1.54 mm/µs); soft-tissue attenuation 0.5 dB/cm/MHz, one way. Show the setup with units. Give answers to three significant figures. Work on your own paper and staple this sheet on top. |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### Part A. Basics (4 points each)

**1.** A probe is running at 6.0 MHz. What is the attenuation coefficient of soft tissue at this frequency, in dB/cm? What would it be at 3.0 MHz? *(4)*

**2.** A 4.0 MHz beam travels from the skin to a point 9.0 cm deep. Find the total one-way attenuation in dB. *(4)*

**3.** A beam loses 9 dB crossing a layer of tissue. What fraction of its intensity is left? What percentage has been lost? *(4)*

**4.** Liver has a density of 1060 kg/m³ and carries sound at 1570 m/s. Find its acoustic impedance in MRayl. *(4)*

**5.** **Review, Week 2.** Find the wavelength in soft tissue at 5.0 MHz, in mm. If the frequency is doubled, what happens to the wavelength? *(4)*

##### Part B. At the machine (8 points each)

**6.** You are imaging a liver lesion 8.0 cm below the probe face at 3.5 MHz.

> \(a\) Find the attenuation on the way down, in dB. *(2)*
>
> \(b\) Find the round-trip attenuation, in dB. *(2)*
>
> \(c\) From attenuation alone, what fraction of the transmitted intensity is left when the echo gets back? *(2)*
>
> \(d\) You switch to 5.0 MHz and change nothing else. How many times weaker is the echo than before? *(2)*

**7.** Use these impedances: fat 1.38 MRayl, muscle 1.70 MRayl, soft tissue 1.63 MRayl, air 0.0004 MRayl. Assume normal incidence.

> \(a\) What percentage of the intensity is reflected at a fat–muscle boundary? *(3)*
>
> \(b\) What percentage is reflected at a soft tissue–air boundary? *(3)*
>
> \(c\) Use your answers to say what goes wrong when there is a dry patch under the probe. *(2)*

**8.** Half-value layer (HVL) is the thickness of tissue that cuts the intensity in half.

> \(a\) Find the HVL of soft tissue at 2.5 MHz, in cm. *(2)*
>
> \(b\) Find the HVL at 7.5 MHz, in cm. *(2)*
>
> \(c\) An aorta lies 12 cm deep. How many HVLs does a 2.5 MHz beam cross on the way down? How many does a 7.5 MHz beam cross? *(2)*
>
> \(d\) Which of the two probes would you pick up for this aorta, and why? *(2)*

##### Part C. Explain it (3 points each)

Two to four sentences each. Use the vocabulary from the chapter.

**9.** A gallstone has a dark band behind it on the screen. The fluid-filled gallbladder next to it has a bright band behind it. Explain both. *(3)*

**10.** A classmate says, “Turn the frequency up, you always get a better picture.” When is that bad advice? Give the reason in terms of attenuation. *(3)*

## DMS132\_HW5\_Su25.pdf

[Open the file](inputs/DMS132_HW5_Su25.pdf) · PDF, 44 KB

```
Sycamore Canyon College of Medical Imaging
DMS 132 Homework 5: Pulsed Ultrasound
Summer 2025 · Due Thursday, June 26, start of class · 50 points · Reader Chapter 5
Name ______________________________     Section  
 01 (day)   
 02 (evening)
☐
☐
Use unless a problem says otherwise: speed of sound in soft tissue 1540 m/s (1.54 mm/µs); soft-tissue attenuation 0.5 
dB/cm/MHz, one way. Show the setup with units. Give answers to three significant figures. Work on your own paper and 
staple this sheet on top.
Part A. Basics (4 points each)
1.
A 4 MHz transducer sends out pulses that are 2 cycles long. Find the period and the pulse duration. (4)
2.
Find the spatial pulse length of a 5 MHz pulse with 3 cycles in soft tissue. (4)
3.
A machine has a PRF of 5 kHz. What is the PRP, in µs? (4)
4.
An echo comes back 65 µs after the pulse goes out. How deep is the reflector? (4)
5.
Review, Week 4. A 5 MHz beam travels 6 cm through soft tissue. Find the one-way attenuation. (4)
Part B. At the machine (8 points each)
6.
A sonographer sets the imaging depth to 10 cm.
(a)
How long does each pulse have to wait for its last echo? (3)
(b)
Find the highest PRF that can be used. (3)
(c)
The depth is cut to 5 cm. What happens to the highest PRF? (2)
7.
A 2 MHz transducer sends 4-cycle pulses at a PRF of 4 kHz.
(a)
Find the pulse duration. (2)
(b)
Find the PRP. (2)
(c)
Find the duty factor, as a percentage. (2)
(d)
What percentage of the time is the machine listening? (2)
8.
Compare a 3 MHz transducer and a 9 MHz transducer. Both send 3-cycle pulses.
(a)
Find the axial resolution of each. (4)
(b)
Two reflectors are 0.5 mm apart along the beam. Which transducer shows them as two? (2)
(c)
Why not use 9 MHz for everything? (2)
Part C. Explain it (3 points each)
9.
What is range ambiguity? What does it do to the image? (3)
10. Why does a transducer have backing material? What does it do to the pulse? (3)
DMS 132 · HW5 · Summer 2025    Page 1
```

## DMS132\_Reader\_Ch05.pdf

[Open the file](inputs/DMS132_Reader_Ch05.pdf) · PDF, 258 KB

```
--- page 1 of 4 ---
Sycamore Canyon College of Medical Imaging
Chapter 5. Pulsed Ultrasound, the Range Equation and Axial Resolution
A beam that never stops can’t tell you how far away anything is. To make an image, the machine sends a 
very short pulse, goes quiet, and times the echoes. This chapter is about that cycle of talking and 
listening: how long the pulse lasts, how long the machine waits, and what each one does to the picture.
Outcomes 5.1–5.6 are listed in the front of the reader and in the syllabus.
5.1  The pulse
A pulse is a few cycles of sound. Two quantities give its size. Pulse duration (PD) is how long it lasts in 
time. Spatial pulse length (SPL) is how much space it takes up in the tissue.
Here n is the number of cycles in the pulse, T is the period, f is the frequency, and c is the speed of 
sound. With f in MHz, the period comes out in µs. With c = 1.54 mm/µs, the wavelength comes out in 
mm.
The number of cycles is set by the manufacturer through the transducer’s backing material (damping) 
and the electrical drive. Imaging pulses usually have 2 to 4 cycles. The operator doesn’t change n 
directly, but does pick the frequency and the preset.
Example 5.1. A 5.0 MHz pulse has 4 cycles. Find PD and SPL in soft tissue.
T = 1 / 5.0 MHz = 0.200 µs,  so  PD = 4 × 0.200 µs = 0.800 µs
λ = (1.54 mm/µs) / 5.0 MHz = 0.308 mm,  so  SPL = 4 × 0.308 mm = 1.23 mm
Figure 5.1. A pulse train. The listening time is not to scale: in a real scan it is hundreds of times longer than the pulse.
5.2  Pulse repetition
Pulse repetition period (PRP) is the time from the start of one pulse to the start of the next. It includes 
the pulse and the listening time. Pulse repetition frequency (PRF) is the number of pulses sent per 
second. Each is the reciprocal of the other.
DMS 132 Course Reader, 4th printing · Chapter 5    Page 1

--- page 2 of 4 ---
PRF has nothing to do with the frequency of the sound. A 5 MHz probe can run at a PRF of 4 kHz or 12 
kHz.
Example 5.2. A machine runs at a PRF of 8.0 kHz. Find the PRP.
PRP = 1000 / 8.0 kHz = 125 µs  (that is 0.125 ms)
Quantity
Set by
Can the operator change it?
Pulse duration, SPL
Frequency and number of cycles
Not directly; only by changing frequency, 
probe or preset
PRP, PRF
Depth setting
Yes, with the depth control
Duty factor
PD and PRP
Yes, through depth
Speed of sound
The tissue
No
5.3  The range equation
The machine finds depth from time. Sound goes down to the reflector and back, so the distance covered 
is twice the depth.
At 1540 m/s, every centimeter of depth costs 13 µs of go-return time. This is the 13 µs rule. (The 
unrounded figure is 12.99.) The factor of 2 is already inside it, so don’t divide by 2 again.
Example 5.3. An echo arrives 91 µs after the pulse. How deep is the reflector?
depth = 91 µs / (13 µs/cm) = 7.00 cm
5.4  How fast can it pulse?
The machine has to wait for the echo from the bottom of the image before it sends the next pulse. So 
the shortest PRP is the go-return time for the full imaging depth, and that sets the highest PRF.
Turn the depth up and the machine must wait longer, so the PRF comes down. Machines usually run a 
little under the limit.
If the PRF is too high for the tissue, an echo from a deep reflector arrives after the next pulse has left. 
The machine times it from the wrong pulse and draws it too shallow. This is range ambiguity.
Example 5.4. (a) Find the highest PRF for a 10 cm image. (b) A machine is pulsed at 10 kHz. Where 
does it draw a strong reflector that is really at 9.0 cm?
(a)  PRFmax = 77/10 = 7.70 kHz
(b)  PRP = 100 µs. The echo needs 13 × 9.0 = 117 µs, so it arrives 17 µs after the second pulse. The 
machine draws it at  17/13 = 1.31 cm.
DMS 132 Course Reader, 4th printing · Chapter 5    Page 2

--- page 3 of 4 ---
Figure 5.2. Range ambiguity in Example 5.4(b).
5.5  Duty factor
Duty factor (DF) is the fraction of the time the machine is actually sending sound.
Both times must be in the same unit. DF has no unit; it is often given as a percentage. For imaging it is 
well under 1%: the machine spends more than 99% of its time listening. For continuous wave, DF is 1 
(100%). When depth goes up, PRP goes up, PD stays the same, and the duty factor falls.
Example 5.5. Find the duty factor for the pulse in Example 5.1 at the PRP in Example 5.2.
DF = 0.800 µs / 125 µs = 0.00640,  or 0.640%. The machine is listening 99.4% of the time.
5.6  Axial resolution
Axial resolution is the smallest spacing along the beam at which two reflectors still show as two. If they 
are too close, the echo from the second runs into the tail of the echo from the first. The second echo 
travels the gap twice, so they separate once the gap is more than half the pulse length.
A smaller number is better resolution. You can get there two ways: a higher frequency (shorter 
wavelength) or fewer cycles (more damping). Axial resolution is the same at every depth, because the 
pulse length doesn’t change as it travels. Depth setting and PRF don’t affect it.
Figure 5.3. Echoes from two reflectors, one behind the other.
DMS 132 Course Reader, 4th printing · Chapter 5    Page 3

--- page 4 of 4 ---
Example 5.6. Find the axial resolution of the pulse in Example 5.1. What would it be with 2 cycles?
4 cycles:  1.232 mm / 2 = 0.616 mm          2 cycles:  (2 × 0.308 mm) / 2 = 0.308 mm
The price of higher frequency is attenuation (Chapter 4). Pick the highest frequency that still reaches the 
depth you need.
Summary
Quantity
Formula
Usual unit
Typical for imaging
Pulse duration
PD = n × T
µs
0.2–1.5 µs
Spatial pulse length
SPL = n × λ
mm
0.2–2 mm
PRP
13 µs/cm × depth (shortest)
µs
40–300 µs
PRF
1 / PRP; highest = 77 / depth (cm)
kHz
3–20 kHz
Duty factor
PD / PRP
none or %
0.2–1%
Axial resolution
SPL / 2
mm
0.1–1 mm
DMS 132 Course Reader, 4th printing · Chapter 5    Page 4
```

## DMS132\_Syllabus\_Su26.docx

[Open the file](inputs/DMS132_Syllabus_Su26.docx) · Word document, 40 KB

Sycamore Canyon College of Medical Imaging · Riverside, CA

#### DMS 132 Ultrasound Physics & Instrumentation I

Syllabus, Summer 2026 (May 18 – August 7, 12 weeks) · 4 units · Associate of Applied Science, Diagnostic Medical Sonography

|              | **Section 01 (day)**                   | **Section 02 (evening)**          |
|--------------|----------------------------------------|-----------------------------------|
| Instructor   | Victoria Robinson, Ph.D. (course lead) | George Banks, M.S.                |
| Meets        | Tue & Thu, 8:00–9:50 am, Room 112      | Tue & Thu, 6:00–7:50 pm, Room 112 |
| Office hours | Mon 10:00–11:30 am, Room 121           | Tue & Thu, 5:15–5:50 pm, Room 121 |
| Email        | vrobinson@sccmi.edu                    | gbanks@sccmi.edu                  |

**Grader and scan lab:** Dennis Zhou, RDMS, dzhou@sccmi.edu, Scan Lab (Room 114), Wed 1:00–5:00 pm. Homework for both sections is graded by the same person from the same key.

**Prerequisites:** MAT 105 Technical Algebra with a C or better. No calculus is used. Students should be able to rearrange a formula, use scientific notation and convert metric units. Common logarithms are taught in Week 3.

##### What the course is for

DMS 132 covers the physics behind the image: how sound travels in tissue, how a pulse is made and timed, and how those choices show up on the screen. It is the first of two physics courses and the groundwork for the ARDMS Sonography Principles & Instrumentation (SPI) exam.

##### Course materials

- *DMS 132 Course Reader*, 4th printing (Robinson). Sold at the front desk. Each chapter matches one week.

- Scientific calculator with a log key. Phones may not be used as calculators on quizzes or exams.

##### Grading

| **Component**       | **Weight** | **Notes**                                    |
|---------------------|------------|----------------------------------------------|
| Homework            | 20%        | 8 sets, 50 points each; lowest score dropped |
| Quizzes             | 15%        | Short, start of class, most Tuesdays         |
| Scan lab worksheets | 20%        | Done in Room 114; no make-up after one week  |
| Midterm             | 20%        | Tuesday, June 30; Weeks 1–6                  |
| Final exam          | 25%        | Thursday, August 6; cumulative               |

A 90–100 · B 80–89 · C 75–79 · below 75 does not meet the program’s progression standard.

##### Homework

- Sets are handed out in class on Thursday and are due on paper at the start of class the following Thursday. Both sections get the same set.

- Each set has ten problems worth 50 points. **Part A, Basics:** five problems, 4 points each. **Part B, At the machine:** three multi-step problems, 8 points each. **Part C, Explain it:** two short written answers, 3 points each.

- From HW3 on, Problem 5 is a review problem from an earlier week.

- Plan on about two hours. Work on your own paper and show the setup with units. A bare number earns no more than half credit.

- Give answers to three significant figures, in the unit asked for.

- Unless a problem says otherwise, use 1540 m/s (1.54 mm/µs) for soft tissue, 0.5 dB/cm/MHz for one-way soft-tissue attenuation, and the 13 µs rule.

- Late work loses 10% per day and is not accepted once the key is posted, which happens the Monday after the due date.

- You may work together. What you hand in must be your own writing.

##### Schedule

| **Week** | **Class dates** | **Topic (reader chapter)**                                   | **Homework out** | **Homework due** |
|----------|-----------------|--------------------------------------------------------------|------------------|------------------|
| 1        | May 19, 21      | Waves, units, metric prefixes (1)                            | HW1, May 21      |                  |
| 2        | May 26, 28      | Sound in tissue: speed, frequency, wavelength (2)            | HW2, May 28      | HW1, May 28      |
| 3        | June 2, 4       | Power, intensity, decibels (3)                               | HW3, June 4      | HW2, June 4      |
| 4        | June 9, 11      | Attenuation, impedance, reflection (4)                       | HW4, June 11     | HW3, June 11     |
| 5        | June 16, 18     | Pulsed ultrasound, range equation, axial resolution (5)      | HW5, June 18     | HW4, June 18     |
| 6        | June 23, 25     | Transducers and sound beams (6)                              | HW6, June 25     | HW5, June 25     |
| 7        | June 30, July 2 | **Midterm June 30**; lateral and elevational resolution (7)  |                  | HW6, July 2      |
| 8        | July 7, 9       | Arrays, steering, focusing (8)                               | HW7, July 9      |                  |
| 9        | July 14, 16     | Real-time imaging: frame rate, line density, persistence (9) |                  | HW7, July 16     |
| 10       | July 21, 23     | Doppler effect, aliasing (10)                                | HW8, July 23     |                  |
| 11       | July 28, 30     | Receiver functions, common artifacts (11)                    |                  | HW8, July 30     |
| 12       | August 4, 6     | Review; **Final exam August 6**                              |                  |                  |

College closed: Monday, May 25 (Memorial Day); Friday, June 19 (Juneteenth); Friday, July 3 (Independence Day observed).

##### Weekly outcomes, Weeks 4–6

The full list for all twelve weeks is in the front of the reader. Homework and exam problems are written to these outcomes.

| **No.** | **By the end of the week, the student can**                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------|
| 4.1     | find the attenuation coefficient for a given frequency, and the total attenuation over a one-way or round-trip path            |
| 4.2     | convert a decibel loss to the fraction of intensity remaining, and find the half-value layer                                   |
| 4.3     | calculate acoustic impedance and the intensity reflection coefficient at normal incidence                                      |
| 4.4     | explain shadowing, enhancement and the use of gel in terms of attenuation and reflection                                       |
| 5.1     | calculate pulse duration and spatial pulse length from the frequency and the number of cycles                                  |
| 5.2     | convert between pulse repetition period and pulse repetition frequency, and say which pulse quantities the operator can change |
| 5.3     | use the range equation to find reflector depth or go-return time                                                               |
| 5.4     | find the highest pulse repetition frequency for a given imaging depth, and explain range ambiguity                             |
| 5.5     | calculate duty factor and say what it means in transmit time and listening time                                                |
| 5.6     | calculate axial resolution and predict how frequency and number of cycles change it                                            |
| 6.1     | match the parts of a transducer to their jobs                                                                                  |
| 6.2     | find near-zone length and beam width for an unfocused disc transducer                                                          |

##### College policies

**Attendance.** Three unexcused absences trigger a meeting with the program director, Bonnie White. **Accommodations.** See Laura Berry in Student Services (Room 103) in the first two weeks, or as soon as a need comes up. **Academic honesty.** Copying a homework set or key, from any year, is treated the same as copying on an exam.

## ScanLab\_Presets\_2026-06-08.xlsx

[Open the file](inputs/ScanLab_Presets_2026-06-08.xlsx) · Excel workbook, 9 KB

**Sheet: B-mode presets**

| Scan Lab (Room 114): B-mode presets, as saved on the consoles |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Read off the consoles by D. Zhou, 6/8/2026. Single focal zone, single line per pulse, compound and harmonics off. PRF is what the machine runs, not the limit. |   |   |   |   |   |   |   |   |   |   |   |
| Bay | Preset | Exam | Probe | Transmit freq. (MHz) | Cycles per pulse | Depth (cm) | PRF (kHz) | Lines per frame | Frame rate (Hz) | Focus (cm) | Notes |
| 1 | ABD-GEN | Abdomen, general | C5-2 | 3.5 | 3 | 16 | 4.5 | 128 | 35 | 8 | Default for DMS 121 lab |
| 1 | ABD-DEEP | Abdomen, large habitus | C5-2 | 2.5 | 3 | 22 | 3.3 | 128 | 26 | 12 |   |
| 1 | RENAL | Kidney, native | C5-2 | 4 | 3 | 14 | 5.2 | 128 | 41 | 7 |   |
| 1 | OB-2T | OB, 2nd trimester | C5-2 | 3.5 | 2 | 18 | 4 | 128 | 31 | 10 | Fetal phantom only |
| 1 | CARD-ADULT | Adult echo, apical | P4-2 | 2.5 | 2 | 16 | 4.6 | 96 | 48 | 9 | P4-2 stays in the cart drawer |
| 1 | PHANTOM-C | QA phantom, curved | C5-2 | 3.5 | 3 | 12 | 6 | 128 | 47 | 6 | Do not edit |
| 2 | CAROTID | Carotid duplex, B-mode | L12-5 | 7.5 | 3 | 4 | 15 | 192 | 78 | 2 | Default for DMS 124 lab |
| 2 | THYROID | Thyroid | L12-5 | 10 | 2 | 4 | 16 | 192 | 83 | 2 |   |
| 2 | BREAST | Breast | L12-5 | 10 | 3 | 5 | 13 | 192 | 68 | 2.5 | Saved 5/27 after service visit |
| 2 | MSK-SUP | Tendon, superficial | L12-5 | 12 | 2 | 3 | 18 | 192 | 94 | 1.5 |   |
| 2 | VENOUS-LE | Leg veins, compression | L12-5 | 5 | 3 | 6 | 11 | 192 | 57 | 3 |   |
| 2 | ENDOVAG | Pelvis, endovaginal | EV9-4 | 6.5 | 3 | 8 | 8.5 | 160 | 53 | 4 | Probe cover log on wall |
| 2 | PHANTOM-L | QA phantom, linear | L12-5 | 7.5 | 3 | 6 | 11 | 192 | 57 | 3 | Do not edit |

**Sheet: Probes**

| Probes on hand |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Probe | Type | Band (MHz) | Bay | Asset tag | In service | Status |
| C5-2 | Curved array | 2–5 | 1 | SCL-0231 | 2023-08-14 | OK |
| P4-2 | Phased array | 2–4 | 1 | SCL-0232 | 2023-08-14 | OK |
| L12-5 | Linear array | 5–12 | 2 | SCL-0247 | 2024-01-22 | OK; lens checked 5/27/2026 |
| EV9-4 | Endocavity, curved | 4–9 | 2 | SCL-0248 | 2024-01-22 | OK |
| L7-4 | Linear array | 4–7 | – | SCL-0159 | 2017-09-05 | Retired 12/2025, dead elements; display case |

**Sheet: QA phantom log**

| Axial resolution, tissue-mimicking phantom |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Phantom SCL-0204: 1540 m/s, 0.5 dB/cm/MHz. Pin pairs stacked along the beam, spacing 4, 3, 2, 1, 0.5 and 0.25 mm. Logged: closest pair still seen as two. |   |   |   |   |   |   |   |
| Date | Preset | Probe | Freq. (MHz) | Cycles per pulse | Closest spacing seen (mm) | By | Notes |
| 2026-03-09 | PHANTOM-C | C5-2 | 3.5 | 3 | 1 | DZ |   |
| 2026-03-09 | ABD-DEEP | C5-2 | 2.5 | 3 | 1 | DZ |   |
| 2026-03-09 | PHANTOM-L | L12-5 | 7.5 | 3 | 0.5 | DZ |   |
| 2026-03-09 | THYROID | L12-5 | 10 | 2 | 0.25 | DZ |   |
| 2026-04-13 | PHANTOM-C | C5-2 | 3.5 | 3 | 1 | DZ |   |
| 2026-04-13 | ABD-DEEP | C5-2 | 2.5 | 3 | 1 | DZ |   |
| 2026-04-13 | PHANTOM-L | L12-5 | 7.5 | 3 | 0.5 | DZ |   |
| 2026-04-13 | THYROID | L12-5 | 10 | 2 | 0.25 | DZ |   |
| 2026-05-27 | PHANTOM-C | C5-2 | 3.5 | 3 | 1 | DZ |   |
| 2026-05-27 | ABD-DEEP | C5-2 | 2.5 | 3 | 1 | DZ |   |
| 2026-05-27 | PHANTOM-L | L12-5 | 7.5 | 3 | 0.5 | DZ | After service visit |
| 2026-05-27 | THYROID | L12-5 | 10 | 2 | 0.25 | DZ | After service visit |
| 2026-06-08 | PHANTOM-C | C5-2 | 3.5 | 3 | 1 | DZ |   |
| 2026-06-08 | ABD-DEEP | C5-2 | 2.5 | 3 | 1 | DZ |   |
| 2026-06-08 | PHANTOM-L | L12-5 | 7.5 | 3 | 0.5 | DZ |   |
| 2026-06-08 | THYROID | L12-5 | 10 | 2 | 0.25 | DZ |   |
