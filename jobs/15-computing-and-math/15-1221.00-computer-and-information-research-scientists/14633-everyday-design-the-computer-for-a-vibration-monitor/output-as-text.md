# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CVM-3\_design\_specification.docx

[Open the file](output/CVM-3_design_specification.docx) · Word document, 631 KB

For Causeway Vibration Services, Mobile, Alabama. Issue 1, 29 May 2026. Works from requirements revision B (11 May 2026) and AFE-4 sheets revision 2 (6 May 2026).

#### 1 The design in short

The CVM-3 computer is one 120 x 90 mm board built around an STM32U575 processor running at 80 MHz. A four-channel ADC, clocked by the same precision oscillator as the processor, takes 2,048 samples a second from the front-end board. Events go to a removable 8 GB card as ordinary 24-bit WAV files, interval records go there as CSV, and both go to your server over LTE-M. On paper it meets everything in revision B, with one part still to be added to the stock list and one capacitor height to confirm. The tightest results are board cost and a month in which every file packs badly.

Table 1. Results against the requirements

| **Req.** | **What**                                           | **Limit**           | **Result**                                               |
|----------|----------------------------------------------------|---------------------|----------------------------------------------------------|
| E2       | Days on one battery, busiest 30 days in the log    | 50.4 (42 plus 20 %) | 56.9                                                     |
| S4       | Cellular data in the busiest 30 days               | 400 MB              | 319 MB; 388 MB if every file packs as badly as the worst |
| G4       | Parts for one board at 100 boards                  | \$125.00            | \$122.24                                                 |
| G2       | Processor busy in the worst second                 | 50 %                | 38 %                                                     |
| G1       | Flash and RAM free at first release                | 30 % each           | 50 % and 50 %                                            |
| K3       | Card space for the busiest 90 days                 | 7,600 MB usable     | 1,529 MB                                                 |
| P4       | Ground passes alarm level to beacon contact closed | 100 ms              | 41 ms                                                    |
| M4       | Worst error against UTC between fixes              | 5 ms                | 3.8 ms                                                   |
| E5       | Battery on to measuring                            | 20 s                | 6 s                                                      |

The cost includes the two antenna pigtails and \$0.30 for the part not on the list. The arithmetic is in CVM-3_design_workbook.xlsx. The busiest stretch is unit 2-07 at the Terminal dock job: 2,067 events from 27 May to 25 June 2025, and 5,473 from 28 April to 26 July.

##### Contents

> 1 The design in short 1
>
> 2 How it fits together 2
>
> 3 Power 4
>
> 4 What connects to what 5
>
> 5 Sampling and the clock 7
>
> 6 Memory layout 7
>
> 7 Tasks, timing and priorities 8
>
> 8 Measuring, events and self-test 9
>
> 9 What is stored, and in what format 11
>
> 10 Starting, and a pulled battery 13
>
> 11 Sending 14
>
> 12 Software updates 15
>
> 13 Display, keys and settings 16
>
> 14 Requirements, and how to check each one 16

##### To settle before the schematic is released

The first three could change the board or the software. None of them stops work on June 8.

Table 2. Open points

| **No.** | **Point**                                                                                                                                                                                                  | **Who**                                      | **Until it is settled**                                                                                                                           |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | **The server must unpack the waveforms.** Unpacked, the busiest month is 557 MB, well over the 400 MB plan. I was not given the server's upload interface, so section 11 says what the unit needs from it. | Wei, with whoever runs the server, by June 8 | Wei builds to section 11                                                                                                                          |
| 2       | **Height of C1 and C2.** Marvin's list gives no height for the 2,200 uF capacitor. Cans of this size and voltage are often about 16.5 mm tall, and your limit is 14 mm.                                    | Marvin, then Steven                          | If it is too tall, fit lower cans adding up to at least 4,000 uF at 25 V. They would be a part off the list                                       |
| 3       | **One part is not on the stock list.** The processor's own switching supply needs a 2.2 uH inductor (L3).                                                                                                  | Marvin, by July 17                           | \$0.30 is allowed. If he cannot stock it, run the processor on its internal linear supply: battery life is then about 53 days, which still passes |
| 4       | Self-test limits for natural frequency and damping.                                                                                                                                                        | Liam                                         | The settings exist. No limits are invented here                                                                                                   |
| 5       | GNSS time to a good fix, from a kept position. 60 s is assumed. Liam measured current, not time.                                                                                                           | Liam, on the eval board                      | At 3 minutes a fix the battery still lasts 53 days                                                                                                |
| 6       | Data sheet checks listed in section 4.                                                                                                                                                                     | Steven                                       | Part of the schematic review                                                                                                                      |

#### 2 How it fits together

(picture: Block diagram of the CVM-3 computer board and what connects to it)

Figure 1. Block diagram

Geophone and microphone signals come in through J1 to the ADC. The processor's DMA collects the samples while the core sleeps. Every 64 samples (31.25 ms) the core wakes, works out peaks, compares with the trigger and alarm levels, and sleeps again. Writing to the card, refreshing the display and talking to the server all happen at lower priority, behind a four-second buffer, so none of them can make a gap.

##### Parts chosen, and why

All come from the 4 May stock list except L3. All stocked parts have no extra lead time, have enough on the shelf for 60 boards, and cover -10 to +65 C. The full list with costs is in the workbook.

Table 3. Main parts

| **Job**              | **Part**                         | **Why this one**                                                                                                                      | **What was turned down**                                                                                                                |
|----------------------|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| Processor            | U1 STM32U575VIT6Q, 80 MHz        | 2 MB flash in two banks, so one copy of the application can be written while the other runs. 786 KB RAM. Lowest current Liam measured | See Table 4                                                                                                                             |
| ADC                  | U2 ADS131M04                     | Four channels at the same instant, takes signals centered on 0 V, 4.6 mA                                                              | AD7768-4: 24 mA, \$27.90, 10 weeks. ADS1256 and MCP3564: one channel at a time, so M1 fails                                             |
| Clock                | Y1 TCXO 8.388608 MHz, 1.0 ppm    | Divides to exactly 2,048. Holds UTC for 40 minutes without sky                                                                        | 8.192 MHz gives 2,000 samples a second. The 2.5 ppm part would need a fix every 15 minutes and twice the GNSS current to save \$1.70    |
| Card                 | M1 8 GB industrial microSD in J7 | Comes out and reads in a laptop. Good from -40 to +85 C                                                                               | Consumer card: 0 C at the cold end. eMMC: soldered down, 8 weeks. NAND: a laptop cannot read it                                         |
| Settings and journal | U3 FRAM 8 KB                     | Writes at once with no wear, so the card's file table can be repaired after a pulled battery                                          | 256 KB FRAM: \$4.10 more for room we do not need                                                                                        |
| Modem                | U4 BG95-M1                       | LTE-M, already approved, 0.005 mA asleep                                                                                              | EG91 Cat 1: not LTE-M, \$27.50, 6 weeks                                                                                                 |
| GNSS                 | U5 MAX-M10S                      | Pulse each second for UTC, quick restart from its backup pin                                                                          | NEO-M8T: \$48, 12 weeks                                                                                                                 |
| Supplies             | U6, U7 TPS62933                  | Two of one part. Works down to 3.8 V, which the pulled-battery reserve needs. Suits the stocked 4.7 uH inductor                       | LM2596S: 0.60 efficient, battery fails. TPS62177: 0.88, but 0.5 A is right at the modem's peak. AMS1117: would burn most of the battery |
| Display              | DS1 LS013B7DH03                  | Sunlight readable, always on at 0.02 mA                                                                                               | OLED: 12 mA, battery falls to 36 days. Character LCD: needs 5 V                                                                         |
| Beacon               | K1 TLP172AM                      | Closed in 5 ms, either polarity, 60 V and 0.5 A against 12 V and 0.2 A                                                                | G5V-1 relay: needs a 5 V supply                                                                                                         |

Table 4. The same design on each processor

| **Processor and clock** | **Flash free** | **RAM free** | **Busy, worst second** | **Battery, days** | **Result**                                                         |
|-------------------------|----------------|--------------|------------------------|-------------------|--------------------------------------------------------------------|
| STM32U575 80 MHz        | 50 %           | 50 %         | 38 %                   | 57                | **Chosen**                                                         |
| STM32U575 48 MHz        | 50 %           | 50 %         | 63 %                   | 58                | Over half busy while a connection opens                            |
| STM32U575 160 MHz       | 50 %           | 50 %         | 19 %                   | 55                | Works, but spends battery on speed we do not need                  |
| STM32L4R5 80 MHz        | 50 %           | 38 %         | 43 %                   | 51                | 96 on the shelf covers the first build, then 14 weeks. \$3.45 more |
| STM32L476 80 MHz        | none           | none         | 43 %                   | 52                | Flash and RAM too small                                            |
| STM32F407 84 MHz        | none           | none         | 41 %                   | 34                | Flash, RAM and battery                                             |
| STM32H743 200 MHz       | 50 %           | 61 %         | 9 %                    | 25                | Battery                                                            |

No coin cell is fitted. The stocked one is rated to 60 C and the box reaches 65 C. The GNSS backup pin and the calendar clock run from +3V3 instead, so a battery change costs one slow first fix and nothing else.

#### 3 Power

(picture: Power tree from battery through protection to two converters)

Figure 2. Power, from battery to supplies

- **Order matters.** Fuse first, then Q1, then the surge clamp D1. D1 conducts when reversed, so ahead of Q1 it would blow the fuse whenever the clips go on backwards.

- **Two converters.** The modem draws bursts of up to 0.5 A. On its own converter those bursts stay off the supply that feeds the geophone amplifiers.

- **+3V3A** is +3V3 through 4.7 ohm into C3 (100 uF). At 13.1 mA the drop is 62 mV, which keeps it inside 3.3 V +/-5 %. The filter corner is about 340 Hz, and converter ripple sits far above that. Check for less than 2 mV rms at J1 pins 11 and 12.

- **Reservoir.** C1 and C2 sit across the protected battery line through one 10 ohm, 1 W, pulse-rated 2512 resistor. It holds the surge to 1.5 A when the clips go on and saves the fuse when the loose clips touch. Place 2 x 10 uF ceramic at each converter input, on the battery side of the resistor.

- **Battery pulled.** U9 runs from +3V3 and watches the protected battery line through a divider, set to trip at 9.5 V falling.

- **Card and GNSS** each have a load switch (U10, U11), so the software can restart a stuck card and turn the receiver off. GNSS backup stays on +3V3.

- **USB does not power the board.** Its 5 V is only sensed.

Table 5. Where the battery goes, busiest 30 days

| **Load**        | **Average mA at 3.3 V** | **Share** | **Note**                                                |
|-----------------|-------------------------|-----------|---------------------------------------------------------|
| AFE-4 front end | 8.50                    | 41 %      | Always on                                               |
| ADC and TCXO    | 6.20                    | 30 %      | Always on                                               |
| Processor       | 1.49                    | 7 %       | Busy 6 % of the time, asleep with DMA running otherwise |
| Modem           | 2.33                    | 11 %      | 75 connections a day, asleep between                    |
| Card            | 1.08                    | 5 %       | Charged as writing for the whole of every event         |
| GNSS            | 0.86                    | 4 %       | 60 s every 30 minutes                                   |
| Everything else | 0.10                    | 0 %       |                                                         |
| **Total**       | **20.57**               |           | 6.59 mA at 12 V; 9 Ah usable gives **56.9 days**        |

Two thirds of the drain is the front end and ADC, which cannot be turned off. The rest depends on keeping the GNSS and modem asleep. Leaving the GNSS on gives 26 days, and leaving the modem reachable gives 31.

#### 4 What connects to what

Steven chooses the pins. The processor side below names the peripheral each signal needs. About 60 pins are used, so check early that SDMMC, the three SPI ports, and the clock and capture inputs fit together in the 100-pin package with the switching supply. All levels are 3.3 V unless noted.

Table 6. Front-end connector J1

| **Pin** | **Name**         | **Goes to**                                                                                                     |
|---------|------------------|-----------------------------------------------------------------------------------------------------------------|
| 1 to 8  | L, T, V, M pairs | U2 channels 0, 1, 2, 3 in that order, + to +. 100 ohm in each leg and 47 nF across each pair at the ADC. Gain 1 |
| 9, 10   | AGND             | U2 analog ground and the return of C3. **Do not join it to GND on this board**; AFE-4 does that                 |
| 11, 12  | +3V3A            | +3V3A, also the ADC analog supply                                                                               |
| 13      | GND              | Board ground                                                                                                    |
| 14      | SHDN             | Processor output. Low to run. AFE-4 pulls it low, so the front end is on during a restart                       |
| 15      | CAL              | Processor output with 100 k pull-down, so a restart cannot leave the coils driven                               |
| 16      | PRES             | Processor input with pull-up. Low means AFE-4 is there                                                          |

Table 7. On the board

| **From**      | **To** | **Signals**                                                                | **Processor needs**                                     | **At reset**             |
|---------------|--------|----------------------------------------------------------------------------|---------------------------------------------------------|--------------------------|
| Y1            | U2, U1 | 8.388608 MHz to CLKIN and to OSC_IN, 33 ohm in each branch                 | HSE in bypass                                           | Running                  |
| U2 ADC        | U1     | SCLK, DIN, DOUT, CS, DRDY, SYNC/RESET                                      | SPI1 with DMA, 5 MHz. DRDY also to a TIM2 capture input | CS high, RESET low       |
| U3 FRAM       | U1     | SCK, SI, SO, CS                                                            | SPI2, 10 MHz                                            | CS high by pull-up       |
| DS1 (J6)      | U1     | SCLK, SI, SCS, EXTCOMIN, DISP                                              | SPI3, 1 MHz. EXTCOMIN from a timer, 1 Hz                | DISP low                 |
| J7 card       | U1     | CLK, CMD, D0 to D3, card detect. Pull-ups to the switched supply           | SDMMC1, 4 bit, 20 MHz                                   | Card off                 |
| U10, U11      | U1     | One enable each                                                            | GPIO                                                    | Low by pull-down         |
| U12, U4 modem | U1     | TXD, RXD, RTS, CTS through U12; U12 low side from the modem's 1.8 V output | USART with flow control, 460,800 baud                   | U7 off                   |
| U4 modem      | U1     | PWRKEY and RESET, open drain, no pull-up (the modem side is 1.8 V)         | GPIO, open drain                                        | Released                 |
| U4 modem      | U1     | 1.8 V output, to tell awake from asleep. Too low for a logic input         | ADC channel                                             | \-                       |
| U7            | U1     | Modem converter enable                                                     | GPIO                                                    | Low by pull-down         |
| U5 GNSS       | U1     | TXD, RXD, PPS. V_BCKP to +3V3                                              | UART, 38,400 baud. PPS to a TIM2 capture input          | Off                      |
| U13           | U1     | SDA, SCL, 4.7 k pull-ups                                                   | I2C                                                     | \-                       |
| K1            | U1     | LED at 5 mA                                                                | GPIO                                                    | Low: contact open        |
| U9            | U1     | Battery pulled, 10 k pull-up                                               | Interrupt, highest priority                             | High when good           |
| Divider       | U1     | Battery volts: 1 M over 220 k, 100 nF                                      | ADC channel                                             | \-                       |
| U8            | U1     | RESET through 1 k to NRST, because the processor also drives that pin      | NRST                                                    | Holds reset below 3.08 V |
| Y2            | U1     | 32.768 kHz                                                                 | LSE, calendar clock                                     | \-                       |
| J11           | U1     | SWDIO, SWCLK, SWO, NRST, +3V3. Put a debug UART on test pads               | SWD                                                     | \-                       |

Table 8. Panel and antennas

| **Connector**       | **Pins**                  | **Notes**                                                                                                 |
|---------------------|---------------------------|-----------------------------------------------------------------------------------------------------------|
| J2 battery, B2P-VH  | 1 = +, 2 = -              | To F1, then Q1                                                                                            |
| J3 beacon, B2B-XH-A | 1, 2 = K1 output          | Either way round. No connection to board ground                                                           |
| J4 keys, B5B-XH-A   | 1 to 4 = keys, 5 = common | Common to ground. Inputs with pull-ups, through D4. Assumed order; check the panel harness                |
| J5 USB-C            | D+, D-, VBUS, CC1, CC2    | Device only: 5.1 k to ground on each CC pin. D2 at the connector. VBUS through a divider to a sense input |
| J8 SIM              | VDD, RST, CLK, DATA       | To U4, through D3 at the socket                                                                           |
| J9 LTE, J10 GNSS    | U.FL                      | 50 ohm traces. J10 carries 3.3 V from the switched GNSS supply through a ferrite for the active antenna   |

##### Placement

(picture: Suggested placement of parts on the 120 by 90 mm board)

Figure 3. Suggested placement, seen from the lid side

Connectors are where sheet 2 puts them. The ADC sits against J1, with the modem and converters at the far side. U13 is in the corner away from anything warm. The modem antenna trace runs up the right-hand edge to J9.

##### Checks against the data sheets

I worked from the stock list and bench notes, not the manufacturers' data sheets. Please confirm these as you draw:

- DS1 is listed as a 3 V display. Confirm it takes a 3.3 V supply at the top of the converter's tolerance.

- Q1 gate to source rating with 15 V on the clips. Add a clamp if it is below 20 V.

- F1 melting figure against 0.05 A2s each time the clips go on. Aim for at least five times that.

- U7 and U6 inductor and output capacitor values at 3.3 V out.

- U9 divider with 1 % resistors: trip between 9.2 and 9.8 V.

#### 5 Sampling and the clock

- **Rate.** 8,388,608 Hz / (2 x 2,048) = 2,048 samples a second. The ADC runs in high-resolution mode, gain 1, oversampling 2,048.

- **Processor clock.** The same oscillator feeds the processor PLL: x 19, / 2 = 79.69 MHz (M = 1, N = 19, R = 2). One sample is then exactly 38,912 timer counts. The sample count and the timer never drift apart. USB runs from the internal 48 MHz oscillator, trimmed by the USB host.

- **Scale.** 1.000 V is 6,990,507 counts, which is 10.24 in/s or 500 Pa. One count is 0.0000015 in/s. The input has 20 % of headroom above full scale.

- **Response.** The ADC filter droops 1.8 % at 125 Hz and 7.1 % (0.64 dB) at 250 Hz. The 15-tap filter puts that back before peaks are worked out. Stored waveforms are raw, and the filter coefficients go in each file header.

- **Aliases.** The AFE-4 filter and ADC filter together take anything that could fold into 2 to 250 Hz down by at least 64 dB.

##### Keeping UTC

1\. Every 30 minutes the CLOCK task switches the GNSS on, waits until it reports UTC valid, then captures 5 to 10 PPS pulses on TIM2.

2\. A straight-line fit gives the sample number at a UTC second and the true sample rate. Both are kept in RAM and FRAM.

3\. A sample's time is UTC at that point plus samples since, divided by the measured rate, less the fixed delays: 0.25 ms in AFE-4, assumed, and 0.73 ms in the ADC.

4\. The receiver goes off. If there is no fix within 2 minutes it goes off anyway and tries again every 5 minutes.

The error estimate is 0.2 ms plus 2 ppm of the time since the last fix. Two ppm covers the oscillator going from one end of its range to the other. At 30 minutes that is 3.8 ms. After 40 minutes it passes 5 ms and every record is marked until the next fix. The samples themselves are never stretched or dropped to suit the clock.

After a battery change the unit measures at once and stamps records from modem network time or not at all, marked "clock not set". When the first fix comes, the unit works out the true start time of any record since power-on and writes it in the header.

#### 6 Memory layout

Table 9. Flash, 2 MB in two banks, 8 KB pages

| **Address** | **Size** | **What**                       | **Notes**                                                |
|-------------|----------|--------------------------------|----------------------------------------------------------|
| 0x0800 0000 | 64 KB    | Boot loader, bank 1            | 48 KB today. Write-protected, never updated in the field |
| 0x0801 0000 | 960 KB   | Application copy A, bank 1     | About 484 KB at first release                            |
| 0x0810 0000 | 64 KB    | Factory page and spare, bank 2 | Serial number, unit key. Write-protected after test      |
| 0x0811 0000 | 960 KB   | Application copy B, bank 2     | Same size as A                                           |

Each release is built twice, once linked for each address, because the code runs where it sits. I chose this over the processor's bank-swap option so the boot loader exists once and never moves.

Table 10. RAM, 786 KB

| **Address**       | **Size** | **What goes there**                                                                                                     |
|-------------------|----------|-------------------------------------------------------------------------------------------------------------------------|
| 0x2000 0000 SRAM1 | 192 KB   | Stacks and static data (129 KB today, 148 KB allowed), ADC receive buffer 4.5 KB, spectrum work and window 16 KB        |
| 0x2003 0000 SRAM2 | 64 KB    | Interval records waiting for a card, 30 KB. 34 KB free                                                                  |
| 0x2004 0000 SRAM3 | 512 KB   | Sample ring 96 KB, filtered history 32 KB, card staging 24 KB, upload 24 KB, USB 16 KB, display image 2 KB. 318 KB free |
| 0x2800 0000 SRAM4 | 16 KB    | Crash record and beacon state, 2 KB, not cleared by a restart                                                           |

The **sample ring** holds 4.0 s of raw frames. One second is the lead-in. After allowing for one block and one half-second chunk, 2.5 s is left to wait for the card. The longest busy time is 0.25 s. No buffer comes from a heap: everything is fixed when the software is built.

Table 11. FRAM, 8 KB

| **Start** | **Bytes** | **What**                                                                          |
|-----------|-----------|-----------------------------------------------------------------------------------|
| 0x0000    | 256       | Boot record, 2 copies x 128. Which copy runs, trial count                         |
| 0x0100    | 2,048     | Settings, 2 copies x 1,024. Current and previous                                  |
| 0x0900    | 2,304     | Card journal, 4 sectors plus addresses. File-table changes are written here first |
| 0x1200    | 256       | Open record state, 2 x 128. File start sector, sectors written                    |
| 0x1300    | 256       | Upload position, 2 x 128. Oldest file not yet acknowledged                        |
| 0x1400    | 256       | Running minute, 2 x 128. Peaks so far, saved every second                         |
| 0x1500    | 256       | Clock state, 2 x 128. Last fix, measured rate                                     |
| 0x1600    | 2,560     | Health log, 40 x 64. Restarts, faults                                             |

Every item kept in two copies carries a sequence number and CRC-32. The older copy is overwritten, and the newest good one is read.

*Assumed:* the application grows 15 % between Liam's test builds and first release. With both copies counted, 50 % of the flash is still free.

#### 7 Tasks, timing and priorities

A preemptive RTOS. Higher number runs first. Times are at 79.69 MHz from Liam's counts plus 3 %. "Finish bound" is the latest the task can finish with everything above it running.

Table 12. Tasks

| **Task** | **Prio.** | **What it does**                                           | **Runs**              | **Time, ms** | **Finish bound, ms** | **Deadline, ms** | **Stack, KB** |
|----------|-----------|------------------------------------------------------------|-----------------------|--------------|----------------------|------------------|---------------|
| POWER    | 8         | Battery pulled: shed loads, save state                     | on interrupt          | 0.05         | 0.3                  | 1                | 1             |
| SIGNAL   | 7         | Unpack, filter, peaks, vector sum, trigger, alarm, beacon  | 31.25 ms              | 0.41         | 0.7                  | 31.25            | 3             |
| RECORD   | 6         | Owns the card: event data, files, journal                  | 0.5 s in an event     | 1.35         | 8.6                  | 500              | 4             |
| SPECTRUM | 5         | Four 2,048-point spectra                                   | 0.5 s                 | 7.81         | 17.7                 | 500              | 2             |
| CLOCK    | 4         | GNSS, PPS fit, time stamps                                 | 1 s while GNSS is on  | 1.29         | 26.8                 | 500              | 2             |
| USB      | 3         | Serves a connected laptop                                  | on request            | 0.74         | 25.8                 | 100              | 3             |
| HOUSE    | 3         | Interval record, battery, temperature, self-test, watchdog | 1 s; record each 60 s | 0.90         | 86.6                 | 900              | 4             |
| DISPLAY  | 2         | Screen and keys                                            | 0.5 s or key          | 2.21         | 56.7                 | 500              | 3             |
| NETWORK  | 1         | Modem, TLS, packing, upload, updates                       | on event, 4 h         | 235          | 673                  | 5,000            | 16            |

Stack sizes are starting values inside the 129 KB; check them with the RTOS high-water marks.

- **Opening a secure connection** is 228 ms of solid processor time that does not yield. It has the lowest priority, so every other task cuts in on it. Never give NETWORK a higher priority or wrap its work in a lock that SIGNAL needs.

- **Worst second.** An event, a connection opening, sending at 30 KB/s and a laptop copying over USB together take 38 % of the second. Without the opening it is 15 %.

- **Interrupts,** highest first: battery pulled; PPS and DRDY capture; ADC DMA block done; card; modem and GNSS UART; USB. Keep each one under 20 us and the longest lock-out under 0.2 ms.

- **Only RECORD touches the card.** USB and NETWORK ask it through a queue, at most 16 KB at a time. Event writes go to the head of the queue.

*Assumed:* 2,000,000 cycles a second for everything Liam did not time, and 1 MB/s for a USB copy. Both are in the figure above.

##### Beacon timing

Worst case from ground to contact: 1.0 ms in the two analog filters, 31.25 ms for the block to fill, 3.4 ms in the droop filter, 0.6 ms to run the task and 5 ms for the photorelay to close. That is **41 ms** against 100. SIGNAL drives the output itself, with no message to another task in between.

##### Watchdog

The independent watchdog is set to 2 s. HOUSE feeds it only if each task has reported in time: SIGNAL within 0.2 s, RECORD within 1.5 s, NETWORK within 10 minutes, the rest within 5 s. If SIGNAL stops, the unit restarts and is measuring again in about 6 s. If only the modem is stuck, NETWORK power-cycles it and nothing else restarts. A card that stays busy for 1 s has its power switched off and on.

#### 8 Measuring, events and self-test

##### Signal path, each block of 64 samples

1\. Copy raw 24-bit frames to the sample ring, 12 bytes a frame: L, T, V, M, low byte first. Check the ADC's CRC and that the frame count has no jump.

2\. High-pass at 1.0 Hz, two float biquads (fourth-order Butterworth). This removes offset and costs 0.2 % at 2 Hz. Subtract the first average at start-up so it settles faster.

3\. Droop correction, 15 taps. Write the result to the filtered history.

4\. For each channel: running peak, and the frequency from the zero crossings on either side of it. For L, T and V: vector sum at every sample.

5\. Compare L, T and V with the trigger and alarm levels, sample by sample.

The spectrum uses the last 2,048 filtered samples of each channel, with a Hann window, every half second. Lines are 1 Hz apart. Report amplitude as peak in/s or Pa, corrected for the window, and skip lines below 2 Hz.

##### Event records

(picture: An event record starts one second before the first crossing and ends three seconds after the last)

Figure 4. What an event record holds

- The record starts 2,048 frames before the first crossing. It ends 6,144 frames after the last one. A new crossing inside those 3 s extends it.

- At 122,880 frames (60 s) it closes and the next part starts with the very next frame, same event number, part number one higher, no second lead-in.

- A crossing just after a record closes starts a new event with its own full lead-in, so the two records may share samples.

- RECORD writes 12 KB (half a second) at a time from the ring.

##### Beacon

The contact closes when any one of L, T or V passes the alarm level. Each new crossing starts the hold time again. After a watchdog restart the remaining hold time is read from SRAM4 and the contact closes again.

*Assumed:* "the ground passing the alarm level" means any single axis, as for the trigger, not the vector sum.

##### Self-test

Runs at 05:30 local and on demand from the keys or the server. The expected ring-down is 0.15 to 0.35 V, which is 1.5 to 3.6 in/s. **That is well over the normal alarm level**, so the test must not be allowed to close the beacon or start an event.

1\. Wait until there has been no event for 60 s. Give up after 2 hours and report it.

2\. Mark the time and hold off trigger, alarm and interval peaks. Sampling and the ring carry on.

3\. CAL high for 250 ms, then low. Capture 1.5 s from the release.

4\. On L, T and V: peak, natural frequency from zero crossings (about 4.5 Hz expected), damping from the decay of successive peaks. Compare with the limits. M does not respond to CAL: check only that it is alive and not stuck.

5\. Wait for the high-pass filter to settle, then switch trigger and alarm back on. The hold-off is about 5 s.

6\. Store the waveform as a record of type "self-test", send the result at the next check-in, and show FAIL on the display if it failed.

If the ground really moves in those 5 s it is in the self-test record but does not close the beacon. Local time uses a time-zone rule in the settings, US Central with daylight saving as delivered.

#### 9 What is stored, and in what format

The card is one FAT32 volume with 32 KB clusters. Only RECORD writes to it.

Table 13. On the card

| **Path**                                               | **What**                                                                                                       | **Size**                        |
|--------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|---------------------------------|
| /EVENT/202606/15/ 20260615_142233Z_C3-014_000123_1.WAV | One event record. Name is UTC start, unit, event number, part. "NOCLOCK" replaces the time if it was not known | 24,576 bytes a second, plus 512 |
| /INTERVAL/202606/20260615.CSV                          | One UTC day, 1,440 lines, one a minute                                                                         | 737,280 bytes, fixed            |
| /LOG/202606/20260615.TXT                               | Event list, self-tests, restarts, fixes, uploads                                                               | Up to 0.25 MB                   |
| /SPARE/1.TMP, 2.TMP                                    | Two empty files of 60 s, ready for the next event                                                              | 1.5 MB each                     |
| /README.TXT                                            | Channel order, scale and file layout in plain words                                                            | Small                           |

Waveforms are kept unpacked. The card is large enough (20 % used at 90 days) and a plain WAV opens in an ordinary laptop with no program of ours. Packing is done only for sending. When less than 10 % of the card is free, the oldest day goes first; at the busiest rate that is after about 406 days. A record the server has not acknowledged is kept until the card has no other space to give, and deleting one is logged.

##### Event file

A standard WAV file: PCM, 4 channels in the order L, T, V, M, 2,048 Hz, 24 bit signed, low byte first. The header is exactly 512 bytes and samples start at byte 512. Programs that do not know the "cvm3" section skip it. I built a test file to this layout and opened it with SciPy, FFmpeg and SoX; SciPy read every sample back exactly. All values are low byte first.

Table 14. Event file header

| **Byte** | **Type** | **What**                                             | **Notes**                                                         |
|----------|----------|------------------------------------------------------|-------------------------------------------------------------------|
| 0        | 36       | RIFF, WAVE and fmt sections                          | standard; format 1, block 12 bytes, 24,576 bytes/s                |
| 36       | 8        | "cvm3", length 460                                   | section header                                                    |
| 44       | u16 x 2  | Layout version (1), status flags                     | flags as in the interval record                                   |
| 48       | char 12  | Unit serial number                                   |                                                                   |
| 60       | u32 x 2  | Record number, event number                          | never reused                                                      |

… (the rest is in the original file)

## CVM-3\_design\_workbook.xlsx

[Open the file](output/CVM-3_design_workbook.xlsx) · Excel workbook, 195 KB

**Sheet: Summary**

| CVM-3 computer: results against the requirements |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every figure on this page is calculated on the sheets behind it. Change a blue number on Inputs, Bench data or Parts and cost and it updates here. |   |   |   |   |   |   |
| Req. | What | Limit | Result | Room | Check | Where and what it assumes |
| M1 | Sample rate, S/s | 2048 | 2048 | exact | OK | Timing. 8.388608 MHz / (2 x 2,048) |
| M4 | Worst error against UTC, ms | 5 | 3.8 | 0.24 | OK | Timing. A fix every 30 minutes, worst temperature swing in between |
| P4 | Beacon contact closed, ms | 100 | 41.2561 | 0.5874 | OK | Timing |
| K3 | Card space for 90 days, MB | 7600 | 1529.37 | 0.7988 | OK | Storage. Stored as plain 24-bit files |
| S1 | Longest record sent, s from waking the modem | 600 | 44.4234 | 0.926 | OK | Cellular data. 60 s record, worst packing |
| S4 | Data in the busiest month, MB | 400 | 318.965 | 0.2026 | OK | Cellular data. Average packing |
| S4 | Same, every file packing as badly as the worst, MB | 400 | 387.772 | 0.0306 | OK | Cellular data |
| E2 | Days on one battery | 50.4 | 56.9148 | 0.1293 | OK | Battery. Every event on its own connection |
| E5 | Battery on to measuring, s | 20 | 6 | 0.7 | OK | Timing |
| K4 | Pulled battery: energy stored / energy the card needs | 1 | 1.7769 | 0.7769 | OK | Timing. The files are safe without this too; see the design specification, section 10 |
| G1 | Flash free | 0.3 | 0.4999 | 0.1999 | OK | Memory. Both copies, with growth |
| G1 | RAM free | 0.3 | 0.4976 | 0.1976 | OK | Memory |
| G2 | Processor busy in the worst second | 0.5 | 0.3806 | 0.1194 | OK | Processor time. Event, connection opening, sending and USB copy together |
| G3 | Stocked parts failing temperature, stock or lead time | 0 | 0 |   | OK | Parts and cost. L3 is not on the list and is marked open |
| G4 | Parts for one board, \$ | 125 | 122.24 | 0.0221 | OK | Parts and cost. Pigtails and L3 included |
| Processor and clock in use |   |   | STM32U575 80 MHz |   |   |   |
| Where the limit is a percentage, Room is in percentage points. Elsewhere it is the share of the limit left over. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = a number you can change. Yellow = an assumption, not in the papers you sent. Everything else comes from the source named. |   |   |   |   |
| Item | Value | Unit | Source | Note |
| Choices |   |   |   |   |
| Processor and clock | STM32U575 80 MHz |   | Pick from the list | Changes processor time, memory and battery everywhere. The board price does not follow: change it on Parts and cost. |
| Boards in the first build | 60 | boards | Requirements 1, 9 |   |
| Sampling and events |   |   |   |   |
| Sample rate, each channel | 2048 | S/s | Requirement M1 |   |
| Channels | 4 |   | Requirement M1 |   |
| Bytes per stored sample | 3 | bytes | Requirement K1 | 24 bit |
| Samples per block | 64 | frames | Design; matches the bench tests | One block every 31.25 ms |
| Lead-in before first crossing | 1 | s | Requirement K1 |   |
| Tail after last crossing | 3 | s | Requirement K1 |   |
| Days kept on board | 90 | days | Requirement K3 |   |
| Event record time, busiest 30 days | 20317.5 | s | Log by day | Unit 2-07, 27 May to 25 June 2025 |
| Events in those 30 days | 2067 | events | Log by day |   |
| Event record time, busiest 90 days | 54078.9 | s | Log by day | Unit 2-07, 28 April to 26 July 2025 |
| Events in those 90 days | 5473 | events | Log by day |   |
| Packing and sending |   |   |   |   |
| Packed size, average | 0.55 | of 24-bit | Bench, Cycles row 12 | Lossless. From 310 CVM-2 waveforms |
| Packed size, worst file | 0.68 | of 24-bit | Bench, Cycles row 12 |   |
| Interval record as sent | 200 | bytes | Assumption | About 30 fields of text, padding removed |
| Scheduled check-ins | 6 | per day | Requirement S2 | Every 4 hours |
| Events sent in each connection | 1 | events | Assumption | 1.0 is the cautious case. A 2-minute wait for company gives 1.31 on the same 30 days |
| Data to open one secure connection | 7 | KB | Assumption | Certificates and handshake both ways |
| Health report and settings check | 2 | KB | Assumption | At each scheduled check-in |
| Network overhead on top of payload | 0.06 |   | Assumption | TCP/IP headers, acknowledgements, TLS framing |
| Software updates | 1 | per month | Assumption | One copy of the application each |
| Data plan | 400 | MB/month | Requirement S4 | 1 MB = 1,000,000 bytes, the way carriers count |
| Modem sending rate, good payload | 30 | KB/s | Bench, Other current row 13 | Taken as 30,000 bytes/s |
| Wake and register | 8 | s | Bench, Other current row 12 |   |
| Release tail | 5 | s | Bench, Other current row 14 |   |
| Radio time to open the connection | 3 | s | Assumption | At the sending current |
| GNSS and clock |   |   |   |   |
| Time between fixes | 30 | min | Design | Set by the clock-hold check on Timing |
| Receiver on-time for each fix | 60 | s | Assumption | Quick start from kept position, then several seconds of PPS |
| TCXO, each side of nominal over temperature | 1 | ppm | TEA 18-0016 |   |
| UTC limit | 5 | ms | Requirement M4 |   |
| Fixed timing error left after correction | 0.2 | ms | Assumption | Filter delay spread and PPS capture |
| Battery |   |   |   |   |
| Battery capacity | 12 | Ah | Requirement E1 |   |
| Usable share | 0.75 |   | Requirement E1 |   |
| Average battery voltage | 12 | V | Requirement E1 | 2025 log average is 12.37 V, so this is slightly cautious |
| Days on one battery | 42 | days | Requirement E2 |   |
| Extra the calculation must show | 0.2 |   | Requirement E2 |   |
| Converter efficiency, both converters | 0.86 |   | Bench, Other current row 27 | TPS62933. 0.90 above 100 mA is not counted |
| Idle current of the modem converter, at the battery | 0.012 | mA | TEA 20-0105 |   |
| Pull-ups, dividers, supervisor, leakage, at 3.3 V | 0.05 | mA | Assumption |   |
| Card active for each one-minute write | 0.25 | s | Assumption | The longest busy time, charged every minute |
| Beacon closures in the busiest 30 days | 30 |   | Event log, unit 2-07 | Events with L, T or V above 0.50 in/s |
| Beacon hold time | 60 | s | Requirement P4 | Longest setting |
| Software size |   |   |   |   |
| Growth from today's builds to first release | 0.15 |   | Assumption | Applied to application flash and RAM |
| Spread on the cycle counts | 0.03 |   | Bench, Cycles title |   |
| Everything Liam did not time | 2000000 | cycles/s | Assumption | RTOS, interrupts, GNSS messages, modem commands, health |
| USB copy running at the same time | 1000 | KB/s | Assumption | Top of what full-speed USB gives |

**Sheet: Bench data**

| Bench data and processor list |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Liam's measurements of 14-22 April 2026 and Marvin's list of 4 May 2026, copied as given. Blue cells can be changed. |   |   |   |   |   |   |   |   |   |
| Routine, cycles per call | Per call | Cortex-M4F | Cortex-M33 | Cortex-M7 |   |   |   |   |   |
| ADC frame unpack | 64 x 4 ch | 6100 | 5600 | 3900 |   |   |   |   |   |
| High-pass filter, 2 biquads | 64 x 1 ch | 1950 | 1720 | 900 |   |   |   |   |   |
| Sinc droop correction, 15-tap | 64 x 1 ch | 2700 | 2350 | 1150 |   |   |   |   |   |
| Running peak + zero-crossing frequency | 64 x 1 ch | 1480 | 1390 | 810 |   |   |   |   |   |
| Peak vector sum | 64 x 3 ch | 3350 | 3100 | 1500 |   |   |   |   |   |
| Trigger + alarm compare | 64 x 4 ch | 920 | 870 | 520 |   |   |   |   |   |
| Spectrum, 2048 points | 1 ch | 168000 | 151000 | 74000 |   |   |   |   |   |
| Waveform packing | 64 x 4 ch | 9400 | 8600 | 4700 |   |   |   |   |   |
| CRC-32, software | KB | 5200 | 5100 | 3100 |   |   |   |   |   |
| Card file write, CPU part | KB | 3900 | 3600 | 2400 |   |   |   |   |   |
| Interval record build + write | 1 record | 21000 | 19500 | 11000 |   |   |   |   |   |
| Display redraw, full | 1 frame | 182000 | 171000 | 96000 |   |   |   |   |   |
| TLS session open | 1 session | 21500000 | 18200000 | 9800000 |   |   |   |   |   |
| TLS encrypt + modem driver | KB sent | 71000 | 63000 | 33000 |   |   |   |   |   |
| Processors at each measured clock |   |   |   |   |   |   |   |   |   |
| Processor and clock | Core (1=M4F 2=M33 3=M7) | Clock used, MHz | Run, mA | Sleep, mA | Flash, KB | RAM, KB | Price, \$ | On shelf | Lead, weeks |
| STM32L476 80 MHz | 1 | 80 | 10.1 | 3.2 | 1024 | 128 | 7.85 | 1240 | 0 |
| STM32L476 48 MHz | 1 | 48 | 6.2 | 2.1 | 1024 | 128 | 7.85 | 1240 | 0 |
| STM32L4R5 120 MHz | 1 | 120 | 15.2 | 5.1 | 2048 | 640 | 13.4 | 96 | 14 |
| STM32L4R5 80 MHz | 1 | 80 | 9.6 | 3.4 | 2048 | 640 | 13.4 | 96 | 14 |
| STM32L4R5 48 MHz | 1 | 48 | 5.9 | 2.2 | 2048 | 640 | 13.4 | 96 | 14 |
| STM32U575 160 MHz | 2 | 160 | 5.6 | 2.3 | 2048 | 786 | 9.95 | 610 | 0 |
| STM32U575 80 MHz | 2 | 79.6918 | 3 | 1.4 | 2048 | 786 | 9.95 | 610 | 0 |
| STM32U575 48 MHz | 2 | 48 | 2 | 1 | 2048 | 786 | 9.95 | 610 | 0 |
| STM32F407 168 MHz | 1 | 168 | 47 | 29 | 1024 | 192 | 9.2 | 880 | 0 |
| STM32F407 84 MHz | 1 | 84 | 24 | 15 | 1024 | 192 | 9.2 | 880 | 0 |
| STM32H743 200 MHz | 3 | 200 | 57 | 27 | 2048 | 1024 | 14.75 | 205 | 0 |
| STM32H743 at 480 MHz (151 / 64 mA) is left out; it fails the battery by far at 200 MHz already. 79.69 MHz is the TCXO x 19 / 2. |   |   |   |   |   |   |   |   |   |
| Other currents at 3.3 V |   |   |   |   |   |   |   |   |   |
| Part and state | mA |   |   |   |   |   |   |   |   |
| AFE-4 front end, on (from Steven's sheet) | 8.5 |   |   |   |   |   |   |   |   |
| ADS131M04 converting | 4.6 |   |   |   |   |   |   |   |   |
| TCXO | 1.6 |   |   |   |   |   |   |   |   |
| MAX-M10S on, antenna included | 25 |   |   |   |   |   |   |   |   |
| MAX-M10S off, backup pin held up | 0.03 |   |   |   |   |   |   |   |   |
| BG95-M1 wake and register | 95 |   |   |   |   |   |   |   |   |
| BG95-M1 sending | 210 |   |   |   |   |   |   |   |   |
| BG95-M1 release tail | 60 |   |   |   |   |   |   |   |   |
| BG95-M1 registered and idle | 17 |   |   |   |   |   |   |   |   |
| BG95-M1 power saving mode | 0.005 |   |   |   |   |   |   |   |   |
| microSD writing | 55 |   |   |   |   |   |   |   |   |
| microSD idle | 0.2 |   |   |   |   |   |   |   |   |
| FRAM standby | 0.02 |   |   |   |   |   |   |   |   |
| FRAM writing | 2.3 |   |   |   |   |   |   |   |   |
| Memory LCD | 0.02 |   |   |   |   |   |   |   |   |
| TMP1075 | 0.004 |   |   |   |   |   |   |   |   |
| Beacon photorelay on | 5 |   |   |   |   |   |   |   |   |
| SSD1306 OLED (not used, for What if) | 12 |   |   |   |   |   |   |   |   |

**Sheet: Parts and cost**

| Board parts list and cost |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prices are each at 100 boards, from the Theodore Electronic Assembly list of 4 May 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | TEA no. | Mfr part no. | What it does here | Qty | Price, \$ | Cost, \$ | On shelf | Lead, wk | Min C | Max C | Temp | Shelf | Lead | Note |
| Computing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U1 | 10-0518 | STM32U575VIT6Q | Processor | 1 | 9.95 | 9.95 | 610 | 0 | -40 | 85 | OK | OK | OK |   |
| L3 | - | 2.2 uH, 1 A or more | Inductor for the processor's own switching supply | 1 | 0.3 | 0.3 |   |   |   |   | open | open | open | Not on the TEA list. Price is an estimate. See the design specification, section 1 |
| Y2 | 18-0004 | ABS07-32.768KHZ-T | 32.768 kHz crystal for the calendar clock | 1 | 0.46 | 0.46 | 8200 | 0 | -40 | 85 | OK | OK | OK | Keeps time through a restart |
| U3 | 14-0041 | MB85RS64VPNF | FRAM: settings, journal, boot record | 1 | 1.65 | 1.65 | 720 | 0 | -40 | 85 | OK | OK | OK |   |
| Measuring |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U2 | 12-0107 | ADS131M04IPWR | 4-channel 24-bit converter | 1 | 5.6 | 5.6 | 730 | 0 | -40 | 125 | OK | OK | OK |   |
| Y1 | 18-0016 | TX-8M388-1P0 | Master clock for ADC and processor | 1 | 3.45 | 3.45 | 320 | 0 | -40 | 85 | OK | OK | OK |   |
| J1 | 26-0016 | SSW-108-01-G-D | Socket for AFE-4 | 1 | 1.9 | 1.9 | 700 | 0 | -40 | 85 | OK | OK | OK |   |
| Storing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| M1 | 14-0211 | 8GB-IND-SLC | Memory card | 1 | 16.8 | 16.8 | 400 | 0 | -40 | 85 | OK | OK | OK | The only stocked card good below 0 C and above 70 C |
| J7 | 14-0220 | DM3AT-SF-PEJM5 | Card socket | 1 | 1.95 | 1.95 | 1100 | 0 | -40 | 85 | OK | OK | OK |   |
| U10 | 20-0171 | TPS22918DBVR | Card power switch | 1 | 0.48 | 0.48 | 2300 | 0 | -40 | 105 | OK | OK | OK | Lets the software restart a stuck card |
| Radio and time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U4 | 16-0031 | BG95-M1 | LTE-M modem | 1 | 17.2 | 17.2 | 260 | 0 | -40 | 85 | OK | OK | OK |   |
| U12 | 22-0030 | TXU0204PWR | 3.3 V to 1.8 V for the modem UART | 1 | 0.69 | 0.69 | 1700 | 0 | -40 | 125 | OK | OK | OK |   |
| J8 | 16-0053 | SF72S006VBAR2500 | SIM socket | 1 | 0.88 | 0.88 | 950 | 0 | -40 | 85 | OK | OK | OK |   |
| D3 | 22-0064 | TPD4E05U06 | SIM surge protection | 1 | 0.33 | 0.33 | 3100 | 0 | -40 | 125 | OK | OK | OK |   |
| U5 | 16-0044 | MAX-M10S-00B | GNSS receiver | 1 | 10.6 | 10.6 | 480 | 0 | -40 | 85 | OK | OK | OK |   |
| U11 | 20-0171 | TPS22918DBVR | GNSS power switch | 1 | 0.48 | 0.48 | 2300 | 0 | -40 | 105 | OK | OK | OK |   |
| J9, J10 | 16-0052 | U.FL-R-SMT-1(10) | Antenna sockets | 2 | 0.62 | 1.24 | 2400 | 0 | -40 | 85 | OK | OK | OK |   |
| W1, W2 | 16-0060 | SMA-UFL-100 | Panel pigtails | 2 | 2.35 | 4.7 | 600 | 0 | -40 | 85 | OK | OK | OK | Counted here to be safe. Not antennas, so inside the \$125 |
| Power |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| J2 | 26-0030 | B2P-VH | Battery connector | 1 | 0.22 | 0.22 | 9000 | 0 | -40 | 85 | OK | OK | OK |   |
| F1 | 20-0144 | 0154001.DR | Fuse | 1 | 1.1 | 1.1 | 900 | 0 | -55 | 125 | OK | OK | OK |   |
| Q1 | 20-0131 | DMP4015SK3Q | Reverse-battery protection | 1 | 0.58 | 0.58 | 2100 | 0 | -55 | 150 | OK | OK | OK |   |
| D1 | 20-0140 | SMBJ18A | Surge clamp | 1 | 0.24 | 0.24 | 6000 | 0 | -55 | 150 | OK | OK | OK | After Q1, never before it |
| C1, C2 | 20-0150 | EEE-FK1E222 | Reservoir for a pulled battery | 2 | 1.28 | 2.56 | 480 | 0 | -55 | 105 | OK | OK | OK | Check the height against 14 mm |
| U6, U7 | 20-0105 | TPS62933DRLR | 3.3 V converters: instrument, modem | 2 | 1.15 | 2.3 | 1900 | 0 | -40 | 125 | OK | OK | OK |   |
| L1, L2 | 20-0119 | XFL4020-472MEC | Converter inductors | 2 | 1.05 | 2.1 | 1300 | 0 | -40 | 125 | OK | OK | OK |   |
| C3 to C5 | 20-0151 | T495D107 | Front-end filter (1), modem (2) | 3 | 0.74 | 2.22 | 2600 | 0 | -55 | 125 | OK | OK | OK |   |
| U8 | 20-0160 | TPS3839G33 | Reset supervisor | 1 | 0.42 | 0.42 | 1500 | 0 | -40 | 85 | OK | OK | OK |   |
| U9 | 20-0165 | TPS3710DSER | Battery-pulled detector | 1 | 1.05 | 1.05 | 520 | 0 | -40 | 125 | OK | OK | OK |   |
| Panel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DS1 | 24-0011 | LS013B7DH03 | Display | 1 | 13.6 | 13.6 | 210 | 0 | -20 | 70 | OK | OK | OK |   |
| J6 | 24-0020 | FH12-10S-0.5SH | Display connector | 1 | 0.71 | 0.71 | 1800 | 0 | -40 | 85 | OK | OK | OK |   |
| J4 | 26-0031 | B5B-XH-A | Keys connector | 1 | 0.19 | 0.19 | 9000 | 0 | -40 | 85 | OK | OK | OK |   |
| D4 | 22-0064 | TPD4E05U06 | Key line surge protection | 1 | 0.33 | 0.33 | 3100 | 0 | -40 | 125 | OK | OK | OK |   |
| K1 | 22-0044 | TLP172AM | Beacon contact | 1 | 1.45 | 1.45 | 830 | 0 | -40 | 110 | OK | OK | OK |   |
| J3 | 26-0032 | B2B-XH-A | Beacon connector | 1 | 0.12 | 0.12 | 9000 | 0 | -40 | 85 | OK | OK | OK |   |
| J5 | 26-0021 | USB4105-GF-A | USB-C | 1 | 0.79 | 0.79 | 2700 | 0 | -40 | 85 | OK | OK | OK |   |
| D2 | 22-0063 | USBLC6-2SC6 | USB surge protection | 1 | 0.29 | 0.29 | 5200 | 0 | -40 | 125 | OK | OK | OK |   |
| U13 | 22-0051 | TMP1075DSGR | Box temperature | 1 | 0.66 | 0.66 | 1400 | 0 | -55 | 125 | OK | OK | OK |   |
| J11 | 26-0008 | FTSH-105-01-L-DV-K | Debug header | 1 | 1.35 | 1.35 | 1100 | 0 | -40 | 85 | OK | OK | OK |   |
| Allowances |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - | 90-0001 | ALLOW-PASSIVE | Small resistors, capacitors, LEDs, ferrites | 1 | 4.5 | 4.5 |   |   |   |   | - | - | - | Up to 250 placements |
| - | 90-0002 | ALLOW-PCB4 | Bare board, 4 layer | 1 | 6.8 | 6.8 |   |   |   |   | - | - | - |   |
| Parts for one board |   |   |   |   |   | 122.24 |   |   |   |   |   |   |   |   |
| Limit |   |   |   |   |   | 125 |   |   |   |   |   |   |   |   |
| Left |   |   |   |   |   | 2.76 |   |   |   |   |   |   |   |   |
| Stocked parts failing a check |   |   |   |   |   | 0 |   |   |   |   |   |   |   |   |

**Sheet: Processor choice**

| Processor choice |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The same design run on every processor and clock Liam measured. Needs: 30 % flash and RAM free, 50 % busy at most, battery target, stock for the first build. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Processor and clock | Price, \$ | Flash free | RAM free | Worst second busy | Average busy | Average mA | Battery, days | Flash and RAM | Busy | Battery | Stock | All | Why not |
| STM32L476 80 MHz | 7.85 | -0.0003 | -2.0848 | 0.4331 | 0.0618 | 3.6264 | 51.5762 | NO | OK | OK | OK | NO | 1 MB flash cannot hold two copies with 30 % free, and 128 KB RAM is below the code's own need |
| STM32L476 48 MHz | 7.85 | -0.0003 | -2.0848 | 0.7218 | 0.103 | 2.5223 | 54.2085 | NO | NO | OK | OK | NO | Same flash and RAM problem, and over half busy |
| STM32L4R5 120 MHz | 13.4 | 0.4999 | 0.383 | 0.2887 | 0.0412 | 5.5161 | 47.6187 | OK | OK | NO | NO | NO | Fits except for stock: 96 on the shelf, then 14 weeks |
| STM32L4R5 80 MHz | 13.4 | 0.4999 | 0.383 | 0.4331 | 0.0618 | 3.7831 | 51.2231 | OK | OK | OK | NO | NO | Fits except for stock |
| STM32L4R5 48 MHz | 13.4 | 0.4999 | 0.383 | 0.7218 | 0.103 | 2.5811 | 54.0616 | OK | NO | OK | NO | NO | Over half busy, and stock |
| STM32U575 160 MHz | 9.95 | 0.4999 | 0.4976 | 0.1896 | 0.0291 | 2.3961 | 54.5264 | OK | OK | OK | OK | OK | Works. Uses more battery for speed we do not need |
| STM32U575 80 MHz | 9.95 | 0.4999 | 0.4976 | 0.3806 | 0.0585 | 1.4936 | 56.9148 | OK | OK | OK | OK | OK | Chosen |
| STM32U575 48 MHz | 9.95 | 0.4999 | 0.4976 | 0.6318 | 0.0971 | 1.0971 | 58.0314 | OK | NO | OK | OK | NO | Over half busy in the second a connection opens |
| STM32F407 168 MHz | 9.2 | -0.0003 | -1.0565 | 0.2062 | 0.0294 | 29.5297 | 24.1098 | NO | OK | NO | OK | NO | Flash, RAM and battery |
| STM32F407 84 MHz | 9.2 | -0.0003 | -1.0565 | 0.4125 | 0.0589 | 15.5297 | 33.8537 | NO | OK | NO | OK | NO | Flash, RAM and battery |
| STM32H743 200 MHz | 14.75 | 0.4999 | 0.6144 | 0.0887 | 0.017 | 27.5094 | 25.1546 | OK | OK | NO | OK | NO | Fails the battery; also the dearest |
| Stock passes only if the shelf covers the first build and a re-order has no extra lead time. 96 of the L4R5 would cover 60 boards but not the year after. The reasons in the last column are written for the numbers as issued. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Processor time**

| Processor time |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cycles in the worst single second, and in an average second over the busiest 30 days, for the processor picked on Inputs. |   |   |   |   |   |   |
| Work | Cycles per call | Calls in the worst second | Cycles, worst second | Calls per second, average | Cycles per second, average | How the calls are counted |
| ADC frame unpack | 5600 | 32 | 179200 | 32 | 179200 | Every block |
| High-pass filter, 2 biquads | 1720 | 128 | 220160 | 128 | 220160 | Every block, each channel |
| Sinc droop correction, 15-tap | 2350 | 128 | 300800 | 128 | 300800 | Every block, each channel |
| Running peak + zero-crossing frequency | 1390 | 128 | 177920 | 128 | 177920 | Every block, each channel |
| Peak vector sum | 3100 | 32 | 99200 | 32 | 99200 | Every block |
| Trigger + alarm compare | 870 | 32 | 27840 | 32 | 27840 | Every block |
| Spectrum, 2048 points | 151000 | 8 | 1208000 | 8 | 1208000 | Each channel, twice a second |
| Waveform packing | 8600 | 71.0227 | 610795 | 0.2508 | 2157.17 | Packed as it is sent: worst second keeps the modem full |
| CRC-32, software | 5100 | 77.267 | 394062 | 0.3762 | 1918.88 | Event data written, plus event data read back for sending |
| Card file write, CPU part | 3600 | 1077.27 | 3,878,161.36 | 0.3762 | 1354.5 | Same, plus a laptop copying over USB in the worst second |
| Interval record build + write | 19500 | 1 | 19500 | 0.0167 | 325 | One a minute |
| Display redraw, full | 171000 | 2 | 342000 | 2 | 342000 | Twice a second |
| TLS session open | 18200000 | 1 | 18200000 | 0.0009 | 15777.5 | One opening. Cannot be split, so it runs at the lowest priority |
| TLS encrypt + modem driver | 63000 | 29.2969 | 1,845,703.12 | 0.1202 | 7570.93 | Modem at full rate |
| Everything not timed |   |   | 2000000 |   | 2000000 | Allowance, from Inputs |
| Total with the spread on the counts |   |   | 30,328,442.13 |   | 4,661,750.73 |   |
| Processor clock, Hz |   |   | 79691776 |   | 79691776 |   |
| Share of the second the processor is busy |   |   | 0.3806 |   | 0.0585 | G2 allows 50 % in the worst second. The average feeds the battery budget. |
| Connection opening on its own, ms of processor |   |   | 228.38 |   |   |   |
| Worst second without opening a connection |   |   | 0.1453 |   |   |   |

**Sheet: Tasks**

| Task timing check |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| For each task: everything that can run ahead of it inside its deadline, plus itself, must fit inside the deadline. |   |   |   |   |   |   |   |   |   |
| Task | Priority | Cycles each run | Time each run, ms | Runs every, ms | Deadline, ms | Worst finish bound, ms | Share of deadline | Check | What sets the numbers |
| POWER | 8 | 4000 | 0.0517 | 1000 | 1 | 0.2517 | 0.2517 | OK | Runs only when the supply falls. Interval is a placeholder |
| SIGNAL | 7 | 31410 | 0.406 | 31.25 | 31.25 | 0.7094 | 0.0227 | OK | One block. Must be done before the next block |
| RECORD | 6 | 104400 | 1.3493 | 500 | 500 | 8.5542 | 0.0171 | OK | One 12 KB chunk: CRC and file write |
| SPECTRUM | 5 | 604000 | 7.8066 | 500 | 500 | 17.7101 | 0.0354 | OK | Four channels |
| CLOCK | 4 | 100000 | 1.2925 | 1000 | 500 | 26.8092 | 0.0536 | OK | GNSS messages, PPS fit. Cycles assumed |
| USB | 3 | 57600 | 0.7445 | 16 | 100 | 25.7711 | 0.2577 | OK | 16 KB at a time while a laptop copies |
| HOUSE | 3 | 69500 | 0.8983 | 1000 | 900 | 86.6126 | 0.0962 | OK | Interval record, battery, temperature, health. 50,000 cycles assumed on top |
| DISPLAY | 2 | 171000 | 2.2101 | 500 | 500 | 56.6758 | 0.1134 | OK | One full redraw |
| NETWORK | 1 | 18200000 | 235.231 | 1,153,538.05 | 5000 | 673.037 | 0.1346 | OK | Opening a connection, the one long piece. 5 s is well inside server time-outs |
| The bound counts one extra run of every task at the same or higher priority, so the true finish is sooner. Waiting on the card is covered by the ring, not here: see Memory. |   |   |   |   |   |   |   |   |   |
| Interrupts, the RTOS and other work Liam did not time are in the 2,000,000 cycles a second on Inputs and are not in this table. |   |   |   |   |   |   |   |   |   |

**Sheet: Memory**

| Memory budget |   |   |   |   |
|---|---|---|---|---|
| Processor flash and RAM at first release, and how the 8 KB FRAM is used. |   |   |   |   |
| Application pieces (Bench notes, Code size) |   |   |   |   |
| Piece | Flash, KB | RAM, KB |   | Note |
| RTOS, startup, HAL | 38 | 14 |   |   |
| Signal code and filter tables | 62 | 16 |   |   |
| FAT file system + card driver | 28 | 10 |   |   |
| TLS + HTTPS client, root certificates | 138 | 46 |   |   |
| Modem driver | 34 | 12 |   |   |
| GNSS + clock discipline | 14 | 3 |   |   |
| USB device, mass storage | 22 | 8 |   |   |
| Display, keys, fonts | 46 | 12 |   |   |
| Settings, self-test, health log | 21 | 6 |   |   |
| C library bits | 18 | 2 |   |   |
| Application today | 421 | 129 |   |   |
| Application at first release, with growth | 484.15 | 148.35 |   |   |
| Buffers in RAM (not in the figures above) |   |   |   |   |
| Buffer |   | RAM, KB |   | What it is for |
| ADC receive, 4 blocks of 18-byte frames |   | 4.5 |   | Filled by DMA, no processor needed |
| Sample ring, seconds held: |   | 96 | 4 | Raw 24-bit frames. Holds the 1 s lead-in and rides out a busy card |
| Filtered history, 2,048 points x 4 ch, float |   | 32 |   | Feeds the spectrum and the self-test |
| Spectrum work and window table |   | 16 |   | 8 KB each, from the bench notes |
| Card write staging, 2 x 12 KB |   | 24 |   | Two half-second chunks |
| Upload: file read and packed output |   | 24 |   | 12 KB each |
| USB transfer |   | 16 |   |   |
| Display image, and interval records waiting for a card |   | 32 |   | 2 KB for 128 x 128 x 1 bit; 60 records of 512 bytes |
| Crash record, kept through a restart |   | 2 |   |   |
| Buffers total |   | 246.5 |   |   |
| Result |   |   |   |   |
|   | Flash, KB | RAM, KB |   | Note |
| Boot loader | 48 |   |   | Its 8 KB of RAM is handed back before the application starts |
| Factory page: serial number and unit key | 8 |   |   | One flash page |
| Application copy A | 484.15 |   |   |   |
| Application copy B | 484.15 |   |   |   |
| Code and static data |   | 148.35 |   |   |
| Buffers |   | 246.5 |   |   |
| Used | 1024.3 | 394.85 |   |   |
| In the processor | 2048 | 786 |   |   |
| Free | 0.4999 | 0.4976 |   | G1 asks for 30 % |
| Longest card stall the ring rides out, s |   | 2.4688 |   | Ring less the lead-in, one block and one chunk. Longest busy time measured or quoted is 0.25 s |
| FRAM, 8 KB |   |   |   |   |
| Area | Bytes | Start | End | Note |
| Boot record, 2 copies x 128 | 256 | 0 | 255 | Which copy runs, trial count |
| Settings, 2 copies x 1,024 | 2048 | 256 | 2303 | Current and previous |
| Card journal, 4 sectors plus addresses | 2304 | 2304 | 4607 | File-table changes are written here first |
| Open record state, 2 x 128 | 256 | 4608 | 4863 | File start sector, sectors written |
| Upload position, 2 x 128 | 256 | 4864 | 5119 | Oldest file not yet acknowledged |
| Running minute, 2 x 128 | 256 | 5120 | 5375 | Peaks so far, saved every second |
| Clock state, 2 x 128 | 256 | 5376 | 5631 | Last fix, measured rate |
| Health log, 40 x 64 | 2560 | 5632 | 8191 | Restarts, faults |
| Used of 8,192 | 8192 |   |   |   |

**Sheet: Battery**

| Battery budget |   |   |   |   |   |
|---|---|---|---|---|---|
| Average current over the busiest 30 days in the log. Load currents are at 3.3 V. |   |   |   |   |   |
| Load | mA when on | Seconds on per day | Average mA at 3.3 V | Share | How |
| AFE-4 front end | 8.5 | 86400 | 8.5 | 0.4133 | Always on |
| ADC | 4.6 | 86400 | 4.6 | 0.2237 | Always on |
| TCXO | 1.6 | 86400 | 1.6 | 0.0778 | Always on |
| Processor, busy | 3 | 5054.16 | 0.1755 | 0.0085 | Average busy share from Processor time |
| Processor, asleep | 1.4 | 81345.8 | 1.3181 | 0.0641 | Clocks on, DMA still collecting |
| GNSS, on | 25 | 2880 | 0.8333 | 0.0405 | Short fixes, not left running |
| GNSS, off | 0.03 | 83520 | 0.029 | 0.0014 | Backup pin held up |
| Modem, wake and register | 95 | 599.2 | 0.6588 | 0.032 | Connections a day from Cellular data |
| Modem, opening the connection | 210 | 224.7 | 0.5461 | 0.0266 |   |
| Modem, sending | 210 | 354.406 | 0.8614 | 0.0419 | Month of data / 30, at 30 KB/s |
| Modem, release tail | 60 | 374.5 | 0.2601 | 0.0126 |   |
| Modem, power saving | 0.005 | 84847.2 | 0.0049 | 0.0002 |   |
| Card, recording | 55 | 677.25 | 0.4311 | 0.021 | Charged as writing for the whole of every event |
| Card, one-minute records | 55 | 360 | 0.2292 | 0.0111 |   |
| Card, reading for upload | 55 | 354.406 | 0.2256 | 0.011 | Charged as writing for the whole upload |
| Card, idle | 0.2 | 85008.3 | 0.1968 | 0.0096 |   |
| FRAM | 0.02 | 86400 | 0.02 | 0.001 | Writes are too short to count |
| Display | 0.02 | 86400 | 0.02 | 0.001 |   |
| Temperature sensor | 0.004 | 86400 | 0.004 | 0.0002 |   |
| Beacon photorelay | 5 | 60 | 0.0035 | 0.0002 |   |
| Pull-ups, dividers, leakage | 0.05 | 86400 | 0.05 | 0.0024 |   |
| Total at 3.3 V |   |   | 20.5674 |   |   |
| Average at the battery, mA |   |   | 6.5888 |   | 3.3 V load through the converters, plus the modem converter idling |
| Usable battery, mAh |   |   | 9000 |   |   |
| Life on one battery, days |   |   | 56.9148 |   |   |
| Days the calculation must show |   |   | 50.4 |   | 42 days plus 20 % |
| Room above that |   |   | 0.1293 |   |   |
| Most average current the target allows, mA at 3.3 V |   |   | 23.2309 |   |   |
| Processor average, mA |   |   | 1.4936 |   |   |
| Modem average, mA |   |   | 2.3314 |   |   |

**Sheet: Storage**

| Card storage budget |   |   |   |
|---|---|---|---|
| 90 days at the rate of the busiest 90 days in the log. |   |   |   |
| Item | Value | Unit | How |
| Event data, as stored | 1329.04 | MB | Stored unpacked as 24-bit WAV, so any laptop opens it |
| File headers | 2.8022 | MB | 512 bytes each |
| Part-filled clusters | 89.6696 | MB | Half a 32 KB cluster per file |
| Interval records | 66.3552 | MB | One 512-byte sector a minute, so no write touches an older record |
| Daily health and event list | 22.5 | MB | 0.25 MB a day allowed |
| Two spare event files and the USB update volume | 19 | MB | 2 x 1.5 MB ready for the next events, 16 MB for updates |
| Needed for the days kept | 1529.37 | MB |   |
| Card, usable | 7600 | MB | 8 GB card after formatting. Assumption |
| Share of the card used | 0.2012 |   |   |
| Days the card could hold at that rate | 406.45 | days | Deletion starts when 10 % is left, oldest day first |
| Same 90 days if packed instead | 730.974 | MB | Not needed: the card is large enough without it |

**Sheet: Cellular data**

| Cellular data budget |   |   |   |   |
|---|---|---|---|---|
| One unit, one month, at the rate of the busiest 30 days in the log. |   |   |   |   |
| Item | Average packing | Worst packing | Unit | How |
| Event data before packing | 499.323 | 499.323 | MB | Busiest 30 days x 24,576 bytes a second |
| Event data packed | 274.628 | 339.54 | MB | Average file / every file as bad as the worst |
| File headers | 1.0583 | 1.0583 | MB | 512 bytes an event, sent unpacked |
| Interval records | 8.64 | 8.64 | MB | One a minute |
| Health and settings | 0.36 | 0.36 | MB |   |
| Opening connections | 15.729 | 15.729 | MB | Connections a month x size of a handshake |
| Software updates | 0.4958 | 0.4958 | MB |   |
| Network overhead | 18.0546 | 21.9494 | MB |   |
| Month total | 318.965 | 387.772 | MB |   |
| Plan | 400 | 400 | MB |   |
| Left over | 0.2026 | 0.0306 |   |   |
| Same month with no packing | 557.142 |   | MB | Over the plan, so packing is not optional |
| Connections a day | 74.9 |   |   | Each event on its own, plus the scheduled check-ins |
| Bytes sent a day, KB of 1,024 | 10383 |   |   | Feeds battery and processor time. Overhead included, to be cautious |
| Time to send one full 60 s record, worst packing | 44.4234 |   | s | S1 allows 10 minutes |

**Sheet: Timing**

| Beacon, clock, start-up and pulled battery |   |   |   |
|---|---|---|---|
| The four timing budgets the board has to meet. |   |   |   |
| Beacon: ground passes the alarm level to contact closed |   |   |   |
| Front-end filter delay | 0.2501 | ms | 2-pole, 900 Hz, Butterworth assumed |
| ADC filter delay | 0.7321 | ms | Sinc3, 1.5 x OSR modulator clocks |
| Wait for the block to fill | 31.25 | ms | Worst case: sample arrives first in a block |
| Droop filter delay, 7 samples | 3.418 | ms | Middle of 15 taps |
| Interrupt and lock-out ahead of the task | 0.2 | ms |   |
| Signal task up to the compare | 0.406 | ms | From Tasks |
| Photorelay turn-on | 5 | ms | TEA 22-0044, maximum |
| Total | 41.2561 | ms | P4 allows 100 ms |
| Sample clock and UTC hold |   |   |   |
| TCXO | 8388608 | Hz | TEA 18-0016 |
| ADC oversampling setting | 2048 |   | Powers of 2 from 128 to 8192 |
| Sample rate | 2048 | S/s | M1 asks for exactly 2,048 |
| Worst drift rate after a fix | 2 | ppm | Rate measured at one end of the temperature range, then used at the other |
| Error just before the next fix | 3.8 | ms | M4 allows 5 ms |
| Time a lost sky can be held inside the limit | 40 | min | After this the record is marked |
| Longest fix interval if the 2.5 ppm part were used | 16 | min | Would need a fix every 15 minutes and double the GNSS current to save \$1.70 |
| Start-up: battery on to measuring |   |   |   |
| Clip bounce | 0.5 | s | Steven's sheet 2 |
| Supply up and supervisor release | 0.3 | s |   |
| Boot loader, signature check | 0.5 | s | Less than one connection opening plus a hash of the image |
| Application start, FRAM, ADC | 0.2 | s |   |
| Front-end warm-up | 1.5 | s | Steven's sheet 1. Counted from here, though it starts with the supply |
| High-pass filter settles | 3 | s | 1 Hz, fourth order, to 0.1 % in 2.9 s |
| Total | 6 | s | E5 allows 20 s. Card check runs alongside; the ring and spare files wait for it |
| Pulled battery: energy to let the card finish |   |   |   |
| Reservoir capacitors, number | 2 |   | C1, C2, TEA 20-0150 |
| Each, after tolerance | 1760 | uF | 2,200 uF less 20 % |
| Voltage when the detector trips | 9.5 | V | Below the 10.5 V minimum in E1 |
| Lowest converter input for a steady 3.3 V | 4.5 | V | 3.8 V minimum part, with room for dropout |
| Load once everything else is shed, at 3.3 V | 61.92 | mA | Card, processor running, TCXO, FRAM, display |
| Time the card may need | 0.26 | s | 250 ms busy plus the block in flight |
| Energy needed at the converter input | 61.776 | mJ |   |
| Capacitor voltage at the end | 5.028 | V | 10 ohm in series with the reservoir |
| Energy the reservoir gives | 109.772 | mJ | 4 % lost in the resistor |
| Times what is needed | 1.7769 | x | One capacitor gives half this, which is too close |
| Surge at the clips |   |   |   |
| Peak current through the 10 ohm resistor at 15 V | 1.5 | A | Two clips touching when the battery is off gives less |
| Fuse stress, I squared t | 0.0495 | A2s | Check against the melting figure in the 1 A fuse data sheet |

… (2 more sheets in the original file: What if, Log by day)
