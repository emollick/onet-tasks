/* ------------------------------------------------------------------------
 * hal.h  -  FP-6 proportioner, controller PCB-0417 rev C
 * Boxelder Skid & Pump, Inc.                        E. Gibson   2026-01-29
 *
 * One application, two HALs:
 *   hostsim.c   plant model for the PC (done, see below)
 *   hal_avr.c   the real board (NOT WRITTEN YET)
 *
 * Application code only talks to hardware through this file.
 *
 *   gcc -std=c99 -O2 -Wall -o fp6sim hostsim.c <your .c files> -lm
 *   ./fp6sim scenarios.txt bench_sweep bench_sweep.csv
 * --------------------------------------------------------------------- */
#ifndef HAL_H
#define HAL_H
#include <stdint.h>
#include <stdbool.h>

/* ---- supplied by the application ------------------------------------ */
void app_init(void);             /* once after reset, interrupts are off   */
void app_loop(void);             /* called forever from main()             */

/* interrupt hooks, called from the vectors. Keep them short.             */
void app_isr_hall(void);         /* INT0         pump magnet edge          */
void app_isr_pfail(void);        /* INT1         PFAIL# went low           */
void app_isr_flow(uint16_t icr); /* TIMER1_CAPT  flow edge, icr = ICR1     */
void app_isr_t1_ovf(void);       /* TIMER1_OVF                             */
void app_isr_tick(void);         /* TIMER0_COMPA 1 ms                      */
void app_isr_rx(uint8_t b);      /* USART_RX                               */
void app_isr_dre(void);          /* USART_UDRE   only while enabled        */
void app_isr_txc(void);          /* USART_TX                               */

/* ---- supplied by the HAL -------------------------------------------- */
#define RST_POWER 0x01
#define RST_BOD   0x04
#define RST_WDT   0x08
uint8_t  hal_reset_cause(void);

void     hal_irq_enable(void);
uint8_t  hal_irq_save(void);         /* returns old state, interrupts off  */
void     hal_irq_restore(uint8_t s);

void     hal_wdt_start(void);        /* 250 ms                             */
void     hal_wdt_kick(void);

/* Timer1 free runs at 4 us per count                                      */
uint16_t hal_t1_now(void);
bool     hal_t1_ovf_pending(void);   /* TOV1                               */

void     hal_motor_duty(uint8_t d);  /* 0 = motor off, 255 = full on       */
void     hal_sensor_rail(bool on);   /* flow sensor and Hall supply        */
void     hal_led(bool on);
bool     hal_pfail(void);            /* true while PFAIL# is low           */
bool     hal_low_foam(void);         /* tank float, raw                    */
uint16_t hal_adc_vbat(void);         /* 19.53 mV per count, takes 104 us   */
uint16_t hal_adc_motor(void);        /* 48.8 mA per count, takes 104 us    */

/* EEPROM, 1024 bytes, one byte at a time                                  */
#define EE_ERASE_WRITE 0
#define EE_ERASE_ONLY  1
#define EE_WRITE_ONLY  2
bool     hal_ee_busy(void);
uint8_t  hal_ee_read(uint16_t addr);                 /* not while busy     */
void     hal_ee_start(uint16_t addr, uint8_t data, uint8_t mode);

/* RS-485 to the CD-2 display, 19200 8N1, half duplex                      */
void     hal_rs485_de(bool on);      /* driver enable, receiver off        */
void     hal_uart_put(uint8_t b);    /* write UDR                          */
void     hal_uart_dre_irq(bool on);
#endif
