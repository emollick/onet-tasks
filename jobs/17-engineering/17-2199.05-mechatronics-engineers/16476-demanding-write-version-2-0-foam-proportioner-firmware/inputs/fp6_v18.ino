// FP-6 foam proportioner   v1.8   2021-08-06  (summer build, shipped)
// Uno core, 16 MHz, PCB-0417 rev B/C
// 1.8  alarm text on display, quieter pump
// 1.7  save every 10 s not every minute, Keoni wants totals right
// 1.6  foam total

#include <EEPROM.h>

#define PIN_HALL   2
#define PIN_DE     4
#define PIN_SENS   5
#define PIN_LED    6
#define PIN_FLOW   8      // ICP1
#define PIN_PUMP   11     // OC2A
#define PIN_TANK   A2

#define KFACTOR        58.0      // pulses per gal, 1.5 tee
#define GAL_PER_PULSE  (1.0 / KFACTOR)
#define ML_PER_EDGE    2.375     // 9.5 mL/rev, 4 magnets

// eeprom map
#define EE_RATIO   0x00   // byte, tenths of a percent
#define EE_GAL     0x04   // life gal
#define EE_ML      0x08   // life foam mL
#define EE_TGAL    0x0C   // trip gal
#define EE_TML     0x10   // trip foam mL
#define EE_HRS     0x14   // pump hours
#define EE_MAGIC   0x1F   // 0x5A when set up

volatile double totalGal, totalMl, tripGal, tripMl;
double hours;
volatile int flowPulses, hallEdges;

int  ratio = 5;           // tenths of a percent
bool foamOn = false, lowFoam = false;
int  gpm;
long errI = 0;
unsigned long tCtl, tSave, tDisp, tLow;

ISR(TIMER1_CAPT_vect) {
  flowPulses++;
  totalGal += GAL_PER_PULSE;
  tripGal  += GAL_PER_PULSE;
}

void hallISR() {
  hallEdges++;
  totalMl += ML_PER_EDGE;
  tripMl  += ML_PER_EDGE;
}

void pump(byte duty) {
  OCR2A = duty;
}

void setup() {
  pinMode(PIN_DE, OUTPUT);
  pinMode(PIN_SENS, OUTPUT);
  pinMode(PIN_LED, OUTPUT);
  pinMode(PIN_PUMP, OUTPUT);
  pinMode(PIN_TANK, INPUT_PULLUP);
  digitalWrite(PIN_SENS, HIGH);
  digitalWrite(PIN_LED, HIGH);

  TCCR1A = 0;
  TCCR1B = _BV(ICNC1) | _BV(ICES1) | _BV(CS11) | _BV(CS10);
  TIMSK1 = _BV(ICIE1);

  TCCR2A = _BV(COM2A1) | _BV(WGM21) | _BV(WGM20);   // quieter
  TCCR2B = _BV(CS21);
  pump(0);

  attachInterrupt(digitalPinToInterrupt(PIN_HALL), hallISR, FALLING);
  Serial.begin(19200);

  if (EEPROM.read(EE_MAGIC) == 0x5A) {
    ratio = EEPROM.read(EE_RATIO);
    EEPROM.get(EE_GAL,  totalGal);
    EEPROM.get(EE_ML,   totalMl);
    EEPROM.get(EE_TGAL, tripGal);
    EEPROM.get(EE_TML,  tripMl);
    EEPROM.get(EE_HRS,  hours);
  } else {
    EEPROM.write(EE_RATIO, 5);
    totalGal = totalMl = tripGal = tripMl = hours = 0;
    save();
    EEPROM.write(EE_MAGIC, 0x5A);
  }
}

void save() {
  EEPROM.put(EE_GAL,  totalGal);
  EEPROM.put(EE_ML,   totalMl);
  EEPROM.put(EE_TGAL, tripGal);
  EEPROM.put(EE_TML,  tripMl);
  EEPROM.put(EE_HRS,  hours);
}

void control() {                       // every 500 ms
  int n = flowPulses; flowPulses = 0;
  int h = hallEdges;  hallEdges  = 0;
  gpm = n * 120 / 58;

  if (!foamOn || gpm == 0) { pump(0); return; }

  int need = gpm * ratio * 38;         // mL/min x 10
  long got = h * 2850L;                // same units
  if (need < 0) need = 0;
  long err = (long)need - got;
  errI += err;
  long d = need / 250 + errI / 4000;
  if (need == 0) d = 0;
  pump(constrain(d, 0, 255));
}

void show() {                          // every 250 ms
  byte b[40];
  int n = 22;
  b[0] = 0xA5; b[1] = 0x01;
  memcpy(b + 2,  (void *)&tripGal, 4);
  memcpy(b + 6,  (void *)&tripMl, 4);
  memcpy(b + 10, (void *)&totalGal, 4);
  memcpy(b + 14, (void *)&gpm, 2);
  b[16] = ratio; b[17] = foamOn; b[18] = lowFoam; b[19] = 0;
  if (lowFoam) {
    memcpy(b + 20, "LOW FOAM", 8);
    n = 30;
  }
  byte s = 0, i;
  for (i = 0; i < n - 2; i++) s += b[i];
  b[n - 2] = s; b[n - 1] = 0x0D;

  digitalWrite(PIN_DE, HIGH);
  Serial.write(b, n);
  delay(12);                           // let it go out
  digitalWrite(PIN_DE, LOW);
}

void keys() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == 'F') { foamOn = !foamOn; }
    if (c == 'U' && ratio < 10) { ratio++; EEPROM.update(EE_RATIO, ratio); }
    if (c == 'D' && ratio > 1)  { ratio--; EEPROM.update(EE_RATIO, ratio); }
    if (c == 'T') { tripGal = 0; tripMl = 0; }
  }
}

void loop() {
  if (digitalRead(PIN_TANK) == LOW) { if (millis() - tLow > 3000) lowFoam = true; }
  else { tLow = millis(); lowFoam = false; }

  if (millis() - tCtl  >= 500)   { tCtl = millis(); control(); if (gpm) hours += 0.5 / 3600.0; }
  if (millis() - tDisp >= 250)   { tDisp = millis(); show(); }
  if (millis() - tSave >= 10000) { tSave = millis(); save(); }
  keys();
}
