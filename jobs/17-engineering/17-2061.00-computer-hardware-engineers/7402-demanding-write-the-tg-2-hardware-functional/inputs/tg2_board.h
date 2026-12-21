/* ---------------------------------------------------------------------------
 * tg2_board.h    TG-2 board support           Casitas Sync Works LLC
 * L. Delgado     last change 2026-07-10       fw 0.9.4 / fpga 0x0107
 *
 * Matches 510-0231 Rev A. Rev B pins to be taken from the HFS when released.
 * ------------------------------------------------------------------------- */
#ifndef TG2_BOARD_H
#define TG2_BOARD_H

/* ---- clocks ------------------------------------------------------------ */
#define HSE_HZ              8000000UL     /* Y2, USB + core PLL             */
#define SYSCLK_HZ           80000000UL
#define TCXO_HZ             27000000UL    /* U10                            */
#define FPGA_CLK_HZ         135000000UL   /* U9 PLL, TCXO x 5               */

/* ---- GPIO, STM32L476 LQFP64, Rev A ------------------------------------- */
#define PIN_PWR_BTN_N       PC13   /* in,  low = pressed, EXTI / WKUP2      */
#define PIN_VSW_SENSE       PC0    /* ADC1_IN1, VSW / 3                     */
#define PIN_BLE_CTS         PA0    /* USART2 AF7                            */
#define PIN_BLE_RTS         PA1    /* USART2 AF7                            */
#define PIN_BLE_TXD         PA2    /* USART2 AF7                            */
#define PIN_BLE_RXD         PA3    /* USART2 AF7                            */
#define PIN_FPGA_SS_N       PA4    /* out, idle high                        */
#define PIN_FPGA_SCK        PA5    /* SPI1 AF5, 20 MHz max                  */
#define PIN_FPGA_MISO       PA6    /* SPI1 AF5                              */
#define PIN_FPGA_MOSI       PA7    /* SPI1 AF5                              */
#define PIN_FPGA_CRESET_N   PC4    /* out, low = FPGA held in reset         */
#define PIN_FPGA_CDONE      PC5    /* in,  high = configured                */
#define PIN_FRAME_TICK      PB0    /* in,  1 pulse per TC frame, EXTI       */
#define PIN_BLE_RST_N       PB1    /* out, low = reset                      */
#define PIN_CHG_CE_N        PB12   /* out od, low or float = charge allowed */
#define PIN_CHG_STAT_N      PB13   /* in,  low = charging                   */
#define PIN_LTC_DET         PB14   /* in,  high = valid LTC on TC IN        */
#define PIN_LTC_OE          PC6    /* out, high = TC OUT connected          */
#define PIN_TLS_PD_N        PC8    /* out, high = sync amp on               */
#define PIN_BTN_SEL         PC9    /* in,  low = pressed                    */
#define PIN_LED_R           PA8    /* TIM1_CH1 pwm                          */
#define PIN_VBUS_DET        PA9    /* in,  high = USB 5 V present           */
#define PIN_LED_G           PA10   /* TIM1_CH3 pwm                          */
#define PIN_USB_DM          PA11
#define PIN_USB_DP          PA12
#define PIN_SWDIO           PA13
#define PIN_SWCLK           PA14
#define PIN_PWR_KILL_N      PC12   /* out od, low >= 1 ms = power off       */
#define PIN_OLED_RST_N      PD2    /* out, low = reset                      */
#define PIN_SWO             PB3
#define PIN_I2C1_SCL        PB6    /* AF4 */
#define PIN_I2C1_SDA        PB7    /* AF4 */
#define PIN_BTN_UP          PB8    /* in,  low = pressed                    */
#define PIN_BTN_DN          PB9    /* in,  low = pressed                    */

/* ---- I2C1, 7-bit addresses --------------------------------------------- */
#define I2C1_HZ             400000UL
#define ADDR_FUEL_GAUGE     0x36   /* U2                                    */
#define ADDR_OLED           0x3C   /* J5 module                             */
#define ADDR_TEMP           0x48   /* U15                                   */
#define ADDR_EEPROM         0x50   /* U19 serial no., cal date, trim copy   */
#define ADDR_TRIM_DAC       0x60   /* U14                                   */

/* ---- battery ----------------------------------------------------------- */
#define VBAT_WARN_MV        3450   /* amber blink                           */
#define VBAT_OFF_MV         3200   /* mute both outputs, then KILL_N        */

/* ---- FPGA register file, SPI1 mode 0, 8-bit address, 24-bit data, MSB first
 *      write = addr | 0x80                                                  */
#define FR_ID               0x00   /* r   0x0107                            */
#define FR_CTRL             0x01   /* b0 tc_run  b1 tls_run  b2 df  b3 jam  */
#define FR_TB_DIV           0x02   /* LTC frame period, 135 MHz ticks       */
#define FR_TLS_LINE         0x03   /* TLS line period, 135 MHz ticks        */
#define FR_TLS_SYNC         0x04   /* TLS half-sync width, 135 MHz ticks    */
#define FR_TC_BCD           0x05   /* hh mm ss in, frames in next word      */
#define FR_TC_FF            0x06
#define FR_STATUS           0x07   /* b0 pll_lock b1 ltc_det b2 jam_ok      */

/* The LTC frame counter and the TLS line counter are separate. Both run off
 * the 135 MHz clock and are zeroed together on a rate change or a jam.
 * TLS is always 1125 lines per frame. The LTC encoder spreads the 160
 * half-bits over TB_DIV ticks, so TB_DIV need not divide by 160.            */

struct tg2_rate { const char *name; double fps; uint32_t tb_div; uint32_t tls_line; uint8_t df; };

static const struct tg2_rate TG2_RATES[] = {
    /* name       fps      tb_div = FPGA_CLK_HZ / fps    tls_line   df */
    { "23.98",   23.976,   5630631UL,                    5005UL,    0 },
    { "24",      24.000,   5625000UL,                    5000UL,    0 },
    { "25",      25.000,   5400000UL,                    4800UL,    0 },
    { "29.97",   29.970,   4504505UL,                    4004UL,    0 },
    { "29.97DF", 29.970,   4504505UL,                    4004UL,    1 },
    { "30",      30.000,   4500000UL,                    4000UL,    0 },
};
#define TLS_SYNC_TICKS      80         /* 592.6 ns, each half                */

#endif
