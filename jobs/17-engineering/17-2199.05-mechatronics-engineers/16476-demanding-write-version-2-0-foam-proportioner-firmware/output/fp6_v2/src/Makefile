# FP-6 firmware 2.0
#   make            PC simulator, ./fp6sim
#   make traces     all scenarios into ../traces
#   make avr        fp6.hex for the board, and its size
APP   = app.c meter.c pump.c store.c link.c
HDR   = fp6.h hal.h
MCU   = -mmcu=atmega328p -DF_CPU=16000000UL
FIVE  = bench_sweep mopup two_lines crank faults
EXTRA = cold_sag pulls deep_start mid_flow full_bore toggling breaker truck1 junk blank

fp6sim: hostsim.c $(APP) $(HDR)
	gcc -std=c99 -O2 -Wall -o $@ hostsim.c $(APP) -lm

traces: fp6sim
	for s in $(FIVE);  do ./fp6sim scenarios.txt $$s ../traces/$$s.csv || exit 1; done
	for s in $(EXTRA); do ./fp6sim scenarios_extra.txt $$s ../traces/extra_$$s.csv || exit 1; done

avr: fp6.hex
fp6.hex: hal_avr.c $(APP) $(HDR)
	avr-gcc -std=c99 -Os -Wall $(MCU) -o fp6.elf hal_avr.c $(APP)
	avr-objcopy -O ihex -R .eeprom fp6.elf $@
	avr-size fp6.elf

clean:
	rm -f fp6sim fp6.elf fp6.hex

.PHONY: traces avr clean
