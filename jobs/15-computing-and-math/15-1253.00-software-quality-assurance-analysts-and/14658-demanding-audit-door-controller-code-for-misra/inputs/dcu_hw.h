/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     dcu_hw.h        Rev 12      2026-02-11   P. Robertson
 * Purpose:  Register map and board I/O for the DCU-40 main board (PCB 40-118 F)
 * Part:     dsPIC33EP512MU810, 60 MIPS
 * Compiler: MPLAB XC16 v2.10, -std=c99 -O1
 *---------------------------------------------------------------------------*/
#ifndef DCU_HW_H
#define DCU_HW_H

#include <stdint.h>

/* Access to a 16-bit special function register at a fixed address */
#define HW_REG16(addr)     (*(volatile uint16_t *)(addr))

/* Timer 1: 5 ms system tick, 625 counts per tick */
#define HW_T1_FLAG         HW_REG16(0x0800U)
#define HW_T1_COUNT        HW_REG16(0x0802U)
#define HW_T1_EXPIRED      (0x0001U)

/* Watchdog service register */
#define HW_WDT_KEY         HW_REG16(0x0804U)
#define HW_WDT_SERVICE     (0x5743U)

/* 12-bit ADC. Reading HW_ADC_BUF clears HW_ADC_DONE. */
#define HW_ADC_CTRL        HW_REG16(0x0320U)
#define HW_ADC_STAT        HW_REG16(0x0322U)
#define HW_ADC_BUF         HW_REG16(0x0324U)
#define HW_ADC_START       (0x0100U)
#define HW_ADC_DONE        (0x0001U)
#define HW_ADC_MASK        (0x0FFFU)

/* Motor current channels, converted continuously by ADC2 in hardware */
#define HW_IMOT_FRONT      HW_REG16(0x0340U)
#define HW_IMOT_REAR       HW_REG16(0x0342U)

/* Leaf position from the quadrature encoders, in mm. 0 = closed. */
#define HW_POS_FRONT       HW_REG16(0x0360U)
#define HW_POS_REAR        HW_REG16(0x0362U)

/* Motor bridge: duty in 0.1 %, direction in HW_DIR */
#define HW_PWM_FRONT       HW_REG16(0x0C00U)
#define HW_PWM_REAR        HW_REG16(0x0C02U)
#define HW_DIR             HW_REG16(0x0C04U)
#define HW_DIR_FRONT_CLOSE (0x0001U)
#define HW_DIR_REAR_CLOSE  (0x0002U)

/* Discrete inputs */
#define HW_DI              HW_REG16(0x0E00U)
#define HW_DI_ZERO_SPEED   (0x0001U)
#define HW_DI_LOCK_FRONT   (0x0010U)
#define HW_DI_LOCK_REAR    (0x0020U)

/* Discrete outputs */
#define HW_DO              HW_REG16(0x0E02U)
#define HW_DO_LOCK_FRONT   (0x0001U)
#define HW_DO_LOCK_REAR    (0x0002U)
#define HW_DO_CHIME        (0x0010U)

/* Serial FRAM controller (event log) */
#define HW_FRAM_ADDR       HW_REG16(0x0A00U)
#define HW_FRAM_DATA       HW_REG16(0x0A02U)
#define HW_FRAM_CMD        HW_REG16(0x0A04U)
#define HW_FRAM_STAT       HW_REG16(0x0A06U)
#define HW_FRAM_READ       (0x0001U)
#define HW_FRAM_WRITE      (0x0002U)
#define HW_FRAM_BUSY       (0x0001U)
#define HW_FRAM_ERROR      (0x0002U)

/* Vehicle bus (MVB) interface card. Both port buffers are 16 bytes long and
 * start on an even address. The card checks the frame check sequence. */
#define HW_MVB_STAT        HW_REG16(0x4000U)
#define HW_MVB_CTRL        HW_REG16(0x4002U)
#define HW_MVB_RXRDY       (0x0001U)
#define HW_MVB_TXBSY       (0x0002U)
#define HW_MVB_RXACK       (0x0001U)
#define HW_MVB_TXGO        (0x0002U)
#define HW_MVB_RX_BASE     (0x4100U)
#define HW_MVB_TX_BASE     (0x4110U)

#endif /* DCU_HW_H */
