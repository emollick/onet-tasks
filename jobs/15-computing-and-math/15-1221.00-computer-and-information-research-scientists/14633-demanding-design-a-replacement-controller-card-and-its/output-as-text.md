# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BC40\_R5.bin

[Open the file](output/BC40_R5.bin) · BIN file, 8 KB

BIN file (8 KB).

## BC40\_R5\_changes.lst

[Open the file](output/BC40_R5_changes.lst) · LST file, 26 KB

```
BC-40 R5 PROGRAM FOR THE CPU-2R CARD - ASSEMBLY LISTING OF ALL CHANGES FROM R4

Burn file      BC40_R5.bin, 8192 bytes, loads at E000 (device address 0000), AT28C64B in U7
16-bit sum     F05C  (sum of all 8192 bytes; also stored at FFF4)
CRC-32         16D9FA67
SHA-256        d13c5fed34b8a8ad623651c8b30d55a8e891a16eef2baec9c4436159aba318da
Based on       BC40_U7_R4_line3.bin, 4096 bytes, sum 8593, CRC-32 D57B32B5
Processor      W65C02S. Address, bytes and source on each line.
"R4" lines show the R4 code that the block above them replaces. Padding is listed.
Unused bytes E2ED-EFFF are FF.

; =====================================================================
; BC-40 R5  -  changes to R4 for the CPU-2R card (W65C02S)
; Every byte that differs from R4 is in this listing. Anything in F000-FFFF
; that does not appear here is the R4 program, unchanged, at its R4 address.
; R4 sees E000-EFFF as a second image of itself. R5 uses it for new routines.
; =====================================================================
; --- R4 routines and variables used by the new code ---
                     CKSUM  = $F5F4   ; sum 62 bytes at ($24) into $26,$27
                     WHEELS = $F306   ; read thumbwheels to $18-$1B (TARGET lo,hi, JOG, LOT) BCD
                     BCDBIN = $F31C   ; BCD $14,$15 -> binary $12,$13
                     BINBCD = $F38D   ; binary $15,$16 -> BCD $0F,$10,$11
                     TWODIG = $F413   ; show A as two digits at $C050,X ; X=X+2
                     SHOWER = $F4B8   ; show E0n (n in A) for 2 seconds
                     E05SUB = $F4B6   ; show E05 for 2 seconds
                     BEEP   = $F4E3   ; horn, 0.15 s
                     DELAY  = $F509   ; X times 9.7 ms
                     TICKET = $F51A   ; put the ticket in the print buffer
                     COLD   = $F028   ; R4 start of program
                     PORTB  = $8000   ; PB0 horn 1 run 2 jog 3 fault ; PB4 settings-memory unlock (new)
                     PORTA  = $800F   ; port A read that leaves the /CONV flag alone
                                      ; PA0 AUTO ; PA1 printer ready (new) ; PA2 /PFAIL (new)
                     T1CH   = $8005
                     ACIAD  = $A000
                     NVA    = $2000   ; U12 settings memory: copy A 2000-203F, copy B 2040-207F
                     REC    = $07C0   ; working copy of the settings block, same layout as R4
                     RECSEQ = $07E0   ; save number (unused and zero in R4)
                     LASTT  = $35     ; timer 1 high byte when the last character was sent
                     NVTRY  = $36
                     SEQA   = $37
                     SEQB   = $38

; ---------------------------------------------------------------------
; NEW ROUTINES
; ---------------------------------------------------------------------
                             .org $E000
E000  42 43 2D 34 30 20 52 35  .text "BC-40 R5 2026 FOR CPU-2R"
E008  20 32 30 32 36 20 46 4F  
E010  52 20 43 50 55 2D 32 52  
E018  00                     .db 0
; --- Printer output. Replaces F11D. One character per main-loop pass.
; U3 (W65C51N) always reports "transmitter empty", so R4's test of that bit
; would overwrite characters. Spacing is taken from timer 1 instead.
; Timer 1 high byte counts down 36 steps in 10 ms. 6 steps = at least
; 1281 cycles = 1.39 ms. One character at 9600 baud = 1.04 ms.
; The printer ready line is read here. It no longer reaches U3, because U3
; stops in the middle of a character when its /CTS pin goes high.
E019  A6 0C          TXCH    LDX $0C
E01B  E4 0B                  CPX $0B
E01D  F0 22                  BEQ TXRET        ; nothing waiting
E01F  AD 0F 80               LDA PORTA
E022  29 02                  AND #$02
E024  F0 1B                  BEQ TXRET        ; printer not ready
E026  A5 35                  LDA LASTT
E028  38                     SEC
E029  ED 05 80               SBC T1CH
E02C  B0 02                  BCS TX1
E02E  69 24                  ADC #$24         ; timer has reloaded since the last character
E030  C9 06          TX1     CMP #$06
E032  90 0D                  BCC TXRET        ; last character not gone yet
E034  BD 00 02               LDA $0200,X
E037  8D 00 A0               STA ACIAD
E03A  AD 05 80               LDA T1CH
E03D  85 35                  STA LASTT
E03F  E6 0C                  INC $0C
E041  60             TXRET   RTS

; --- Save the settings block in U12. About 4.1 ms.
; Copies A and B are written in turn. A copy is void from the moment its
; first byte is cleared until its first byte (A5) is written back last,
; so at any instant at least one complete copy exists.
E042  A9 02          NVSAVE  LDA #$02
E044  85 36                  STA NVTRY
E046  EE E0 07               INC RECSEQ
E049  A9 C0                  LDA #<REC
E04B  85 24                  STA $24
E04D  A9 07                  LDA #>REC
E04F  85 25                  STA $25
E051  20 F4 F5               JSR CKSUM
E054  A5 26                  LDA $26
E056  8D FE 07               STA REC+$3E
E059  A5 27                  LDA $27
E05B  8D FF 07               STA REC+$3F
E05E  AD E0 07               LDA RECSEQ
E061  29 01                  AND #$01
E063  F0 02                  BEQ NVS0
E065  A9 40                  LDA #$40         ; odd save number: copy B
E067  85 24          NVS0    STA $24
E069  A9 20                  LDA #>NVA
E06B  85 25                  STA $25
E06D  A9 10          NVS1    LDA #$10
E06F  0C 00 80               TSB PORTB        ; unlock U12
E072  A9 00                  LDA #$00
E074  92 24                  STA ($24)        ; void this copy
E076  A0 3F                  LDY #$3F
E078  B9 C0 07       NVS2    LDA REC,Y
E07B  91 24                  STA ($24),Y
E07D  88                     DEY
E07E  10 F8                  BPL NVS2
E080  A9 10                  LDA #$10
E082  1C 00 80               TRB PORTB        ; lock U12
E085  A0 3F                  LDY #$3F
E087  B1 24          NVS3    LDA ($24),Y      ; read back
E089  D9 C0 07               CMP REC,Y
E08C  D0 04                  BNE NVSBAD
E08E  88                     DEY
E08F  10 F6                  BPL NVS3
E091  60                     RTS
E092  C6 36          NVSBAD  DEC NVTRY
E094  D0 D7                  BNE NVS1
E096  A9 08                  LDA #$08         ; twice bad: FAULT lamp on, keep running
E098  0C 00 80               TSB PORTB
E09B  60                     RTS

E09C  20 42 E0       SAVTKT  JSR NVSAVE       ; batch recorded: save, then build the ticket
E09F  4C 1A F5               JMP TICKET
E0A2  20 42 E0       SAVBEEP JSR NVSAVE       ; ZERO, SPAN or setup: save, then beep
E0A5  4C E3 F4               JMP BEEP

; --- Check one copy. In: A = low address. Out: carry set = good, A = save no.
E0A8  85 24          NVCHK   STA $24
E0AA  A9 20                  LDA #>NVA
E0AC  85 25                  STA $25
E0AE  20 F4 F5               JSR CKSUM
E0B1  A0 3E                  LDY #$3E
E0B3  B1 24                  LDA ($24),Y
E0B5  C5 26                  CMP $26
E0B7  D0 1C                  BNE NVCBAD
E0B9  C8                     INY
E0BA  B1 24                  LDA ($24),Y
E0BC  C5 27                  CMP $27
E0BE  D0 15                  BNE NVCBAD
E0C0  A0 00                  LDY #$00
E0C2  B1 24                  LDA ($24),Y
E0C4  C9 A5                  CMP #$A5
E0C6  D0 0D                  BNE NVCBAD
E0C8  C8                     INY
E0C9  B1 24                  LDA ($24),Y
E0CB  C9 5A                  CMP #$5A
E0CD  D0 06                  BNE NVCBAD
E0CF  A0 20                  LDY #$20
E0D1  B1 24                  LDA ($24),Y
E0D3  38                     SEC
E0D4  60                     RTS
E0D5  18             NVCBAD  CLC
E0D6  60                     RTS

; --- Switch-on: wait for /PFAIL high, then load the newest good copy.
; No good copy: R4 factory data, saved twice, E05 for 2 seconds.
E0D7  AD 0F 80       NVLOAD  LDA PORTA
E0DA  29 04                  AND #$04
E0DC  F0 F9                  BEQ NVLOAD
E0DE  A2 00                  LDX #$00
E0E0  A9 00                  LDA #$00
E0E2  20 A8 E0               JSR NVCHK
E0E5  90 03                  BCC NVL1
E0E7  85 37                  STA SEQA
E0E9  E8                     INX
E0EA  A9 40          NVL1    LDA #$40
E0EC  20 A8 E0               JSR NVCHK
E0EF  90 04                  BCC NVL2
E0F1  85 38                  STA SEQB
E0F3  E8                     INX
E0F4  E8                     INX
E0F5  8A             NVL2    TXA
E0F6  F0 24                  BEQ NVNONE
E0F8  C9 03                  CMP #$03
E0FA  D0 09                  BNE NVL3
E0FC  A5 38                  LDA SEQB         ; both good: take the later one
E0FE  38                     SEC
E0FF  E5 37                  SBC SEQA
E101  30 0A                  BMI NVLA
E103  80 04                  BRA NVLB
E105  C9 01          NVL3    CMP #$01
E107  F0 04                  BEQ NVLA
E109  A9 40          NVLB    LDA #$40
E10B  80 02                  BRA NVLCPY
E10D  A9 00          NVLA    LDA #$00
E10F  85 24          NVLCPY  STA $24
E111  A0 3F                  LDY #$3F
E113  B1 24          NVL4    LDA ($24),Y
E115  99 C0 07               STA REC,Y
E118  88                     DEY
E119  10 F8                  BPL NVL4
E11B  60                     RTS
E11C  A0 3D          NVNONE  LDY #$3D
E11E  B9 84 F6       NVL5    LDA $F684,Y      ; R4 factory data
E121  99 C0 07               STA REC,Y
E124  88                     DEY
E125  10 F7                  BPL NVL5
E127  20 42 E0               JSR NVSAVE
E12A  20 42 E0               JSR NVSAVE
E12D  4C B6 F4               JMP E05SUB

; --- /PFAIL (NMI). Replaces F60B. Nothing has to be saved here.
; Close the gates, then wait. If the supply recovers without a reset,
; restart from cold after 0.5 s of good /PFAIL. R4 stopped for ever here,
; with the gates as they were.
E130  D8             PFNMI   CLD
E131  78                     SEI
E132  A2 FF                  LDX #$FF
E134  9A                     TXS
E135  9C 00 80               STZ PORTB        ; lamps and horn off, U12 locked
E138  A2 01                  LDX #$01
E13A  A0 08          PF1     LDY #$08
E13C  BD 20 C0       PF2     LDA $C020,X
E13F  F0 06                  BEQ PF3
E141  5E 20 C0               LSR $C020,X
E144  88                     DEY
E145  D0 F5                  BNE PF2
E147  CA             PF3     DEX
E148  10 F0                  BPL PF1
E14A  A2 32          PF4     LDX #$32
E14C  AD 0F 80       PF5     LDA PORTA
E14F  29 04                  AND #$04
E151  F0 F7                  BEQ PF4
E153  A9 07                  LDA #$07         ; 9.7 ms
E155  85 32                  STA $32
E157  A0 00                  LDY #$00
E159  88             PF6     DEY
E15A  D0 FD                  BNE PF6
E15C  C6 32                  DEC $32
E15E  D0 F9                  BNE PF6
E160  CA                     DEX
E161  D0 E9                  BNE PF5
E163  4C 28 F0               JMP COLD

; --- End of switch-on. Replaces F0FC-F102. LIST pressed while the lamps
; are lit starts SETUP. Any other key is dropped, as in R4.
E166  AD 40 C0       BOOTKEY LDA $C040
E169  48                     PHA
E16A  AD 01 80               LDA $8001
E16D  58                     CLI
E16E  68                     PLA
E16F  29 3F                  AND #$3F
E171  C9 20                  CMP #$20
E173  F0 01                  BEQ SETUP
E175  60                     RTS

; --- SETUP. LOT selects the item, the display shows it, TARGET is the new
; figure, START stores it, STOP restarts the controller.
E176  64 0A          SETUP   STZ $0A
E178  20 06 F3       SU1     JSR WHEELS
E17B  20 D1 E1               JSR SUGET
E17E  90 0E                  BCC SUBLNK
E180  A2 00                  LDX #$00
E182  A5 0F                  LDA $0F
E184  20 13 F4               JSR TWODIG
E187  A5 10                  LDA $10
E189  20 13 F4               JSR TWODIG
E18C  80 0A                  BRA SU2
E18E  A9 0F          SUBLNK  LDA #$0F
E190  A2 03                  LDX #$03
E192  9D 50 C0       SU3     STA $C050,X
E195  CA                     DEX
E196  10 FA                  BPL SU3
E198  A9 0E          SU2     LDA #$0E         ; step digit shows E in SETUP
E19A  8D 54 C0               STA $C054
E19D  A2 05                  LDX #$05
E19F  20 09 F5               JSR DELAY
E1A2  A5 0A                  LDA $0A
E1A4  F0 D2                  BEQ SU1
E1A6  64 0A                  STZ $0A
E1A8  C9 02                  CMP #$02         ; STOP
E1AA  D0 04                  BNE SU4
E1AC  78                     SEI
E1AD  4C 28 F0               JMP COLD
E1B0  C9 01          SU4     CMP #$01         ; START
E1B2  D0 C4                  BNE SU1
E1B4  20 04 E2               JSR SUPUT
E1B7  90 05                  BCC SUREJ
E1B9  20 A2 E0               JSR SAVBEEP
E1BC  80 BA                  BRA SU1
E1BE  A9 04          SUREJ   LDA #$04         ; not accepted: E04
E1C0  20 B8 F4               JSR SHOWER
E1C3  80 B3                  BRA SU1

; item in LOT -> X. Carry clear if not 01-09
E1C5  A6 1B          SUITEM  LDX $1B
E1C7  F0 06                  BEQ SUNO
E1C9  E0 0A                  CPX #$0A
E1CB  B0 02                  BCS SUNO
E1CD  38                     SEC
E1CE  60                     RTS
E1CF  18             SUNO    CLC
E1D0  60                     RTS

E1D1  20 C5 E1       SUGET   JSR SUITEM
E1D4  90 2D                  BCC SUG9
E1D6  BC 92 E2               LDY SUOFF,X
E1D9  B9 C0 07               LDA REC,Y
E1DC  E0 01                  CPX #$01
E1DE  D0 02                  BNE SUG1
E1E0  29 0F                  AND #$0F         ; item 01 shows the line number on the ticket
E1E2  85 15          SUG1    STA $15
E1E4  64 16                  STZ $16
E1E6  3C 9C E2               BIT SUTYP,X
E1E9  10 05                  BPL SUG2
E1EB  B9 C1 07               LDA REC+1,Y
E1EE  85 16                  STA $16
E1F0  3C 9C E2       SUG2    BIT SUTYP,X
E1F3  50 05                  BVC SUG3
E1F5  20 8D F3               JSR BINBCD
E1F8  38                     SEC
E1F9  60                     RTS
E1FA  A5 15          SUG3    LDA $15
E1FC  85 0F                  STA $0F
E1FE  A5 16                  LDA $16
E200  85 10                  STA $10
E202  38                     SEC
E203  60             SUG9    RTS

E204  20 C5 E1       SUPUT   JSR SUITEM
E207  90 FA                  BCC SUG9
E209  E0 01                  CPX #$01
E20B  F0 46                  BEQ SULINE
E20D  A5 18                  LDA $18
E20F  85 12                  STA $12
E211  85 14                  STA $14
E213  A5 19                  LDA $19
E215  85 13                  STA $13
E217  85 15                  STA $15
E219  3C 9C E2               BIT SUTYP,X
E21C  50 05                  BVC SUP1
E21E  20 1C F3               JSR BCDBIN
E221  A6 1B                  LDX $1B
E223  BC 92 E2       SUP1    LDY SUOFF,X
E226  3C 9C E2               BIT SUTYP,X
E229  30 06                  BMI SUP2
E22B  A5 13                  LDA $13          ; one-byte item: must be 0-255 (or 0-99)
E22D  D0 22                  BNE SUREJ2
E22F  80 19                  BRA SUP4
E231  E0 08          SUP2    CPX #$08
E233  D0 06                  BNE SUP3
E235  A5 13                  LDA $13          ; zero: 0-4095 counts
E237  C9 10                  CMP #$10
E239  B0 16                  BCS SUREJ2
E23B  E0 09          SUP3    CPX #$09
E23D  D0 06                  BNE SUP5
E23F  A5 12                  LDA $12          ; span: not 0
E241  05 13                  ORA $13
E243  F0 0C                  BEQ SUREJ2
E245  A5 13          SUP5    LDA $13
E247  99 C1 07               STA REC+1,Y
E24A  A5 12          SUP4    LDA $12
E24C  99 C0 07               STA REC,Y
E24F  38                     SEC
E250  60                     RTS
E251  18             SUREJ2  CLC
E252  60                     RTS

; item 01: load the 9 September readout for line TARGET (0001-0004)
E253  A5 19          SULINE  LDA $19
E255  D0 FA                  BNE SUREJ2
E257  A6 18                  LDX $18
E259  F0 F6                  BEQ SUREJ2
E25B  E0 05                  CPX #$05
E25D  B0 F2                  BCS SUREJ2
E25F  BD B4 E2               LDA LINEX-1,X
E262  AA                     TAX
E263  A0 00                  LDY #$00
E265  BD B9 E2       SUL1    LDA LINES,X
E268  99 C2 07               STA REC+2,Y
E26B  E8                     INX
E26C  C8                     INY
E26D  C0 0D                  CPY #$0D
E26F  D0 F4                  BNE SUL1
E271  9C CF 07               STZ REC+$0F
E274  A9 A5                  LDA #$A5
E276  8D C0 07               STA REC
E279  A9 5A                  LDA #$5A
E27B  8D C1 07               STA REC+1
E27E  A2 0E                  LDX #$0E
E280  BD A6 E2       SUL2    LDA NAME,X
E283  9D D0 07               STA REC+$10,X
E286  CA                     DEX
E287  10 F7                  BPL SUL2
E289  A5 18                  LDA $18
E28B  09 30                  ORA #$30
E28D  8D DF 07               STA REC+$1F
E290  38                     SEC
E291  60                     RTS

; item:          -   01  02  03  04  05  06  07  08  09
E292  00 1F 0A 0C 0E 06 07 08  SUOFF   .db     $00,$1F,$0A,$0C,$0E,$06,$07,$08,$02,$04
E29A  02 04                    
; bit 7 = two bytes, bit 6 = held in binary
E29C  00 00 80 80 00 40 40 40  SUTYP   .db     $00,$00,$80,$80,$00,$40,$40,$40,$C0,$C0
E2A4  C0 C0                    
E2A6  50 52 45 53 53 20 53 54  NAME    .text "PRESS ST  LINE "
E2AE  20 20 4C 49 4E 45 20     
E2B5  00 0D 1A 27    LINEX   .db     $00,$0D,$1A,$27
; zero, span, preact, tolerance, bulk distance, ticket no., total
E2B9  7A 00 08 01 07 03 B4 00  LINES   .db $7A,$00,$08,$01,$07,$03,$B4,$00,$31,$77,$06,$29,$51 ; line 1
E2C1  31 77 06 29 51           
E2C6  96 00 05 01 06 02 A0 00  .db $96,$00,$05,$01,$06,$02,$A0,$00,$88,$01,$77,$23,$40 ; line 2
E2CE  88 01 77 23 40           
E2D3  8D 00 0B 01 08 03 B4 00  .db $8D,$00,$0B,$01,$08,$03,$B4,$00,$12,$04,$47,$86,$31 ; line 3
E2DB  12 04 47 86 31           
E2E0  71 00 0E 01 0B 04 DC 00  .db $71,$00,$0E,$01,$0B,$04,$DC,$00,$06,$52,$15,$64,$08 ; line 4
E2E8  06 52 15 64 08           

; ---------------------------------------------------------------------
; CHANGES INSIDE R4
; ---------------------------------------------------------------------
; --- Program check: sum all of E000-FFFF, not E000-EFFF
; replaces F061-F068
F061  E6 25                  INC $25
F063  D0 EE                  BNE $F053
F065  EA EA EA EA            ; NOP x 4
   R4  F061  E6 25        INC $25
   R4  F063  A5 25        LDA $25
   R4  F065  C9 F0        CMP #$F0
   R4  F067  D0 EA        BNE $F053

; --- Settings now come from U12
; replaces F0A0-F0D5
F0A0  20 D7 E0               JSR NVLOAD
F0A3  4C D6 F0               JMP $F0D6
F0A6  FF ...                ; unused, filled FF x 48
   R4  F0A0  A9 C0        LDA #$C0
   R4  F0A2  85 24        STA $24
   R4  F0A4  A9 1F        LDA #$1F
   R4  F0A6  85 25        STA $25
   R4  F0A8  20 F4 F5     JSR $F5F4
   R4  F0AB  A0 3E        LDY #$3E
   R4  F0AD  A5 26        LDA $26
   R4  F0AF  D1 24        CMP ($24),Y
   R4  F0B1  D0 16        BNE $F0C9
   R4  F0B3  C8           INY
   R4  F0B4  A5 27        LDA $27
   R4  F0B6  D1 24        CMP ($24),Y
   R4  F0B8  D0 0F        BNE $F0C9
   R4  F0BA  A0 00        LDY #$00
   R4  F0BC  B1 24        LDA ($24),Y
   R4  F0BE  C9 A5        CMP #$A5
   R4  F0C0  D0 07        BNE $F0C9
   R4  F0C2  C8           INY
   R4  F0C3  B1 24        LDA ($24),Y
   R4  F0C5  C9 5A        CMP #$5A
   R4  F0C7  F0 0D        BEQ $F0D6
   R4  F0C9  A0 3D        LDY #$3D
   R4  F0CB  B9 84 F6     LDA $F684,Y
   R4  F0CE  91 24        STA ($24),Y
   R4  F0D0  88           DEY
   R4  F0D1  10 F8        BPL $F0CB
   R4  F0D3  20 B6 F4     JSR $F4B6

; --- Serial port: 9600 baud for the SLT-80S (was 18 = 1200)
; replaces F0DE-F0DF
F0DE  A9 1E                  LDA #$1E
   R4  F0DE  A9 18        LDA #$18

; --- End of switch-on, with the SETUP key test
; replaces F0FC-F102
F0FC  20 66 E1               JSR BOOTKEY
F0FF  EA EA EA EA            ; NOP x 4
   R4  F0FC  AD 40 C0     LDA $C040
   R4  F0FF  AD 01 80     LDA $8001
   R4  F102  58           CLI

; --- Printer output
; replaces F11D-F132
F11D  4C 19 E0               JMP TXCH
F120  FF ...                ; unused, filled FF x 19
   R4  F11D  A7 0C        LAX $0C      undocumented NMOS code
   R4  F11F  C5 0B        CMP $0B
   R4  F121  F0 0F        BEQ $F132
   R4  F123  AD 01 A0     LDA $A001
   R4  F126  29 10        AND #$10
   R4  F128  F0 08        BEQ $F132
   R4  F12A  BD 00 02     LDA $0200,X
   R4  F12D  8D 00 A0     STA $A000
   R4  F130  E6 0C        INC $0C
   R4  F132  60           RTS

; --- Batch recorded: save before the ticket is built
; replaces F207-F209
F207  20 9C E0               JSR SAVTKT
   R4  F207  20 1A F5     JSR $F51A

; --- Thumbwheels. LSR $C030 reads twice on the W65C02S and would drop
; every second bit. One plain read per bit.
; replaces F30B-F31B
F30B  A0 08          F30B    LDY #$08
F30D  AD 30 C0       F30D    LDA $C030
F310  4A                     LSR A
F311  76 18                  ROR $18,X
F313  88                     DEY
F314  D0 F7                  BNE F30D
F316  E8                     INX
F317  E0 04                  CPX #$04
F319  D0 F0                  BNE F30B
F31B  60                     RTS
   R4  F30B  A0 08        LDY #$08
   R4  F30D  4E 30 C0     LSR $C030
   R4  F310  6A           ROR A
   R4  F311  88           DEY
   R4  F312  D0 F9        BNE $F30D
   R4  F314  95 18        STA $18,X
   R4  F316  E8           INX
   R4  F317  E0 04        CPX #$04
   R4  F319  D0 F0        BNE $F30B
   R4  F31B  60           RTS

; --- ZERO: R4 stored through the second image of the memory at 1FC0
; replaces F42A-F434
F42A  8D C2 07               STA $07C2
F42D  A5 06                  LDA $06
F42F  8D C3 07               STA $07C3
F432  20 A2 E0               JSR SAVBEEP
   R4  F42A  8D C2 1F     STA $1FC2
   R4  F42D  A5 06        LDA $06
   R4  F42F  8D C3 1F     STA $1FC3
   R4  F432  20 E3 F4     JSR $F4E3

; --- SPAN: thumbwheels as above, and undocumented code 87 (SAX) replaced
; replaces F43F-F456
F43F  AD 30 C0       F43F    LDA $C030
F442  4A                     LSR A
F443  66 2B                  ROR $2B
F445  66 2A                  ROR $2A
F447  88                     DEY
F448  D0 F5                  BNE F43F
F44A  A5 2B                  LDA $2B
F44C  29 3F                  AND #$3F
F44E  85 2B                  STA $2B
F450  85 15                  STA $15
F452  A5 2A                  LDA $2A
F454  85 14                  STA $14
F456  EA                     ; NOP x 1
   R4  F43F  4E 30 C0     LSR $C030
   R4  F442  66 2B        ROR $2B
   R4  F444  66 2A        ROR $2A
   R4  F446  88           DEY
   R4  F447  D0 F6        BNE $F43F
   R4  F449  A5 2B        LDA $2B
   R4  F44B  A2 3F        LDX #$3F
   R4  F44D  87 2B        SAX $2B      undocumented NMOS code
   R4  F44F  A5 2A        LDA $2A
   R4  F451  85 14        STA $14
   R4  F453  A5 2B        LDA $2B
   R4  F455  85 15        STA $15

; --- SPAN: store in the working copy and save
; replaces F4A8-F4B2
F4A8  8D C4 07               STA $07C4
F4AB  A5 15                  LDA $15
F4AD  8D C5 07               STA $07C5
F4B0  4C A2 E0               JMP SAVBEEP
   R4  F4A8  8D C4 1F     STA $1FC4
   R4  F4AB  A5 15        LDA $15
   R4  F4AD  8D C5 1F     STA $1FC5
   R4  F4B0  4C E3 F4     JMP $F4E3

; --- Old /PFAIL routine removed (it added the check figure without
; clearing decimal mode, see report section 6)
; replaces F60B-F622
F60B  4C 30 E1               JMP PFNMI
F60E  FF ...                ; unused, filled FF x 21
   R4  F60B  A9 C0        LDA #$C0
   R4  F60D  85 24        STA $24
   R4  F60F  A9 07        LDA #$07
   R4  F611  85 25        STA $25
   R4  F613  20 F4 F5     JSR $F5F4
   R4  F616  A5 26        LDA $26
   R4  F618  8D FE 07     STA $07FE
   R4  F61B  A5 27        LDA $27
   R4  F61D  8D FF 07     STA $07FF
   R4  F620  4C 20 F6     JMP $F620

; --- 10 ms tick: undocumented code C7 (DCP) replaced
; replaces F634-F63B
F634  A5 03                  LDA $03
F636  F0 04                  BEQ $F63C
F638  C6 03                  DEC $03
F63A  EA EA                  ; NOP x 2
   R4  F634  A9 FF        LDA #$FF
   R4  F636  C7 03        DCP $03      undocumented NMOS code
   R4  F638  D0 02        BNE $F63C
   R4  F63A  E6 03        INC $03

; --- Converter read: undocumented code AF (LAX) replaced
; replaces F66C-F674
F66C  AD 11 C0               LDA $C011
F66F  85 07                  STA $07
F671  29 0F                  AND #$0F
F673  85 06                  STA $06
   R4  F66C  AF 11 C0     LAX $C011      undocumented NMOS code
   R4  F66F  29 0F        AND #$0F
   R4  F671  85 06        STA $06
   R4  F673  86 07        STX $07

; --- Check figure and vectors
; replaces FFF4-FFF7
FFF4  5C F0 A3 0F            .db $00,$00,$00,$00   ; filled in by the assembler
   R4  FFF4  93 85 6C 7A  .db

; replaces FFFA-FFFB
FFFA  30 E1                  .dw PFNMI
   R4  FFFA  0B F6        .db



SYMBOLS
LASTT   0035  NVTRY   0036  SEQA    0037  SEQB    0038  REC     07C0
RECSEQ  07E0  NVA     2000  PORTB   8000  T1CH    8005  PORTA   800F
ACIAD   A000  TXCH    E019  TX1     E030  TXRET   E041  NVSAVE  E042
NVS0    E067  NVS1    E06D  NVS2    E078  NVS3    E087  NVSBAD  E092
SAVTKT  E09C  SAVBEEP E0A2  NVCHK   E0A8  NVCBAD  E0D5  NVLOAD  E0D7
NVL1    E0EA  NVL2    E0F5  NVL3    E105  NVLB    E109  NVLA    E10D
NVLCPY  E10F  NVL4    E113  NVNONE  E11C  NVL5    E11E  PFNMI   E130
PF1     E13A  PF2     E13C  PF3     E147  PF4     E14A  PF5     E14C
PF6     E159  BOOTKEY E166  SETUP   E176  SU1     E178  SUBLNK  E18E
SU3     E192  SU2     E198  SU4     E1B0  SUREJ   E1BE  SUITEM  E1C5
SUNO    E1CF  SUGET   E1D1  SUG1    E1E2  SUG2    E1F0  SUG3    E1FA
SUG9    E203  SUPUT   E204  SUP1    E223  SUP2    E231  SUP3    E23B
SUP5    E245  SUP4    E24A  SUREJ2  E251  SULINE  E253  SUL1    E265
SUL2    E280  SUOFF   E292  SUTYP   E29C  NAME    E2A6  LINEX   E2B5
LINES   E2B9  COLD    F028  WHEELS  F306  F30B    F30B  F30D    F30D
BCDBIN  F31C  BINBCD  F38D  TWODIG  F413  F43F    F43F  E05SUB  F4B6
SHOWER  F4B8  BEEP    F4E3  DELAY   F509  TICKET  F51A  CKSUM   F5F4
```

## BC40T.PLD

[Open the file](output/BC40T.PLD) · PLD file, 4 KB

```
Name      BC40T ;
PartNo    U10 ;
Date      09/15/2026 ;
Revision  01 ;
Designer  (enter at release) ;
Company   Rampart Legacy Controls ;
Assembly  CPU-2R processor card for BC-40 ;
Location  U10 ;
Device    g22v10 ;

/* ------------------------------------------------------------------ */
/* Part: ATF22V10C-15PU, 24-pin DIP, 0.3 in.  Compile with WinCUPL.   */
/*                                                                    */
/* 1. Divides 14.7456 MHz by 16. One 921.6 kHz cycle = 16 counts of   */
/*    67.8 ns, numbered 0 to 15.                                      */
/* 2. Bus phase 2 is high for counts 6-13, processor clock for 8-15.  */
/*    Every device on the bus therefore finishes its transfer two     */
/*    counts (136 ns) before the processor lets go of the bus.        */
/* 3. Gate registers C020/C021 on the GD-2 card load only on two      */
/*    write cycles in succession. The W65C02S writes once. When a     */
/*    read-modify-write instruction (/ML low) writes to C020-C02F,    */
/*    the processor clock is held high for one extra bus cycle, so    */
/*    the GD-2 sees the write twice. A plain store is NOT doubled,    */
/*    which keeps the protection against a runaway program.           */
/* 4. Settings memory select: only in 2000-3FFF, only in phase 2,     */
/*    never in reset, and for writes only when the program has set    */
/*    NVWEN (U2 PB4).                                                 */
/* ------------------------------------------------------------------ */

/* inputs */
PIN  1 = CLK   ;   /* 14.7456 MHz from Y1                */
PIN  2 = A15   ;
PIN  3 = A14   ;
PIN  4 = A13   ;
PIN  5 = A7    ;
PIN  6 = A6    ;
PIN  7 = A5    ;
PIN  8 = A4    ;
PIN  9 = RW    ;   /* U1-34, high = read                 */
PIN 10 = !ML   ;   /* U1-5, low in read-modify-write     */
PIN 11 = NVWEN ;   /* U2-14, high = allow writes to U12  */
PIN 13 = !RES  ;   /* low in reset                       */

/* outputs */
PIN 14 = !RD   ;   /* low = processor reads              */
PIN 15 = !MWR  ;   /* memory write strobe                */
PIN 16 = !NVCE ;   /* U12 select                         */
PIN 17 = !CPHI ;   /* processor clock, inverted by U11   */
PIN 18 = !BPH  ;   /* bus phase 2, inverted by U11       */
PIN 19 = HOLD  ;   /* second half of a doubled write     */
PIN 20 = Q3    ;   /* 921.6 kHz                          */
PIN 21 = Q2    ;   /* 1.8432 MHz to U3 through U11       */
PIN 22 = Q1    ;
PIN 23 = Q0    ;

/* divider */
Q0.d = !Q0 ;
Q1.d = Q1 & !Q0  #  !Q1 & Q0 ;
Q2.d = Q2 & !Q1  #  Q2 & !Q0  #  !Q2 & Q1 & Q0 ;
Q3.d = Q3 & !Q2  #  Q3 & !Q1  #  Q3 & !Q0  #  !Q3 & Q2 & Q1 & Q0 ;

/* bus phase 2: set at the end of count 5, cleared at the end of 13 */
BPH.d = !Q3 & Q2 & Q0          /* 5, 7    */
      #  !Q3 & Q2 & Q1         /* 6, 7    */
      #  Q3 & !Q2              /* 8 to 11 */
      #  Q3 & Q2 & !Q1 & !Q0 ; /* 12      */

/* doubled write: HOLD changes only at the end of count 13, while Q3 is high */
GATEWR = A15 & A14 & !A13 & !A7 & !A6 & A5 & !A4 & !RW & ML ;
HOLD.d = HOLD & !Q3  #  HOLD & !Q2  #  HOLD & Q1  #  HOLD & !Q0
      #  !HOLD & GATEWR & Q3 & Q2 & !Q1 & Q0 ;

/* processor clock */
CPHI = Q3 # HOLD ;

/* strobes */
RD   = RW ;
MWR  = !RW & BPH ;
NVCE = !A15 & !A14 & A13 & Q3 & !RES & RW
     # !A15 & !A14 & A13 & Q3 & !RES & NVWEN ;

/* registers: no reset or preset, output drivers always on */
Q0.ar = 'b'0 ;    Q0.sp = 'b'0 ;    Q0.oe = 'b'1 ;
Q1.ar = 'b'0 ;    Q1.sp = 'b'0 ;    Q1.oe = 'b'1 ;
Q2.ar = 'b'0 ;    Q2.sp = 'b'0 ;    Q2.oe = 'b'1 ;
Q3.ar = 'b'0 ;    Q3.sp = 'b'0 ;    Q3.oe = 'b'1 ;
BPH.ar = 'b'0 ;   BPH.sp = 'b'0 ;   BPH.oe = 'b'1 ;
HOLD.ar = 'b'0 ;  HOLD.sp = 'b'0 ;  HOLD.oe = 'b'1 ;
```

## CPU-2R\_connections\_and\_parts.xlsx

[Open the file](output/CPU-2R_connections_and_parts.xlsx) · Excel workbook, 47 KB

**Sheet: Connection list**

| CPU-2R processor card, connection list, rev A |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One row per pin. Every pin of every part appears once: 103 nets, 528 pins, 377 point-to-point wires. Open pins are at the end. |   |   |   |   |   |   |
| Same layout as the CPU-2 list of 10 September. Wire the pins of one net in any order, except GND and +5V, which need heavy bus wire or planes. |   |   |   |   |   |   |
| Net | Ref | Pin | Pin name | Part | Wired | Buzzed |
| A0 | U1 | 9 | A0 | W65C02S6TPG-14 |   |   |
| A0 | U4 | 10 | A0 | AS6C6264-55PCN |   |   |
| A0 | U7 | 10 | A0 | AT28C64B-15PU |   |   |
| A0 | U12 | 10 | A0 | FM18W08-SG on LCQT-SOIC28 |   |   |
| A0 | U2 | 38 | RS0 | W65C22S6TPG-14 |   |   |
| A0 | U3 | 13 | RS0 | W65C51N6TPG-14 |   |   |
| A0 | U8 | 2 | 1A1 | SN74LS244N |   |   |
| A1 | U1 | 10 | A1 | W65C02S6TPG-14 |   |   |
| A1 | U4 | 9 | A1 | AS6C6264-55PCN |   |   |
| A1 | U7 | 9 | A1 | AT28C64B-15PU |   |   |
| A1 | U12 | 9 | A1 | FM18W08-SG on LCQT-SOIC28 |   |   |
| A1 | U2 | 37 | RS1 | W65C22S6TPG-14 |   |   |
| A1 | U3 | 14 | RS1 | W65C51N6TPG-14 |   |   |
| A1 | U8 | 4 | 1A2 | SN74LS244N |   |   |
| A2 | U1 | 11 | A2 | W65C02S6TPG-14 |   |   |
| A2 | U4 | 8 | A2 | AS6C6264-55PCN |   |   |
| A2 | U7 | 8 | A2 | AT28C64B-15PU |   |   |
| A2 | U12 | 8 | A2 | FM18W08-SG on LCQT-SOIC28 |   |   |
| A2 | U2 | 36 | RS2 | W65C22S6TPG-14 |   |   |
| A2 | U8 | 6 | 1A3 | SN74LS244N |   |   |
| A3 | U1 | 12 | A3 | W65C02S6TPG-14 |   |   |
| A3 | U4 | 7 | A3 | AS6C6264-55PCN |   |   |
| A3 | U7 | 7 | A3 | AT28C64B-15PU |   |   |
| A3 | U12 | 7 | A3 | FM18W08-SG on LCQT-SOIC28 |   |   |
| A3 | U2 | 35 | RS3 | W65C22S6TPG-14 |   |   |
| A3 | U8 | 8 | 1A4 | SN74LS244N |   |   |
| A4 | U1 | 13 | A4 | W65C02S6TPG-14 |   |   |
| A4 | U4 | 6 | A4 | AS6C6264-55PCN |   |   |
| A4 | U7 | 6 | A4 | AT28C64B-15PU |   |   |
| A4 | U12 | 6 | A4 | FM18W08-SG on LCQT-SOIC28 |   |   |
| A4 | U8 | 11 | 2A1 | SN74LS244N |   |   |
| A4 | U10 | 8 | A4 | ATF22V10C-15PU |   |   |
| A5 | U1 | 14 | A5 | W65C02S6TPG-14 |   |   |
| A5 | U4 | 5 | A5 | AS6C6264-55PCN |   |   |
| A5 | U7 | 5 | A5 | AT28C64B-15PU |   |   |
| A5 | U12 | 5 | A5 | FM18W08-SG on LCQT-SOIC28 |   |   |
| A5 | U8 | 13 | 2A2 | SN74LS244N |   |   |
| A5 | U10 | 7 | A5 | ATF22V10C-15PU |   |   |
| A6 | U1 | 15 | A6 | W65C02S6TPG-14 |   |   |
| A6 | U4 | 4 | A6 | AS6C6264-55PCN |   |   |
| A6 | U7 | 4 | A6 | AT28C64B-15PU |   |   |
| A6 | U12 | 4 | A6 | FM18W08-SG on LCQT-SOIC28 |   |   |
| A6 | U8 | 15 | 2A3 | SN74LS244N |   |   |
| A6 | U10 | 6 | A6 | ATF22V10C-15PU |   |   |
| A7 | U1 | 16 | A7 | W65C02S6TPG-14 |   |   |
| A7 | U4 | 3 | A7 | AS6C6264-55PCN |   |   |
| A7 | U7 | 3 | A7 | AT28C64B-15PU |   |   |
| A7 | U12 | 3 | A7 | FM18W08-SG on LCQT-SOIC28 |   |   |
| A7 | U8 | 17 | 2A4 | SN74LS244N |   |   |
| A7 | U10 | 5 | A7 | ATF22V10C-15PU |   |   |
| A8 | U1 | 17 | A8 | W65C02S6TPG-14 |   |   |
| A8 | U4 | 25 | A8 | AS6C6264-55PCN |   |   |
| A8 | U7 | 25 | A8 | AT28C64B-15PU |   |   |
| A8 | U12 | 25 | A8 | FM18W08-SG on LCQT-SOIC28 |   |   |
| A9 | U1 | 18 | A9 | W65C02S6TPG-14 |   |   |
| A9 | U4 | 24 | A9 | AS6C6264-55PCN |   |   |

… (472 more rows in the original file)

**Sheet: By part**

| CPU-2R, the same connections in order of part and pin |   |   |   |   |
|---|---|---|---|---|
| For checking with a meter from each socket. Generated from the connection list, so the two sheets agree. |   |   |   |   |
| Ref | Pin | Pin name | Net | Goes to |
| U1 | 1 | /VP | no connection |   |
| U1 | 2 | RDY | RDY | R3-1 |
| U1 | 3 | PHI1O | no connection |   |
| U1 | 4 | /IRQ | /IRQ | P1-27, R1-1, D1-A |
| U1 | 5 | /ML | /ML | U10-10 |
| U1 | 6 | /NMI | /PFAIL | P1-28, U2-4, R2-1 |
| U1 | 7 | SYNC | no connection |   |
| U1 | 8 | VDD | +5V | bus (65 pins) |
| U1 | 9 | A0 | A0 | U4-10, U7-10, U12-10, U2-38, U3-13, U8-2 |
| U1 | 10 | A1 | A1 | U4-9, U7-9, U12-9, U2-37, U3-14, U8-4 |
| U1 | 11 | A2 | A2 | U4-8, U7-8, U12-8, U2-36, U8-6 |
| U1 | 12 | A3 | A3 | U4-7, U7-7, U12-7, U2-35, U8-8 |
| U1 | 13 | A4 | A4 | U4-6, U7-6, U12-6, U8-11, U10-8 |
| U1 | 14 | A5 | A5 | U4-5, U7-5, U12-5, U8-13, U10-7 |
| U1 | 15 | A6 | A6 | U4-4, U7-4, U12-4, U8-15, U10-6 |
| U1 | 16 | A7 | A7 | U4-3, U7-3, U12-3, U8-17, U10-5 |
| U1 | 17 | A8 | A8 | U4-25, U7-25, U12-25 |
| U1 | 18 | A9 | A9 | U4-24, U7-24, U12-24 |
| U1 | 19 | A10 | A10 | U4-21, U7-21, U12-21 |
| U1 | 20 | A11 | A11 | U4-23, U7-23, U12-23 |
| U1 | 21 | VSS | GND | bus (63 pins) |
| U1 | 22 | A12 | A12 | U4-2, U7-2, U12-2 |
| U1 | 23 | A13 | A13 | U5-1, U10-4 |
| U1 | 24 | A14 | A14 | U5-2, U10-3 |
| U1 | 25 | A15 | A15 | U5-3, U10-2 |
| U1 | 26 | D7 | D7 | U16-12, U17-9 |
| U1 | 27 | D6 | D6 | U16-13, U17-8 |
| U1 | 28 | D5 | D5 | U16-14, U17-7 |
| U1 | 29 | D4 | D4 | U16-15, U17-6 |
| U1 | 30 | D3 | D3 | U16-16, U17-5 |
| U1 | 31 | D2 | D2 | U16-17, U17-4 |
| U1 | 32 | D1 | D1 | U16-18, U17-3 |
| U1 | 33 | D0 | D0 | U16-19, U17-2 |
| U1 | 34 | R/W | RW | U2-22, U3-28, U10-9, U17-19, U9-4 |
| U1 | 35 | NC | no connection |   |
| U1 | 36 | BE | +5V | bus (65 pins) |
| U1 | 37 | PHI2 | CPHI2 | U11-2 |
| U1 | 38 | /SO | /SO | R4-1 |
| U1 | 39 | PHI2O | no connection |   |
| U1 | 40 | /RES | /RES | U13-5, R6-1, U2-34, U3-4, U10-13, U9-8 |
| U2 | 1 | VSS | GND | bus (63 pins) |
| U2 | 2 | PA0 | AUTO | P1-34, R11-1 |
| U2 | 3 | PA1 | PRRDY | U11-10 |
| U2 | 4 | PA2 | /PFAIL | P1-28, U1-6, R2-1 |
| U2 | 5 | PA3 | VIAUNUSED | U2-6, U2-7, U2-8, U2-9, U2-18, U2-19, U2-39, R9-1 |
| U2 | 6 | PA4 | VIAUNUSED | U2-5, U2-7, U2-8, U2-9, U2-18, U2-19, U2-39, R9-1 |
| U2 | 7 | PA5 | VIAUNUSED | U2-5, U2-6, U2-8, U2-9, U2-18, U2-19, U2-39, R9-1 |
| U2 | 8 | PA6 | VIAUNUSED | U2-5, U2-6, U2-7, U2-9, U2-18, U2-19, U2-39, R9-1 |
| U2 | 9 | PA7 | VIAUNUSED | U2-5, U2-6, U2-7, U2-8, U2-18, U2-19, U2-39, R9-1 |
| U2 | 10 | PB0 | HORN | P1-30 |
| U2 | 11 | PB1 | RUN | P1-31 |
| U2 | 12 | PB2 | JOG | P1-32 |
| U2 | 13 | PB3 | FAULT | P1-33 |
| U2 | 14 | PB4 | NVWEN | U10-11, R8-1 |
| U2 | 15 | PB5 | no connection |   |
| U2 | 16 | PB6 | no connection |   |
| U2 | 17 | PB7 | no connection |   |

… (471 more rows in the original file)

**Sheet: Parts list**

| CPU-2R, parts list for one card, rev A |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Prices, stock and lead times from C. Stevens' list of 11 September 2026. Order by 2 October for delivery by 23 October. |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Part number | Maker | Description | Package | Qty per card | Unit USD | Line USD | Qty for 6 cards | Stock 11 Sep | Lead time | Note |
| U1 | W65C02S6TPG-14 | Western Design Center | 8-bit microprocessor | DIP-40 | 1 | 9.95 | 9.95 | 6 | 212 | 1 wk | Not interchangeable with the R6502: pin 1 is an output here and is grounded on CPU-2 |
| U2 | W65C22S6TPG-14 | Western Design Center | Versatile interface adapter | DIP-40 | 1 | 9.25 | 9.25 | 6 | 96 | 1 wk |   |
| U3 | W65C51N6TPG-14 | Western Design Center | Asynchronous serial interface | DIP-28 | 1 | 9.1 | 9.1 | 6 | 61 | 1 wk |   |
| U4 | AS6C6264-55PCN | Alliance Memory | SRAM 8K x 8 | DIP-28 0.6 in | 1 | 3.15 | 3.15 | 6 | 340 | 1 wk | Work memory |
| U5 | SN74HCT138N | Texas Instruments | 3-to-8 decoder | DIP-16 | 1 | 0.71 | 0.71 | 6 | 800 | 1 wk | HCT, not LS: drives U2 |
| U6 | SN74LS245N | Texas Instruments | Octal transceiver | DIP-20 | 1 | 1.1 | 1.1 | 6 | 640 | 1 wk | Backplane data, as CPU-2 |
| U7 | AT28C64B-15PU | Microchip | EEPROM 8K x 8 | DIP-28 0.6 in | 1 | 6.85 | 6.85 | 6 | 233 | 1 wk | Burn with BC40\_R5.bin. Label "BC-40 R5, sum F05C" |
| U8, U9 | SN74LS244N | Texas Instruments | Octal buffer | DIP-20 | 2 | 1.05 | 2.1 | 12 | 655 | 1 wk | Backplane address and control, as CPU-2 |
| U10 | ATF22V10C-15PU | Microchip | Programmable logic, 10 macrocells | DIP-24 0.3 in | 1 | 4.25 | 4.25 | 6 | 134 | 1 wk | Program from BC40T.PLD. Label "BC40T 01" |
| U11 | SN74HCT14N | Texas Instruments | Hex Schmitt inverter | DIP-14 | 1 | 0.6 | 0.6 | 6 | 690 | 1 wk |   |
| U12 | FM18W08-SG | Infineon | FRAM nonvolatile memory 32K x 8 | SOIC-28 | 1 | 17.2 | 17.2 | 6 | 145 | 1 wk | Settings memory. Soldered to the adapter below, then plugs in as one piece. Alternate: FM1808-70-PG directly in the socket |
| U12 | LCQT-SOIC28 | Aries | SOIC-28 to DIP-28 0.6 in adapter | DIP-28 pins | 1 | 6.3 | 6.3 | 6 | 60 | 1 wk | Adapter, one SOIC soldered on |
| U13 | TL7705ACP | Texas Instruments | Supply supervisor, 4.55 V | DIP-8 | 1 | 1.2 | 1.2 | 6 | 260 | 1 wk |   |
| U14 | MC1488N | Texas Instruments | Quad RS-232 driver | DIP-14 | 1 | 0.85 | 0.85 | 6 | 300 | 1 wk |   |
| U15 | MC1489AN | Texas Instruments | Quad RS-232 receiver | DIP-14 | 1 | 0.8 | 0.8 | 6 | 320 | 1 wk |   |
| U16 | SN74HCT573N | Texas Instruments | Octal transparent latch | DIP-20 | 1 | 0.95 | 0.95 | 6 | 510 | 1 wk |   |
| U17 | SN74HCT245N | Texas Instruments | Octal transceiver | DIP-20 | 1 | 0.92 | 0.92 | 6 | 900 | 1 wk | HCT, not LS: drives U2 |
| Y1 | ECS-2100A-147.4 | ECS | Oscillator, 14.7456 MHz | DIP-14 can | 1 | 2.4 | 2.4 | 6 | 120 | 1 wk | In a 14-pin socket |
| D1 | BAT85 | Nexperia | Schottky diode, 200 mA | DO-35 | 1 | 0.14 | 0.14 | 6 | 1500 | stock | Cathode to U2-21 |
| XU1, XU2 | 110-43-640-41 | Mill-Max | Socket, 40 pin, machined | DIP-40 | 2 | 3.1 | 6.2 | 12 | 150 | stock |   |
| XU3, XU4, XU7, XU12 | 110-43-628-41 | Mill-Max | Socket, 28 pin 0.6 in, machined | DIP-28 | 4 | 2.3 | 9.2 | 24 | 220 | stock | Mark sockets U4, U7, U12 clearly: same size, different chips |
| XU10 | 110-43-324-41 | Mill-Max | Socket, 24 pin 0.3 in, machined | DIP-24 | 1 | 1.95 | 1.95 | 6 | 140 | stock |   |
| XU6, XU8, XU9, XU16, XU17 | 110-43-320-41 | Mill-Max | Socket, 20 pin, machined | DIP-20 | 5 | 1.6 | 8 | 30 | 300 | stock |   |
| XU5 | 110-43-316-41 | Mill-Max | Socket, 16 pin, machined | DIP-16 | 1 | 1.3 | 1.3 | 6 | 250 | stock |   |
| XU11, XU14, XU15, XY1 | 110-43-314-41 | Mill-Max | Socket, 14 pin, machined | DIP-14 | 4 | 1.15 | 4.6 | 24 | 260 | stock |   |
| XU13 | 110-43-308-41 | Mill-Max | Socket, 8 pin, machined | DIP-8 | 1 | 0.7 | 0.7 | 6 | 180 | stock |   |
| C2-C19 | K104K15X7RF5TL2 | Vishay | Capacitor, 100 nF 50 V X7R | radial | 18 | 0.09 | 1.62 | 108 | 5000 | stock | C2 reference, the rest one per chip |
| C1, C21, C22 | T350A105K035AT | KEMET | Capacitor, 1 uF 35 V tantalum | radial | 3 | 0.64 | 1.92 | 18 | 310 | stock | Watch polarity. C22 + goes to GND |
| C20 | ECA-1CM470 | Panasonic | Capacitor, 47 uF 16 V | radial | 1 | 0.16 | 0.16 | 6 | 600 | stock |   |
| R1-R6, R20, R21 | CFR-25JB-52-3K3 | Yageo | Resistor, 3.3k 1/4 W | axial | 8 | 0.02 | 0.16 | 48 | 3000 | stock | 3.3k |
| R7-R19 | CFR-25JB-52-10K | Yageo | Resistor, 10k 1/4 W | axial | 13 | 0.02 | 0.26 | 78 | 3000 | stock | 10k. "Other values same price" line of the list |
| J2 | 302-S101 | On Shore | Header, 10 way shrouded | through hole | 1 | 0.48 | 0.48 | 6 | 190 | stock |   |
| Total, listed parts |   |   |   |   |   |   | 114.37 |   |   |   | Six cards: USD 686.22 |
| Board | not on the list |   | Blank card 9.50 x 6.00 in with 44-way gold fingers, 0.156 in pitch, hand wired |   | 1 |   |   | 6 |   |   | Needs a source and a price before 2 October. Not in the total. Keep wire and solder side clear of the next card |

## CPU-2R\_design\_report.docx

[Open the file](output/CPU-2R_design_report.docx) · Word document, 357 KB

Design report for Mason Montgomery, Press Street Bulk Coffee Terminal. Job 2631, September 2026.

#### 1. Summary

The CPU-2R plugs into the CPU-2 slot and runs the BC-40 program with the changes it needs for new parts and the new printer. The other five cards, the backplane, the panel and the printer cable stay as they are. Batches run through the same steps, and the ticket is the same.

- **No battery.** Settings, totals and ticket numbers sit in a memory chip (FRAM) that holds its contents without power. It is rated for more than 10 million times the wear 15 years of batches will give it.

- **Every chip is in a socket**, and every part on the card is new stock on Cheryl’s list. The bare board itself is not on the list and still needs a source.

- **USD 114.37 of listed parts per card**, USD 686 for six. All are in stock or one week out, so orders placed by October 2 make October 23.

- **The processor keeps its present speed.** A faster one would not tighten the batch weights. Section 2 is the answer for Paul.

- **The E05 fault has a cause besides the battery.** The old program can spoil its own settings check during a power cut. The new card removes the fault (section 6).

The design has been checked by simulation, described in section 7. No hardware exists yet, so the bench and frame tests in section 8 come before any coffee.

##### Two decisions for you

- **Line 4 first?** Its frame is idle and its other five cards test good. I recommend running the first card there for the frame tests, then moving it to line 3 for the weekend of November 14 as you asked. If it passes, you could instead leave it in line 4, get that line back, and put the second card in line 3.

- **Line 4 sooner?** Dwight found that only its processor chip had failed. One of the used R6502AP chips on Cheryl’s list (USD 24, two weeks) in that socket would probably bring line 4 back on the old card within a month. It breaks your new-parts rule and the old card’s battery is leaking, so treat it as a stopgap only.

#### 2. Would a faster processor tighten the weights?

**Short answer for Paul: no. It would be worth about 0.02 lb on a 2,205 lb batch.**

In Dwight’s recording of line 3, the small gate was told to shut 1.85 thousandths of a second after the scale finished a weighing. At 9 lb per second, 0.017 lb runs in that time. That is all a faster processor could save. These are the things that set the spread:

| **What**                                   | **Line 3 figure**             | **Coffee at dribble feed**     |
|--------------------------------------------|-------------------------------|--------------------------------|
| Processor, end of weighing to gate command | 1.85 ms                       | 0.017 lb                       |
| Scale card gives a new weight              | every 133 ms (7.5 per second) | up to 1.2 lb                   |
| Smallest step the scale card can show      | 1 count                       | 1.04 lb                        |
| One jog at the present JOG setting of 25   | 0.25 s                        | about 2.3 lb                   |
| Tolerance setting                          | 3 lb                          | accepts anything from 2,202 up |

The lowest weight seen, 2,202 lb, is exactly target less tolerance. The scatter above it is mostly the size of the last jog. I ran 40,000 batches through a simple model of line 3. Scatter (standard deviation) was 0.60 lb with the present processor and 0.60 lb with an infinitely fast one. It was 0.40 lb with the JOG wheels at 15.

**What to try instead, starting this week on the old card:** set line 3’s JOG wheels to 15 and compare 40 tickets with Dwight’s 40. Expect about one more jog per batch, under 2 seconds. Once the new card is in, PREACT can also come down from 8 a pound at a time to save jogs, and TOLERANCE from 3 to 2 to raise the low end. Today those two cannot be changed from the panel. On the new card they can (section 6). The model has less scatter than the real hopper, so trust the tickets over my figures.

#### 3. How the card works

(picture)

Figure 1. Main data paths. The address lines from U1 are not drawn.

Chip numbers match CPU-2 wherever the job is the same, so U7 is still the program and U2 is still the timer and lamp chip.

**Clock.** Y1 runs at 14.7456 MHz. U10 divides it by 16 to give the same 921.6 kHz the backplane has today, and by 8 to give 1.8432 MHz for the printer port. U10 makes two versions of the 921.6 kHz clock. The processor’s version ends 136 ns after the one everything else uses, which is what gives the old cards their data hold time.

**Data.** The processor writes through U17 and reads through U16. U16 freezes the incoming data when phase 2 ends, so the processor still sees it after the addressed card has let go. Both chips also give the new processor the full 5 V logic levels it needs. The old cards and the memory chips only promise 2.4 V.

**Gates.** The GD-2 loads a gate register only when it sees two writes in succession. The old processor did this by accident of its design: instructions such as INC wrote twice. The new one writes once, and on it no gate would ever open. U10 watches for that class of instruction writing to C020-C02F, and stretches the write over two backplane cycles. An ordinary store is not stretched, so a runaway program is as unlikely to open a gate as it is today.

**Settings memory.** U12 is selected only in its own address range and never in reset. It accepts a write only while the program holds an unlock line (U2 pin 14) high, about 1 ms per batch.

**Reset.** U13 holds the whole frame in reset below 4.55 V and for about 13 ms after power returns. The old card had a resistor and capacitor, which did not act on a sagging supply.

| **Address** | **Device**              | **Note**                                       |
|-------------|-------------------------|------------------------------------------------|
| 0000-1FFF   | U4 work memory, 8K      | CPU-2 had 2K here, repeated four times         |
| 2000-3FFF   | U12 settings memory     | First 8K of 32K. Two 64-byte copies are used   |
| 4000-7FFF   | open                    | reads FF                                       |
| 8000-9FFF   | U2 timers and port pins | 16 registers                                   |
| A000-BFFF   | U3 printer port         | 4 registers                                    |
| C000-DFFF   | backplane cards         | as today                                       |
| E000-FFFF   | U7 program, 8K          | R4 code stays at F000-FFFF, new code from E000 |

#### 4. Choices and reasons

| **Choice**                                     | **Why**                                                                                                                                                               | **Passed over**                                                                                                                                                                                            |
|------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Processor** W65C02S, DIP                     | The only new 6502-family chip on the list that fits a socket. Runs the existing program apart from the items in section 6.                                            | R6502AP: used pulls. MOS 6502A: none. The QFP version cannot be socketed.                                                                                                                                  |
| **Speed** 921.6 kHz                            | No gain from more (section 2). The old cards are specified for 1.0 to 1.25 microsecond cycles, and the jog and settle times are counted in processor cycles.          | 1, 4 or 14.7 MHz                                                                                                                                                                                           |
| **Settings** FM18W08 FRAM on a plug-in adapter | No battery, no write delay, rated 1E14 cycles. 900 batches a day for 15 years is 4.9 million saves, under 10 million cycles on the busiest byte. Still in production. | DS1225 and DS1230: battery inside, 10-year rating. AT28C64B: 1E5 writes, worn out in under 8 months even with two copies. FM1808: discontinued, 24 left, but fits the same socket and works as a fallback. |
| **Work memory** AS6C6264                       | Keeps the constant traffic of the running program off the settings chip.                                                                                              | Using the FRAM for both                                                                                                                                                                                    |
| **Program** AT28C64B                           | Fills E000-FFFF exactly and fits a listed 28-pin socket.                                                                                                              | SST39SF010A: 32 pins, and there is no 32-pin socket on the list                                                                                                                                            |
| **Printer port** W65C51N, 9600 baud            | Only new serial chip in stock that fits a socket. Two faults to work round, see section 6.                                                                            | UARTs: none available. R6551AP: used pulls                                                                                                                                                                 |
| **Backplane drivers** LS244, LS245             | Same parts and drive strength as now, so the full frame sees what it sees today.                                                                                      | HCT: a quarter of the drive current                                                                                                                                                                        |
| **CPU-side chips** HCT                         | The processor and U2 need at least 3.5 V for a high. HCT gives nearly 5 V. LS does not promise it.                                                                    | LS245 as a "direct match" in that position                                                                                                                                                                 |
| **U2 interrupt** through diode D1              | The new U2 drives its interrupt pin high as well as low. Wired straight to /IRQ it would fight the panel card.                                                        | W65C22N, the open-drain type: 26 weeks                                                                                                                                                                     |
| **Reset** TL7705A                              | Acts at 4.55 V, and comes in a DIP that can be socketed.                                                                                                              | DS1813: good part, but no socket for it                                                                                                                                                                    |
| **RS-232** MC1488 / 1489                       | Same parts, ±12 V already on the backplane, same cable.                                                                                                               | MAX232: needs four more capacitors                                                                                                                                                                         |

**What lasts and what does not.** The settings chip is comfortable for 15 years. The program chip U7 is rated to hold its program for 10. The controller checks it at every switch-on and shows E03 if a bit is lost. Keep a burned spare U7 with the two spare cards and plan to change all U7s in 2034.

**If a card fails later,** move U12 from the dead card to the spare. The line’s settings, total and ticket number go with it, and no setup is needed.

#### 5. Bus timing

All figures are at the card connector, against section 3.2 of the SM-40 manual. Chip delays are the maximums on Cheryl’s list. Where the list has none, I allowed 25 ns for U10’s clocked outputs through logic, 10 ns direct, and 40 ns for U11. Minimum delays are taken as zero.

| **No.** | **Parameter**                           | **Manual, ns** | **CPU-2R, ns**              | **Margin** |
|---------|-----------------------------------------|----------------|-----------------------------|------------|
| 1       | Cycle time                              | 1000 to 1250   | 1085                        | inside     |
| 2       | Phase 2 high                            | 430 min        | 474 min (542 nominal)       | 44         |
| 3       | Address, R/W valid before phase 2 rises | 150 min        | 294 min                     | 144        |
| 3       | /IOSEL valid before phase 2 rises       | 150 min        | 258 min                     | 108        |
| 4       | Address, R/W, /IOSEL hold after phase 2 | 0 min          | 78 min                      | 78         |
| 5       | Write data valid before phase 2 falls   | 200 min        | 283 min                     | 83         |
| 6       | Write data hold after phase 2           | 30 min         | 78 min                      | 48         |
| 7       | Read data valid after phase 2 rises     | 380 max        | 442 allowed                 | 62         |
| 8       | Read data held by card after phase 2    | 10 min, 90 max | 0 needed (U16 closes first) | 10         |

Wired the simple way, with one clock for processor and bus, rows 4 and 6 would fail. The new processor holds its outputs for only 10 ns, against 30 ns for the old one, and the backplane needs 30. Ending phase 2 two counts early fixes both.

(picture)

Figure 2. Backplane cycles, to scale. Numbers in brackets are the manual’s.

**On the card:**

| **Item**                                   | **Needs**             | **Gets**                                                                                            |
|--------------------------------------------|-----------------------|-----------------------------------------------------------------------------------------------------|
| Program U7, address to data                | 150 ns access         | data ready at 281 ns, taken at 949 ns                                                               |
| Work memory U4, address to data            | 55 ns access          | data ready at 150 ns, taken at 949 ns                                                               |
| Settings U12, select to data               | 70 ns access          | data ready at 638 ns, taken at 949 ns                                                               |
| Settings U12, select high between accesses | 60 ns                 | 517 ns. The select is tied to phase 2 because this chip needs a fresh falling edge for every access |
| Memory write, data setup and hold          | 25 ns or so, and 0 ns | 295 ns and 121 ns                                                                                   |
| Processor read data setup and hold         | 10 ns and 10 ns       | 183 ns, and held until R/W changes                                                                  |

#### 6. The program: what changed and why

R5 is R4 with the changes below. They alter 172 of R4’s 4,096 bytes and add 749 bytes of new code at E000. Everything else is byte for byte R4 at the same address. The listing shows each change beside the R4 code it replaces.

| **Address**             | **Change**                                                                     | **Why**                                                                                                                                  |
|-------------------------|--------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| F634, F66C, F44D, F11D  | Four undocumented instructions (DCP, LAX twice, SAX) replaced by ordinary ones | They do something different on the new processor. F634 is the 1.5-second settling timer and F66C is the weight reading.                  |
| F30B, F43F              | Thumbwheels read with a plain load                                             | LSR \$C030 now reads twice, which would skip every second bit. Target 2205 would come in wrong.                                          |
| F11D → E019             | Printer output spaced by timer 1. Printer ready line read through U2           | The new U3 always reports “empty”, so R4’s test would overwrite characters. It also stops in mid-character when its own ready pin drops. |
| F0DE                    | 9600 baud                                                                      | The SLT-80S is fixed at 9600                                                                                                             |
| F0A0 → E0D7             | Settings loaded from U12 at switch-on                                          | No battery memory                                                                                                                        |
| F207, F432, F4B0 → E042 | Settings saved after each batch, ZERO and SPAN                                 | Nothing is left to do when the power fails                                                                                               |
| F42A, F4A8              | ZERO and SPAN store at 07C2-07C5, not 1FC2-1FC5                                | R4 relied on the 2K memory repeating. On the new card those addresses are different cells, and the setting would be lost.                |
| F60B → E130             | New power-fail routine                                                         | See below                                                                                                                                |
| F0FC → E166             | SETUP                                                                          | Loads a line’s data into a new card from the panel                                                                                       |
| F061, FFF4, FFFA        | Program check covers all 8K. New check figure and vector                       | Larger program chip                                                                                                                      |

Gate, jog and lamp instructions did not need changing. U10 takes care of the gates, and jog lengths agree with R4 to within 0.04 ms (251.0 ms at JOG 25).

##### Saving settings

U12 holds two copies of the 64-byte block, written in turn. Each has a save number and a check figure. A copy is marked void before it is rewritten and marked good as the last step, so one complete copy exists at every instant. Switch-on uses the newest good copy. A power cut during a save costs at most that one batch record, whose ticket has not printed and whose discharge gate has not opened. If U12 stops taking writes, the FAULT lamp comes on and batching goes on.

##### What causes E05

When power fails, R4 adds up the settings block and stores a check figure. It does not first clear the processor’s decimal mode. If the cut lands while the program is converting a weight to decimal, the sum comes out wrong and the next switch-on shows E05, with a good battery and undamaged settings. In simulation this happened at 673 of the 122,880 points in one weighing cycle, about 1 power cut in 180. That fits line 3 in 2024, when the battery tested good, and may be what happened to line 2 on July 22. A weak battery gives the same E05, so I cannot prove either case.

E05 also explains line 2 running heavy afterwards. It loads factory data with a PREACT of 4, where line 2 needs 6. The small gate then shuts 2 lb late, and redoing ZERO and SPAN does not touch PREACT. On the old cards, **after any E05, have PREACT, TOLERANCE and bulk distance put back too.**

##### Two behaviours your people will notice

- **Short power dips.** Today a dip that trips /PFAIL without a full power loss leaves the processor stopped with the gates as they were, open if it was filling, until someone switches off. R5 shuts all gates within 0.1 ms, waits for half a second of good power, and restarts to idle. The batch in progress is not recorded.

- **SETUP.** Press LIST while the lamps are lit at switch-on. The step digit shows E. LOT picks an item, the display shows its value, TARGET sets a new one, START stores it with a beep and STOP ends. A figure out of range gives E04 and changes nothing.

| **LOT** | **Item**                           | **Range** |     | **LOT** | **Item**                  | **Range** |
|---------|------------------------------------|-----------|-----|---------|---------------------------|-----------|
| 01      | Load line data read on September 9 | line 1-4  |     | 06      | Tolerance, lb             | 0-255     |
| 02      | Ticket number                      | 0-9999    |     | 07      | Bulk cut-off distance, lb | 0-255     |
| 03      | Running total, last four digits    | 0-9999    |     | 08      | Zero, counts              | 0-4095    |
| 04      | Running total, first two digits    | 0-99      |     | 09      | Span, 256 = 1.000         | 1-9999    |
| 05      | Preact, lb                         | 0-255     |     |         |                           |           |

##### Left as it was

The running total still rolls over at 999,999 lb. PRINT after a power cut still shows zeros for lot, target and actual until the next batch. If the printer is off for more than about two batches, tickets are lost and the controller keeps batching.

#### 7. What has been checked, and what has not

I built a cycle-by-cycle software model of the old processor, then of the new card and the five old cards, from the manual and Dwight’s files.

| **Check**                                                                                                                                               | **Result**                                                                                                                                 |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Old-card model against Dwight’s line 3 recording                                                                                                        | All eight segments reproduced: every address, read or write, and written byte                                                              |
| R5 ticket stream against the recorded printer file                                                                                                      | Identical, all 415 characters, when the model hopper gives the same three weights                                                          |
| R4 and R5 side by side: three batches, jogs, LIST                                                                                                       | Same output. Jogs within 0.04 ms, gate response within 0.1 ms                                                                              |
| SPAN, ten loads from 400 to 3,793 lb                                                                                                                    | Same factor as R4 every time                                                                                                               |
| STOP in each of the six steps                                                                                                                           | All gates shut                                                                                                                             |
| Power cut at every cycle of the batch-record step, with and without /PFAIL: 24,236 cuts                                                                 | Old record or new record every time, none damaged                                                                                          |
| Printer: queued tickets, busy line, printer off                                                                                                         | No characters lost                                                                                                                         |
| Connection list and U10 source together: a model built from the pins in the workbook and the equations in BC40T.PLD, run in step with the program model | In step for 18.4 million cycles: switch-on, a full batch with ticket, STOP and LIST. No two outputs ever drove one wire against each other |
| Four deliberate wiring errors put into that model, one of them U6 pin 1 on R/W                                                                          | All four caught                                                                                                                            |
| Single ordinary store to a gate address                                                                                                                 | Gate stays shut                                                                                                                            |

Simulation cannot show noise, rise times, a wiring mistake, or a chip that differs from its data sheet. I have not had WinCUPL, so BC40T.PLD has been simulated but not compiled. The shop should compile it and check for zero errors before ordering closes.

**Not in your folder:** these points come from my knowledge of the manufacturers’ data sheets. Confirm them on the current sheets before the order goes out, because the design depends on them.

- Pin numbers of every chip. CPU-2 parts follow Dwight’s list. U4, U10, U12, U13, U16 and Y1 are new to this card.

- W65C02S: needs 0.7 × supply for a logic high. /ML (pin 5) is low during the write of a read-modify-write instruction. The clock may stop while high. Pin 1 is an output, so this chip must never go in an old CPU-2, which grounds it.

- W65C22S: interrupt pin drives both ways. W65C51N: “transmitter empty” bit stuck at 1, transmitter stops when /CTS goes high.

- FM18W08: holds data more than 15 years at room temperature, pinout as a 62256. AT28C64B: 10 years. TL7705A: 13 ms per microfarad.

#### 8. Testing the first card before it touches coffee

Stages A and B are Dwight’s. Stop at the first failure. Stage B uses line 4’s frame with the silo slide shut, the gate solenoid supply isolated unless the step needs it, and the hopper empty.

Keep line 3’s old card **and its old printer** together until the new card has run for 30 days. The old card cannot drive an SLT-80S.

| **Step**                   | **Do**                                                                                                                   | **Pass**                                                                                                                                     |
|----------------------------|--------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **A. Bench, card alone**   |                                                                                                                          |                                                                                                                                              |
| A1                         | Sockets empty. Buzz every pin against the workbook, sheet “By part”. Measure +5 V to ground.                             | All 528 pins right, nothing else joined. No short.                                                                                           |
| A2                         | Apply power, sockets empty.                                                                                              | +5 V, +12 V, -12 V on the right socket pins, none elsewhere                                                                                  |
| A3                         | Fit Y1, U10, U11, U13.                                                                                                   | U2-25 and U1-37 at 921.6 kHz. U2-25 falls 136 ns (±30) before U1-37. U3-6 at 1.8432 MHz. U13-5 low below 4.5 V, high 8 to 20 ms after 4.75 V |
| A4                         | Fit the rest. Run 10 minutes.                                                                                            | +5 V current under 1 A, nothing hot, U1-7 pulsing                                                                                            |
| **B. Line 4 frame**        |                                                                                                                          |                                                                                                                                              |
| B1                         | Switch on. U12 is blank.                                                                                                 | E05 for 2 s, then 8888 and all lamps for 1 s                                                                                                 |
| B2                         | SETUP, LOT 01, TARGET 0004. STOP. Power off and on. LIST.                                                                | ZERO 0071, SPAN 010E, PRE/TOL 040B                                                                                                           |
| B3                         | Analyzer on the backplane. Measure section 5, rows 2 to 8.                                                               | Every row meets the manual column                                                                                                            |
| B4                         | Analyzer on C020 and C021 while filling, jogging and discharging.                                                        | Each gate command is two write cycles in succession with the same data. This is the test that matters most.                                  |
| B5                         | Every digit 0-9 on all eight wheels (SETUP display, tickets, jog length). Every key in idle and in a batch.              | All read right. Keys act as in manual section 2.2                                                                                            |
| B6                         | Load-cell simulator or test weights, TARGET 0500, JOG 25. Solenoids live, no coffee. 20 batches. STOP once in each step. | Large gate drops at 280 lb, small at 489 lb, discharge opens at 496 lb or more, or after five jogs. Jog 251 ms ±1. STOP shuts everything.    |
| B7                         | SLT-80S on the old cable. 50 tickets. Open the cover in mid-ticket twice.                                                | No missing or extra characters against a PRINT copy                                                                                          |
| B8                         | 50 mains cuts at random moments, some during printing and discharge. PRINT and LIST after each.                          | Never E05. Ticket number and total match the last ticket, or that batch if it was just recorded                                              |
| B9                         | Filling, ground P1-28 for 5 ms. Ten times.                                                                               | Gates shut, restart to idle                                                                                                                  |
| B10                        | 48 hours of simulated batches in AUTO.                                                                                   | Last ticket number and total agree with the count and sum                                                                                    |
| **C. Line 3, November 14** |                                                                                                                          |                                                                                                                                              |
| C1                         | Section 9, then 40 batches with Paul watching.                                                                           | All between 2,202 and 2,207 lb, or better. Totals add up                                                                                     |
| C2                         | Two real power cuts between batches.                                                                                     | As B8                                                                                                                                        |

#### 9. Changeover procedure: CPU-2 to CPU-2R

For the electricians. One line at a time. You need the new card, an SLT-80S with its 24 V adapter and paper, an antistatic bag, a pen.

**Before you switch off (skip for line 4)**

**1.** Finish the run. With AUTO fitted, press **STOP** as the discharge gate shuts. Empty the hopper the usual way. Step digit 0. Press **PRINT**, then **LIST**. Keep both slips.

**2.** Write down: Ticket no. \_\_\_\_\_\_\_\_ Total \_\_\_\_\_\_\_\_\_\_\_\_ TARGET \_\_\_\_\_\_\_\_ JOG \_\_\_\_ LOT \_\_\_\_

**Swap**

**3.** Shut the silo slide. Isolate and lock out the gate supply. Switch the BC-40 off and lock it out. Wait one minute.

**4.** Pull the printer cable off the card. Pull the old CPU-2. It has a live battery, so do not lay it on metal. Bag it, tag it with the line number, keep it with the old printer.

**5.** Check the new card: chips fully down, notches all matching the marks. Push it home in the same slot. Refit the cable. Plug the other end into the SLT-80S and switch the printer on.

**Set up**

**6.** Switch on. A card that has never been set up shows **E05** first. When the display shows **8888** and the lamps light, press **LIST** once. The step digit must show **E**. If it shows 0, switch off for 10 seconds and try again.

**7.** Set LOT and TARGET as below and press **START** after each. Wait for the beep. Line 4 needs LOT 01 only.

| **LOT** | **TARGET**                               | **Sets**             |
|---------|------------------------------------------|----------------------|
| 01      | 0001, 0002, 0003 or 0004                 | your line’s settings |
| 02      | ticket number from step 2                | ticket number        |
| 03      | last four digits of the total            | total                |
| 04      | 00 and the first two digits of the total | total                |

**8.** Press **STOP**. The controller restarts and shows 0 in the step digit. Press **LIST**. Compare with the old slip and this table.

| **Line** | **ZERO** | **SPAN** | **PRE/TOL** | **Line** | **ZERO** | **SPAN** | **PRE/TOL** |
|----------|----------|----------|-------------|----------|----------|----------|-------------|
| 1        | 007A     | 0108     | 0307        | 3        | 008D     | 010B     | 0308        |
| 2        | 0096     | 0105     | 0206        | 4        | 0071     | 010E     | 040B        |

**9.** SPAN or PRE/TOL different from the old slip (line 4: from the table): stop and call Mason. ZERO may differ. Step 10 sets it.

**10.** With the hopper empty, press **ZERO**. The display must read 0000.

**11.** Press **PRINT**. Line name, ticket number and total must match step 2 (line 4: 5206 and 086415). Lot, target and actual print as zeros for now.

**First batches**

**12.** Set the wheels from step 2. Remove the lockouts. Open the slide. One person stands at **STOP**. Press **START**.

**13.** Watch two batches. Both gates open, large shuts first, small shuts, discharge opens, then shuts empty. Ticket number goes up by one and the total by the actual weight.

**14.** Press **STOP** at the start of the next fill. Switch the BC-40 off for 10 seconds and on again. Press **PRINT**. Number and total must be unchanged. Empty the hopper the usual way and hand the line over.

**If anything is wrong:** press STOP, switch off, lock out, put back the old card **with the old printer**, and call Mason. After that the old card’s ticket number and total will be behind, so note the last good ticket.

#### 10. Building the card

The package is complete for a second shop: this report, the workbook, BC40T.PLD, BC40_R5.bin and its listing.

(picture)

Figure 3. The 18 sockets, to scale, on the 9.50 × 6.00 in card. Put J2 where it is on CPU-2.

- **Ground and +5 V:** heavy bus wire in a grid, or a plane. Each 100 nF capacitor goes at its chip. Keep Y1 to U10 and U10 to U11 under 2 in.

- **Height:** 0.60 in to the next card. U12’s adapter in its socket is the tallest item. Measure it, and the wiring under the card, before the card goes in a frame.

- **Labels:** U4, U7 and U12 share a socket size. Mark each socket with the chip’s full part number. Mark U1 “W65C02S ONLY”.

- **Burn files:** U7 from BC40_R5.bin, device addresses 0000-1FFF, 16-bit sum F05C. U10 from BC40T.PLD, device type g22v10, security fuse left open. U12 needs no programming.

##### Open items

| **Item**                                                                                                                                                                                                                                          | **Who** |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Source and price for the bare card: 9.50 × 6.00 in, 44 gold fingers at 0.156 in. Not on Cheryl’s list. Needed by October 2.                                                                                                                       | Rampart |
| Dwight’s CPU-2 list has U6 pin 1 (direction) on R/W. Wired that way the old card could not read the backplane. It must really be on /RWINV, U11 pin 8. The new list does not inherit this. Please recheck the line 3 card so the record is right. | Dwight  |
| Confirm the data sheet points in section 7. Compile BC40T.PLD.                                                                                                                                                                                    | Rampart |
| Which frame the first card stays in, and whether to try the R6502AP on line 4                                                                                                                                                                     | Mason   |
| The line data built into SETUP is from September 9. If anyone changes SPAN, PREACT or TOLERANCE before changeover, step 9 will catch it and the new figure goes in by SETUP.                                                                      | Mason   |

… (the rest is in the original file)
