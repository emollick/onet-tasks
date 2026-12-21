/* ------------------------------------------------------------------------
 * hal_avr.c  -  the real board: ATmega328P at 16 MHz on PCB-0417 rev C
 *
 * Everything that touches a register is in here, with main() and the vectors.
 * Pins and limits are from PCB-0417C firmware notes rev 3.
 *
 *   avr-gcc -std=c99 -Os -Wall -mmcu=atmega328p -DF_CPU=16000000UL
 *           -o fp6.elf hal_avr.c app.c meter.c pump.c store.c link.c
 *   avr-objcopy -O ihex -R .eeprom fp6.elf fp6.hex
 *
 * Build with optimisation on (-Os). Without it the EEPROM start sequence in
 * hal_ee_start() is too slow for the chip and writes are silently ignored.
 *
 * Fuses: low 0xFF, high 0xD1, extended 0xFC. High was 0xD9 on 1.8. 0xD1 sets
 * EESAVE, without which the -e in the programming batch file wipes the totals.
 * --------------------------------------------------------------------- */
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/wdt.h>
#include "hal.h"

#if F_CPU != 16000000UL
#error "timers and baud rate below are for a 16 MHz crystal"
#endif

/* port B */
#define PUMP   PB3                     /* OC2A                             */
/* port D */
#define RXPIN  PD0
#define PFAILN PD3
#define DE     PD4
#define SENS   PD5
#define LED    PD6
/* port C */
#define TANKN  PC2
#define ADC_VBAT 0u
#define ADC_IMOT 1u

#define PWM_ON  (_BV(COM2A1) | _BV(WGM21) | _BV(WGM20))
#define PWM_OFF (_BV(WGM21) | _BV(WGM20))

static uint8_t reset_flags;

static void board_init(void)
{
    /* Outputs: pump, DE, sensor rail, LED, all low. Pull-ups on the tank
     * float, PFAIL#, the receive pin (U5 lets go of it while sending) and the
     * spare pins. HALL has R12.                                           */
    PORTB = _BV(PB1) | _BV(PB2);
    DDRB  = _BV(PUMP);
    PORTC = _BV(TANKN) | _BV(PC3) | _BV(PC4) | _BV(PC5);
    DDRC  = 0;
    PORTD = _BV(RXPIN) | _BV(PFAILN) | _BV(PD7);
    DDRD  = _BV(PD1) | _BV(DE) | _BV(SENS) | _BV(LED);

    /* Timer0: 16 MHz / 64 / 250 = 1 ms                                    */
    TCCR0A = _BV(WGM01);
    OCR0A  = 249;
    TCCR0B = _BV(CS01) | _BV(CS00);
    TIMSK0 = _BV(OCIE0A);

    /* Timer1: free running at 4 us, capture on the rising edge of FLOW,
     * noise canceller on (four clocks, deals with nanosecond spikes only)  */
    TCCR1A = 0;
    TCCR1B = _BV(ICNC1) | _BV(ICES1) | _BV(CS11) | _BV(CS10);
    TIFR1  = _BV(ICF1) | _BV(TOV1);
    TIMSK1 = _BV(ICIE1) | _BV(TOIE1);

    /* Timer2: pump PWM. Fast PWM, clock / 8 = 7.8 kHz. The only setting that
     * is over the 5 kHz of GEN-5 and under the 20 kHz U6 can take: phase
     * correct / 8 is 3.9 kHz, the next steps up are 31 and 62 kHz.        */
    OCR2A  = 0;
    TCCR2A = PWM_OFF;
    TCCR2B = _BV(CS21);

    /* INT0 falling (Hall), INT1 falling (PFAIL#)                          */
    EICRA = _BV(ISC11) | _BV(ISC01);
    EIFR  = _BV(INTF1) | _BV(INTF0);
    EIMSK = _BV(INT1) | _BV(INT0);

    /* ADC: AVCC reference, 125 kHz clock, 13 clocks = 104 us              */
    DIDR0  = _BV(ADC0D) | _BV(ADC1D);
    ADMUX  = _BV(REFS0);
    ADCSRA = _BV(ADEN) | _BV(ADPS2) | _BV(ADPS1) | _BV(ADPS0);

    /* USART: 19200 8N1, 0.2 % fast                                        */
    UBRR0  = 51;
    UCSR0A = 0;
    UCSR0C = _BV(UCSZ01) | _BV(UCSZ00);
    UCSR0B = _BV(RXEN0) | _BV(TXEN0) | _BV(RXCIE0) | _BV(TXCIE0);
}

/* ---- vectors --------------------------------------------------------- */
ISR(INT0_vect)         { app_isr_hall(); }
ISR(INT1_vect)         { app_isr_pfail(); }
ISR(TIMER1_CAPT_vect)  { app_isr_flow(ICR1); }
ISR(TIMER1_OVF_vect)   { app_isr_t1_ovf(); }
ISR(TIMER0_COMPA_vect) { app_isr_tick(); }
ISR(USART_RX_vect)     { app_isr_rx(UDR0); }
ISR(USART_UDRE_vect)   { app_isr_dre(); }
ISR(USART_TX_vect)     { app_isr_txc(); }

/* ---- reset, interrupts, watchdog ------------------------------------- */
/* RST_POWER, RST_BOD and RST_WDT in hal.h are the MCUSR bits as they stand */
uint8_t hal_reset_cause(void) { return reset_flags; }

void    hal_irq_enable(void)        { sei(); }
uint8_t hal_irq_save(void)          { uint8_t s = SREG; cli(); return s; }
void    hal_irq_restore(uint8_t s)  { SREG = s; }

void    hal_wdt_start(void)         { wdt_enable(WDTO_250MS); }
void    hal_wdt_kick(void)          { wdt_reset(); }

/* ---- timer 1 --------------------------------------------------------- */
uint16_t hal_t1_now(void)
{
    uint8_t s = SREG;                  /* 16-bit reads share one latch     */
    uint16_t t;
    cli();
    t = TCNT1;
    SREG = s;
    return t;
}
bool hal_t1_ovf_pending(void) { return (TIFR1 & _BV(TOV1)) != 0; }

/* ---- outputs --------------------------------------------------------- */
/* In fast PWM a compare value of 0 still gives a 0.5 us pulse every cycle, and
 * U6 follows anything over 0.3 us. That was the whine and the hot driver on
 * 1.8 with foam off (SR-2454). Off has to mean the timer is disconnected and
 * the pin is low. Both registers are written whole, so an interrupt between
 * them does no harm.                                                      */
void hal_motor_duty(uint8_t d)
{
    if (d == 0) {
        TCCR2A = PWM_OFF;              /* pin goes back to PORTB3, which is 0 */
        OCR2A  = 0;
    } else {
        OCR2A  = d;
        TCCR2A = PWM_ON;
    }
}

void hal_sensor_rail(bool on) { if (on) PORTD |= _BV(SENS); else PORTD &= (uint8_t)~_BV(SENS); }
void hal_led(bool on)         { if (on) PORTD |= _BV(LED);  else PORTD &= (uint8_t)~_BV(LED); }

/* ---- inputs ---------------------------------------------------------- */
bool hal_pfail(void)    { return (PIND & _BV(PFAILN)) == 0; }
bool hal_low_foam(void) { return (PINC & _BV(TANKN)) == 0; }

static uint16_t adc(uint8_t ch)
{
    ADMUX = (uint8_t)(_BV(REFS0) | ch);
    ADCSRA |= _BV(ADSC);
    while (ADCSRA & _BV(ADSC)) { }
    return ADC;
}
uint16_t hal_adc_vbat(void)  { return adc(ADC_VBAT); }   /* 5 V/1024 * 4   */
uint16_t hal_adc_motor(void) { return adc(ADC_IMOT); }   /* 5 V/1024 / 0.1 */

/* ---- EEPROM ---------------------------------------------------------- */
bool hal_ee_busy(void) { return (EECR & _BV(EEPE)) != 0; }

uint8_t hal_ee_read(uint16_t addr)
{
    EEAR = addr;
    EECR |= _BV(EERE);
    return EEDR;
}

/* EEPE must follow EEMPE within four clocks, so no interrupt in between.
 * EE_ERASE_WRITE, _ONLY, WRITE_ONLY are the EEPM1:0 codes 0, 1, 2.        */
void hal_ee_start(uint16_t addr, uint8_t data, uint8_t mode)
{
    uint8_t s;
    EEAR = addr;
    EEDR = data;
    EECR = (uint8_t)(mode << EEPM0);
    s = SREG;
    cli();
    EECR |= _BV(EEMPE);
    EECR |= _BV(EEPE);
    SREG = s;
}

/* ---- display line ---------------------------------------------------- */
/* DE and RE# are one pin. U5's receiver output floats while it drives, so the
 * USART receiver is off for that time too.                                */
void hal_rs485_de(bool on)
{
    uint8_t s = SREG;
    cli();
    if (on) { UCSR0B &= (uint8_t)~_BV(RXEN0); PORTD |= _BV(DE); }
    else    { PORTD &= (uint8_t)~_BV(DE);     UCSR0B |= _BV(RXEN0); }
    SREG = s;
}

void hal_uart_put(uint8_t b) { UDR0 = b; }

void hal_uart_dre_irq(bool on)
{
    uint8_t s = SREG;
    cli();
    if (on) UCSR0B |= _BV(UDRIE0); else UCSR0B &= (uint8_t)~_BV(UDRIE0);
    SREG = s;
}

int main(void)
{
    /* First things first. U6 has no shut-off but PB3, so drive that low. Then
     * the reset cause: after a watchdog reset the watchdog is still running at
     * its shortest, 16 ms, and cannot be changed until WDRF is cleared. The
     * start-up code ahead of this takes about 0.3 ms. GEN-4: it stays on.  */
    DDRB = _BV(PUMP);                  /* PORTB is 0 from reset            */
    reset_flags = MCUSR;
    MCUSR = 0;
    wdt_enable(WDTO_250MS);

    board_init();
    app_init();                        /* turns interrupts on at the end   */
    for (;;) app_loop();
}
