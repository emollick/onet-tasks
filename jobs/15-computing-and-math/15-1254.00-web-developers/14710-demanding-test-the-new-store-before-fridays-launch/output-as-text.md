# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## catalog.js

[Open the file](output/catalog.js) · JavaScript code, 16 KB

```
/*
 * catalog.js  -  Hueco Cooler Supply web store 4.0.0-rc3
 * Parts and prices from June 26, 2026, trade accounts, cooler fit chart.
 */
var CATALOG = [
  { sku: 'AP-2424', name: 'Aspen pad, 24 x 24 in', cat: 'pads', price: 5.35, weight: 1.1, caseQty: 12, casePrice: 4.28 },
  { sku: 'AP-2428', name: 'Aspen pad, 24 x 28 in', cat: 'pads', price: 5.85, weight: 1.3, caseQty: 12, casePrice: 4.68 },
  { sku: 'AP-2634', name: 'Aspen pad, 26 x 34 in', cat: 'pads', price: 6.75, weight: 1.6, caseQty: 12, casePrice: 5.40 },
  { sku: 'AP-2828', name: 'Aspen pad, 28 x 28 in', cat: 'pads', price: 6.40, weight: 1.4, caseQty: 12, casePrice: 5.12 },
  { sku: 'AP-2830', name: 'Aspen pad, 28 x 30 in', cat: 'pads', price: 6.60, weight: 1.5, caseQty: 12, casePrice: 5.28 },
  { sku: 'AP-2834', name: 'Aspen pad, 28 x 34 in', cat: 'pads', price: 7.25, weight: 1.7, caseQty: 12, casePrice: 5.80 },
  { sku: 'AP-2929', name: 'Aspen pad, 29 x 29 in', cat: 'pads', price: 6.60, weight: 1.5, caseQty: 12, casePrice: 5.28 },
  { sku: 'AP-3036', name: 'Aspen pad, 30 x 36 in', cat: 'pads', price: 7.80, weight: 1.9, caseQty: 12, casePrice: 6.24 },
  { sku: 'AP-3040', name: 'Aspen pad, 30 x 40 in', cat: 'pads', price: 8.55, weight: 2.1, caseQty: 12, casePrice: 6.84 },
  { sku: 'AP-3440', name: 'Aspen pad, 34 x 40 in', cat: 'pads', price: 9.30, weight: 2.4, caseQty: 12, casePrice: 7.44 },
  { sku: 'AP-3636', name: 'Aspen pad, 36 x 36 in', cat: 'pads', price: 8.85, weight: 2.3, caseQty: 12, casePrice: 7.08 },
  { sku: 'AP-3640', name: 'Aspen pad, 36 x 40 in', cat: 'pads', price: 9.60, weight: 2.6, caseQty: 12, casePrice: 7.68 },
  { sku: 'PP-2429', name: 'Poly fiber pad, 24 x 29 in', cat: 'pads', price: 6.90, weight: 0.7, caseQty: 12, casePrice: 5.66 },
  { sku: 'PP-2834', name: 'Poly fiber pad, 28 x 34 in', cat: 'pads', price: 8.25, weight: 0.9, caseQty: 12, casePrice: 6.77 },
  { sku: 'PP-3036', name: 'Poly fiber pad, 30 x 36 in', cat: 'pads', price: 9.00, weight: 1.0, caseQty: 12, casePrice: 7.38 },
  { sku: 'PP-3440', name: 'Poly fiber pad, 34 x 40 in', cat: 'pads', price: 10.60, weight: 1.2, caseQty: 12, casePrice: 8.69 },
  { sku: 'RM-0812', name: 'Rigid media, 8 x 12 x 48 in', cat: 'media', price: 44.05, weight: 6.5 },
  { sku: 'RM-0824', name: 'Rigid media, 8 x 24 x 36 in', cat: 'media', price: 61.90, weight: 9.0 },
  { sku: 'RM-1212', name: 'Rigid media, 12 x 12 x 48 in', cat: 'media', price: 57.70, weight: 9.5 },
  { sku: 'RM-1224', name: 'Rigid media, 12 x 24 x 36 in', cat: 'media', price: 83.95, weight: 13.0 },
  { sku: 'RM-KIT65', name: 'Rigid media set for 6,500 CFM single inlet', cat: 'media', price: 199.45, weight: 31.0 },
  { sku: 'PU-3500', name: 'Pump, up to 3,500 CFM, 115 V', cat: 'pumps', price: 20.10, weight: 1.6 },
  { sku: 'PU-5500', name: 'Pump, up to 5,500 CFM, 115 V', cat: 'pumps', price: 26.45, weight: 2.0 },
  { sku: 'PU-7500', name: 'Pump, up to 7,500 CFM, 115 V', cat: 'pumps', price: 34.95, weight: 2.6 },
  { sku: 'PU-7523', name: 'Pump, up to 7,500 CFM, 230 V', cat: 'pumps', price: 39.15, weight: 2.6 },
  { sku: 'PU-11K', name: 'Pump, up to 11,000 CFM, 115 V', cat: 'pumps', price: 50.85, weight: 3.4 },
  { sku: 'PU-2100', name: 'Pump, 21,000 CFM commercial, 230 V', cat: 'pumps', price: 126.10, weight: 8.2 },
  { sku: 'PU-DUMP', name: 'Dump pump kit with timer', cat: 'pumps', price: 56.15, weight: 3.1 },
  { sku: 'PU-STR', name: 'Pump strainer basket', cat: 'pumps', price: 4.20, weight: 0.2 },
  { sku: 'MO-13S1', name: 'Motor, 1/3 hp, 1 speed, 115 V', cat: 'motors', price: 97.15, weight: 15 },
  { sku: 'MO-13S2', name: 'Motor, 1/3 hp, 2 speed, 115 V', cat: 'motors', price: 113.35, weight: 16 },
  { sku: 'MO-12S1', name: 'Motor, 1/2 hp, 1 speed, 115 V', cat: 'motors', price: 107.95, weight: 17 },
  { sku: 'MO-12S2', name: 'Motor, 1/2 hp, 2 speed, 115 V', cat: 'motors', price: 129.55, weight: 18 },
  { sku: 'MO-34S1', name: 'Motor, 3/4 hp, 1 speed, 115 V', cat: 'motors', price: 140.35, weight: 21 },
  { sku: 'MO-34S2', name: 'Motor, 3/4 hp, 2 speed, 115 V', cat: 'motors', price: 167.35, weight: 22 },
  { sku: 'MO-34V2', name: 'Motor, 3/4 hp, 2 speed, 230 V', cat: 'motors', price: 159.95, weight: 22 },
  { sku: 'MO-10S2', name: 'Motor, 1 hp, 2 speed, 115 V', cat: 'motors', price: 199.75, weight: 26 },
  { sku: 'MO-10V2', name: 'Motor, 1 hp, 2 speed, 230 V', cat: 'motors', price: 189.95, weight: 26 },
  { sku: 'MO-PLY35', name: 'Motor pulley, 3.5 in adjustable', cat: 'motors', price: 12.90, weight: 0.9 },
  { sku: 'BE-4L420', name: 'Belt, 4L, 42 in', cat: 'belts', price: 7.85, weight: 0.4 },
  { sku: 'BE-4L460', name: 'Belt, 4L, 46 in', cat: 'belts', price: 8.20, weight: 0.4 },
  { sku: 'BE-4L500', name: 'Belt, 4L, 50 in', cat: 'belts', price: 8.60, weight: 0.4 },
  { sku: 'BE-4L540', name: 'Belt, 4L, 54 in', cat: 'belts', price: 9.00, weight: 0.4 },
  { sku: 'BE-4L570', name: 'Belt, 4L, 57 in', cat: 'belts', price: 9.25, weight: 0.4 },
  { sku: 'BE-4L600', name: 'Belt, 4L, 60 in', cat: 'belts', price: 9.45, weight: 0.4 },
  { sku: 'BE-4L640', name: 'Belt, 4L, 64 in', cat: 'belts', price: 9.95, weight: 0.4 },
  { sku: 'BE-4L680', name: 'Belt, 4L, 68 in', cat: 'belts', price: 10.40, weight: 0.4 },
  { sku: 'BE-4L750', name: 'Belt, 4L, 75 in', cat: 'belts', price: 11.50, weight: 0.4 },
  { sku: 'FV-STD', name: 'Float valve, 1/4 in compression', cat: 'valves', price: 9.30, weight: 0.4 },
  { sku: 'FV-HD', name: 'Float valve, brass, heavy duty', cat: 'valves', price: 15.55, weight: 0.6 },
  { sku: 'FV-LP', name: 'Float valve, low profile', cat: 'valves', price: 11.40, weight: 0.4 },
  { sku: 'OV-PIPE', name: 'Overflow pipe and nut', cat: 'valves', price: 5.15, weight: 0.3 },
  { sku: 'TB-25', name: 'Copper tube, 1/4 in x 25 ft', cat: 'valves', price: 31.15, weight: 1.8 },
  { sku: 'PT-25', name: 'Poly tube, 1/4 in x 25 ft', cat: 'valves', price: 7.25, weight: 0.5 },
  { sku: 'SD-VLV', name: 'Saddle valve, self piercing', cat: 'valves', price: 10.35, weight: 0.4 },
  { sku: 'SPD-4', name: 'Water spider, 4 port', cat: 'valves', price: 6.20, weight: 0.2 },
  { sku: 'SPD-8', name: 'Water spider, 8 port', cat: 'valves', price: 9.30, weight: 0.3 },
  { sku: 'SW-6P', name: 'Wall switch, 6 position', cat: 'controls', price: 20.75, weight: 0.6 },
  { sku: 'SW-ROT', name: 'Rotary switch, in cabinet', cat: 'controls', price: 15.55, weight: 0.4 },
  { sku: 'TH-DIG', name: 'Digital cooler thermostat, 115 V', cat: 'controls', price: 67.55, weight: 1.0 },
  { sku: 'TH-REM', name: 'Thermostat with remote', cat: 'controls', price: 93.55, weight: 1.3 },
  { sku: 'RL-PMP', name: 'Pump relay', cat: 'controls', price: 23.85, weight: 0.5 },
  { sku: 'CP-30', name: 'Motor capacitor, 30 mfd', cat: 'controls', price: 13.45, weight: 0.3 },
  { sku: 'WT-DESC', name: 'Descaler, 1 qt', cat: 'treatment', price: 10.45, weight: 2.3, caseQty: 12, casePrice: 8.15 },
  { sku: 'WT-TAB', name: 'Scale and odor tablets, jar', cat: 'treatment', price: 13.60, weight: 1.1, caseQty: 12, casePrice: 10.61 },
  { sku: 'WT-PAN', name: 'Pan coating, asphalt, 1 qt', cat: 'treatment', price: 17.80, weight: 2.9, caseQty: 12, casePrice: 13.88 },
  { sku: 'WT-BAG', name: 'Zinc anode bag', cat: 'treatment', price: 12.55, weight: 1.0 },
  { sku: 'CV-3434', name: 'Canvas cover, 34 x 34 x 36 in, side', cat: 'covers', price: 36.70, weight: 3.6 },
  { sku: 'CV-4242', name: 'Canvas cover, 42 x 42 x 38 in, side', cat: 'covers', price: 47.20, weight: 4.5 },
  { sku: 'CV-D34', name: 'Canvas cover, 34 x 34 x 40 in, down', cat: 'covers', price: 38.80, weight: 3.8 },
  { sku: 'CV-D42', name: 'Canvas cover, 42 x 42 x 45 in, down', cat: 'covers', price: 50.35, weight: 4.9 },
  { sku: 'CV-WIN', name: 'Window cooler cover', cat: 'covers', price: 29.35, weight: 2.4 },
  { sku: 'CL-W28', name: 'Window cooler, 2,800 CFM', cat: 'coolers', price: 513.45, weight: 88 },
  { sku: 'CL-S45', name: 'Side draft cooler, 4,500 CFM, no motor', cat: 'coolers', price: 765.45, weight: 158 },
  { sku: 'CL-D45', name: 'Down draft cooler, 4,500 CFM, no motor', cat: 'coolers', price: 786.45, weight: 162 },
  { sku: 'CL-S65', name: 'Side draft cooler, 6,500 CFM, no motor', cat: 'coolers', price: 943.95, weight: 194 },
  { sku: 'CL-D65', name: 'Down draft cooler, 6,500 CFM, no motor', cat: 'coolers', price: 975.45, weight: 199 },
  { sku: 'CL-R65', name: 'Rigid media cooler, 6,500 CFM, side', cat: 'coolers', price: 1626.45, weight: 236 }
];

// Staging copy. In production the order service supplies this list.
var ACCOUNTS = [
  { acct: 'TR-104', name: 'Transmountain Mechanical', tier: 'C', pct: 15 },
  { acct: 'TR-107', name: 'Sunset Heights Property Care', tier: 'A', pct: 10 },
  { acct: 'TR-112', name: 'Lower Valley Air and Heat', tier: 'B', pct: 12 },
  { acct: 'TR-115', name: 'Scenic Drive Refrigeration', tier: 'C', pct: 15 },
  { acct: 'TR-118', name: 'Mission Trail Maintenance', tier: 'A', pct: 10 },
  { acct: 'TR-121', name: 'Franklin Peak HVAC', tier: 'C', pct: 15 },
  { acct: 'TR-126', name: 'Cielo Vista Apartments', tier: 'A', pct: 10 },
  { acct: 'TR-130', name: 'Rio Bravo Cooling Service', tier: 'B', pct: 12 },
  { acct: 'TR-133', name: 'Montana Avenue Mobile Home Park', tier: 'B', pct: 12 },
  { acct: 'TR-139', name: 'Borderplex Handyman', tier: 'A', pct: 10 },
  { acct: 'TR-142', name: 'Five Points Rooftop Service', tier: 'C', pct: 15 },
  { acct: 'TR-147', name: 'Chamizal Facilities Group', tier: 'B', pct: 12 },
  { acct: 'TR-151', name: 'Socorro Road Rentals', tier: 'A', pct: 10 },
  { acct: 'TR-158', name: 'Northeast Comfort Air', tier: 'B', pct: 12 }
];

// pads = how many pads the cooler takes
var FIT = [
  { brand: 'Mesa Breeze', model: 'MB-3000S', discharge: 'Side', pad: 'AP-2828', pads: 3, pump: 'PU-3500', belt: 'BE-4L420' },
  { brand: 'Mesa Breeze', model: 'MB-3000D', discharge: 'Down', pad: 'AP-2828', pads: 4, pump: 'PU-3500', belt: 'BE-4L460' },
  { brand: 'Mesa Breeze', model: 'MB-4000S', discharge: 'Side', pad: 'AP-2834', pads: 3, pump: 'PU-5500', belt: 'BE-4L500' },
  { brand: 'Mesa Breeze', model: 'MB-4000D', discharge: 'Down', pad: 'AP-2834', pads: 4, pump: 'PU-5500', belt: 'BE-4L540' },
  { brand: 'Mesa Breeze', model: 'MB-4800S', discharge: 'Side', pad: 'AP-3036', pads: 3, pump: 'PU-5500', belt: 'BE-4L540' },
  { brand: 'Mesa Breeze', model: 'MB-4800D', discharge: 'Down', pad: 'AP-2834', pads: 4, pump: 'PU-5500', belt: 'BE-4L570' },
  { brand: 'Mesa Breeze', model: 'MB-5500S', discharge: 'Side', pad: 'AP-3036', pads: 3, pump: 'PU-5500', belt: 'BE-4L570' },
  { brand: 'Mesa Breeze', model: 'MB-5500D', discharge: 'Down', pad: 'AP-3036', pads: 4, pump: 'PU-5500', belt: 'BE-4L600' },
  { brand: 'Mesa Breeze', model: 'MB-6500S', discharge: 'Side', pad: 'AP-3440', pads: 3, pump: 'PU-7500', belt: 'BE-4L640' },
  { brand: 'Mesa Breeze', model: 'MB-6500D', discharge: 'Down', pad: 'AP-3440', pads: 4, pump: 'PU-7500', belt: 'BE-4L680' },
  { brand: 'Alta Vista Air', model: 'AV35S', discharge: 'Side', pad: 'AP-2830', pads: 3, pump: 'PU-3500', belt: 'BE-4L460' },
  { brand: 'Alta Vista Air', model: 'AV35D', discharge: 'Down', pad: 'AP-2830', pads: 4, pump: 'PU-3500', belt: 'BE-4L500' },
  { brand: 'Alta Vista Air', model: 'AV45S', discharge: 'Side', pad: 'AP-2834', pads: 3, pump: 'PU-5500', belt: 'BE-4L540' },
  { brand: 'Alta Vista Air', model: 'AV45D', discharge: 'Down', pad: 'AP-2834', pads: 4, pump: 'PU-5500', belt: 'BE-4L570' },
  { brand: 'Alta Vista Air', model: 'AV55S', discharge: 'Side', pad: 'AP-3040', pads: 3, pump: 'PU-5500', belt: 'BE-4L600' },
  { brand: 'Alta Vista Air', model: 'AV55D', discharge: 'Down', pad: 'AP-3036', pads: 4, pump: 'PU-5500', belt: 'BE-4L640' },
  { brand: 'Alta Vista Air', model: 'AV65S', discharge: 'Side', pad: 'AP-3440', pads: 3, pump: 'PU-7500', belt: 'BE-4L640' },
  { brand: 'Alta Vista Air', model: 'AV65D', discharge: 'Down', pad: 'AP-3440', pads: 4, pump: 'PU-7500', belt: 'BE-4L750' },
  { brand: 'Alta Vista Air', model: 'AV75S', discharge: 'Side', pad: 'AP-3640', pads: 3, pump: 'PU-7500', belt: 'BE-4L750' },
  { brand: 'ColdRanger', model: 'CR-280S', discharge: 'Side', pad: 'AP-2428', pads: 3, pump: 'PU-3500', belt: 'BE-4L420' },
  { brand: 'ColdRanger', model: 'CR-340S', discharge: 'Side', pad: 'AP-2929', pads: 3, pump: 'PU-3500', belt: 'BE-4L460' },
  { brand: 'ColdRanger', model: 'CR-340D', discharge: 'Down', pad: 'AP-2929', pads: 4, pump: 'PU-3500', belt: 'BE-4L500' },
  { brand: 'ColdRanger', model: 'CR-450S', discharge: 'Side', pad: 'PP-2834', pads: 3, pump: 'PU-5500', belt: 'BE-4L540' },
  { brand: 'ColdRanger', model: 'CR-450D', discharge: 'Down', pad: 'PP-2834', pads: 4, pump: 'PU-5500', belt: 'BE-4L570' },
  { brand: 'ColdRanger', model: 'CR-560S', discharge: 'Side', pad: 'PP-3036', pads: 3, pump: 'PU-7500', belt: 'BE-4L570' },
  { brand: 'ColdRanger', model: 'CR-560D', discharge: 'Down', pad: 'PP-3036', pads: 4, pump: 'PU-7500', belt: 'BE-4L640' },
  { brand: 'ColdRanger', model: 'CR-650D', discharge: 'Down', pad: 'PP-3440', pads: 4, pump: 'PU-7500', belt: 'BE-4L680' },
  { brand: 'Pecos Air', model: 'PA4200S', discharge: 'Side', pad: 'AP-2634', pads: 3, pump: 'PU-5500', belt: 'BE-4L500' },
  { brand: 'Pecos Air', model: 'PA4200D', discharge: 'Down', pad: 'AP-2634', pads: 4, pump: 'PU-5500', belt: 'BE-4L540' },
  { brand: 'Pecos Air', model: 'PA4900S', discharge: 'Side', pad: 'AP-3036', pads: 3, pump: 'PU-5500', belt: 'BE-4L570' },
  { brand: 'Pecos Air', model: 'PA4900D', discharge: 'Down', pad: 'AP-3036', pads: 4, pump: 'PU-5500', belt: 'BE-4L600' },
  { brand: 'Pecos Air', model: 'PA5800S', discharge: 'Side', pad: 'AP-3636', pads: 3, pump: 'PU-7500', belt: 'BE-4L600' },
  { brand: 'Pecos Air', model: 'PA5800D', discharge: 'Down', pad: 'AP-3636', pads: 4, pump: 'PU-7500', belt: 'BE-4L680' },
  { brand: 'Pecos Air', model: 'PA6800S', discharge: 'Side', pad: 'AP-3640', pads: 3, pump: 'PU-7500', belt: 'BE-4L680' },
  { brand: 'Pecos Air', model: 'PA6800D', discharge: 'Down', pad: 'AP-3440', pads: 4, pump: 'PU-7500', belt: 'BE-4L750' },
  { brand: 'Pecos Air', model: 'PA7500D', discharge: 'Down', pad: 'AP-3640', pads: 4, pump: 'PU-7523', belt: 'BE-4L750' },
  { brand: 'Sandia', model: 'SD24S', discharge: 'Side', pad: 'AP-2424', pads: 3, pump: 'PU-3500', belt: 'BE-4L420' },
  { brand: 'Sandia', model: 'SD33S', discharge: 'Side', pad: 'PP-2429', pads: 3, pump: 'PU-3500', belt: 'BE-4L460' },
  { brand: 'Sandia', model: 'SD33D', discharge: 'Down', pad: 'PP-2429', pads: 4, pump: 'PU-3500', belt: 'BE-4L500' },
  { brand: 'Sandia', model: 'SD44S', discharge: 'Side', pad: 'AP-2834', pads: 3, pump: 'PU-5500', belt: 'BE-4L540' },
  { brand: 'Sandia', model: 'SD44D', discharge: 'Down', pad: 'AP-2834', pads: 4, pump: 'PU-5500', belt: 'BE-4L540' },
  { brand: 'Sandia', model: 'SD52S', discharge: 'Side', pad: 'AP-3036', pads: 3, pump: 'PU-5500', belt: 'BE-4L570' },
  { brand: 'Sandia', model: 'SD52D', discharge: 'Down', pad: 'AP-3036', pads: 4, pump: 'PU-5500', belt: 'BE-4L600' },
  { brand: 'Sandia', model: 'SD62S', discharge: 'Side', pad: 'AP-3440', pads: 3, pump: 'PU-7500', belt: 'BE-4L640' },
  { brand: 'Sandia', model: 'SD62D', discharge: 'Down', pad: 'AP-3440', pads: 4, pump: 'PU-7500', belt: 'BE-4L680' },
  { brand: 'Sandia', model: 'SD70S', discharge: 'Side', pad: 'AP-3640', pads: 3, pump: 'PU-7523', belt: 'BE-4L680' },
  { brand: 'Sandia', model: 'SD70D', discharge: 'Down', pad: 'AP-3640', pads: 4, pump: 'PU-7523', belt: 'BE-4L750' },
  { brand: 'Llano', model: 'LL-4500S', discharge: 'Side', pad: 'AP-2834', pads: 3, pump: 'PU-5500', belt: 'BE-4L540' },
  { brand: 'Llano', model: 'LL-4500D', discharge: 'Down', pad: 'AP-2834', pads: 4, pump: 'PU-5500', belt: 'BE-4L570' },
  { brand: 'Llano', model: 'LL-5000S', discharge: 'Side', pad: 'AP-3036', pads: 3, pump: 'PU-5500', belt: 'BE-4L570' },
  { brand: 'Llano', model: 'LL-5000D', discharge: 'Down', pad: 'AP-3036', pads: 4, pump: 'PU-5500', belt: 'BE-4L600' },
  { brand: 'Llano', model: 'LL-6000S', discharge: 'Side', pad: 'AP-3636', pads: 3, pump: 'PU-7500', belt: 'BE-4L640' },
  { brand: 'Llano', model: 'LL-6000D', discharge: 'Down', pad: 'AP-3636', pads: 4, pump: 'PU-7500', belt: 'BE-4L680' },
  { brand: 'Llano', model: 'LL-7000S', discharge: 'Side', pad: 'AP-3640', pads: 3, pump: 'PU-7500', belt: 'BE-4L680' },
  { brand: 'Llano', model: 'LL-7000D', discharge: 'Down', pad: 'AP-3640', pads: 4, pump: 'PU-7500', belt: 'BE-4L750' }
];

if (typeof module === 'object' && module.exports) module.exports = { CATALOG: CATALOG, ACCOUNTS: ACCOUNTS, FIT: FIT };
```

## new-site-test-results.xlsx

[Open the file](output/new-site-test-results.xlsx) · Excel workbook, 77 KB

**Sheet: Summary**

| New web site: test results, June 25, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Go Friday June 26, with the settings.js and catalog.js in this folder. |   |   |   |   |   |
| 167 orders | Right | Too little | Amount | Too much | Amount |
| With Friday's settings | 154 | 6 | 90.92 | 7 | 27.43 |
| As Dylan sent it | 69 | 78 | 973.84 | 20 | 134.56 |
| Amounts include sales tax. Right means right to the cent. The 7 charged too much are all trade accounts. The 6 charged too little all got free delivery they hadn't earned. |   |   |   |   |   |
| Trade pricing and free delivery: what each choice would do to the same orders |   |   |   |   |   |
| Choice | Right | Too little | Amount | Too much | Amount |
| Friday's settings (chosen) | 154 | 6 | 90.92 | 7 | 27.43 |
| Leave pads and treatment in trade pricing | 145 | 22 | 768.2 | 0 | 0 |
| Trade pricing off | 137 | 4 | 64.94 | 26 | 398.2 |
| Free delivery from \$321 at list, not \$250 | 156 | 0 | 0 | 11 | 98.86 |
| Zone delivery off, flat \$15 as today | 89 | 23 | 115.43 | 55 | 378.89 |
| Why \$250 stays. \$321 is the lowest whole dollar that never gives delivery away by mistake, but it charges people who spent over \$250 and were promised it free. In these orders that is 3 retail customers and 1 trade account. Retail customers have no month end credit. If Curtis would rather charge … |   |   |   |   |   |
| How I tested |   |   |   |   |   |
| Ran all 167 orders through Dylan's own pricing code, then again through the actual cart screen in Chrome with Friday's files. Both gave the same total on every order. |   |   |   |   |   |
| Worked out what each order should be separately, from the counter sheet and price book. Where the trade letter and the counter sheet cover the same thing, they agree. |   |   |   |   |   |
| Ran the orders 21 days later, June 29 to July 12, to keep the weekday and time and to take in the July 4 weekend. |   |   |   |   |   |
| Priced the second order of each double normally, because I can't prove the customer didn't mean it. The three second orders come to \$568.36. |   |   |   |   |   |
| Reran the 75 retail orders that have a pump or motor with code BEATHEAT, June 29 to July 5. 73 came out right and 2 got free delivery they shouldn't have. |   |   |   |   |   |
| What I could not test |   |   |   |   |   |
| The order service on the server. It is what actually charges the customer. The three Friday test orders cover it. |   |   |   |   |   |
| How payment is taken. There is no card box on the new checkout screen, so I'm assuming it works the way it does today. |   |   |   |   |   |
| Real iPhones and Android phones. I used Chrome at six phone sizes. |   |   |   |   |   |
| The other sheets |   |   |   |   |   |
| Problems: what is wrong, steps to repeat it, what we are doing, what Dylan needs to fix. |   |   |   |   |   |
| Orders: one row each, new site against what it should be. |   |   |   |   |   |
| Order lines: the same orders, part by part. |   |   |   |   |   |
| File changes: each value I changed, and when it goes back. |   |   |   |   |   |
| Friday checks: launch morning and what to watch after. |   |   |   |   |   |

**Sheet: Problems**

| What I found, how to see it again, and what we are doing for now |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Dylan: use your rc3 files as you left them (env on staging), opened at index.html?asof=2026-06-29T09:15:00-06:00 unless the steps give another time. Clear the cart between tests. Dollar amounts are from the 167 orders. |   |   |   |   |   |   |   |   |
| No. | Status | Where | What is wrong | Make it happen again | Orders it hit, as Dylan sent it | What we are doing for now | What will still be wrong | For Dylan |
| 1 | Part off | Trade price on cases | The site takes the tier discount off the case price as well. The counter sheet says one or the other, whichever is lower, never both. | 1. Add 12 of AP-2834.<br>2. Trade account TR-104.<br>Shows \$4.93 each, \$59.16.<br>Should be the case price, \$5.80 each, \$69.60. | 17 of the 38 trade orders. \$677.30 too little, with tax, in two weeks. | Took pads and treatment out of trade.categories. Trade accounts get the case price on full cases. Everything else except complete coolers still gets the tier price. | Trade accounts pay list on less than a case of pads or treatment, and on anode bags (WT-BAG) at any quantity. 7 orders, \$27.43 too much with tax. Curtis credits it at month end. The cart still says "15% off list" for the account while those lines show no discount. | cart.js lines 67 to 79, priceLine. Work out the case price and the tier price separately, both from list, and take the lower. Then pads and treatment go back in trade.categories. |
| 2 | Turned off | Sales tax on delivery | With lineTax on, delivery and UPS charges to Texas addresses carry no sales tax. The counter sheet taxes the whole order. Texas counts a seller's delivery charge as part of the price when the goods are taxable, so the old site had it right and the release notes have it wrong. | 1. Add 1 of MO-12S1.<br>2. Local delivery, ZIP 79912.<br>Tax shows \$8.91.<br>Should be \$9.90, which is 8.25% of \$107.95 plus \$12.00. | 65 orders. \$75.47 of tax not collected in two weeks. We would owe it anyway. | lineTax off. Tax is worked out on the whole order, delivery included, as today. | Dana's register import won't take web orders, so she keeps keying them in. At her count of a dozen a day and four minutes each, that is about 48 minutes a day. | cart.js line 123, taxFor. Give the shipping charge its own tax line when lineTax is on. Dana should confirm the rule with the Comptroller or our accountant before this changes. Line by line rounding can also differ from the whole order by a cent or so. |
| 3 | Turned off | Model number search | Typing a down draft model brings up the side draft kit. The search drops the last S or D, then takes the first match. The customer gets 3 pads instead of 4, usually the wrong belt, and for three models the wrong size pad (MB-4800D, AV55D, PA6800D). Opened pads don't come back. | 1. What fits my cooler?<br>2. Type MB-4800D.<br>Shows MB-4800S: 3 of AP-3036, belt BE-4L540.<br>Should be 4 of AP-2834, belt BE-4L570. | Can't tell from the orders. 25 of the 27 down draft models on the fit chart come up wrong. | fitFinder2 off. Customers pick the model from a list, as today. I checked all 55 models in the list against the fit chart and all 55 are right. | No typing in a model number. | app.js line 125, modelKey, and findModel below it. Try an exact match first. If only the S or D is missing and both exist, ask which one. |
| 4 | Turned off | BEATHEAT banner on phones | On a phone the yellow banner is stuck to the bottom of the screen and sits on top of the Place order button. Scrolled all the way down, none of the button can be tapped. The order can't be finished. | 1. Phone, or a browser window about 390 wide.<br>2. Site clock June 29: index.html?asof=2026-06-29T09:15:00-06:00<br>3. Add anything, open the cart, scroll to the bottom.<br>The banner covers the button. Same at 320, 360, 375, 390, 412 and 430 wide. | 98 of the 167 orders came from phones. | showBanner off. The code itself still works. A shorter headline doesn't fix it. Most of the button is still covered. | No BEATHEAT message anywhere on the site, on any screen. Customers get the code from the radio and the postcard. | styles.css line 86. Leave room under the cart for the banner, or don't pin it on the cart page. There is one switch for phones and desktops. |
| 5 | Fixed | Delivery day cutoff | The site's clock is set to Phoenix, which is an hour behind El Paso until November 1. Between noon and 1 pm it still promises today, and Darnell is gone by 12:15. Same from 10 to 11 on Saturday. It passed in February because the two cities match in winter. | 1. index.html?asof=2026-06-29T12:30:00-06:00<br>2. Add anything, local delivery, ZIP 79912.<br>Shows "Arrives: Today, Monday June 29".<br>Should be Tuesday June 30. | With problem 6, the wrong day on 21 of 72 truck orders. 15 of those promised too early. | Set the cutoffs an hour early, 11 and 9, which is noon and 10 am here. All 72 days now come out right, and so does every five minutes from June 26 to October 31. | Nothing until November 1. After that it would cut off an hour early, so nobody gets promised too soon. | cart.js line 21, SHOP\_TZ. Use 'America/Denver'. Cutoffs go back to 12 and 10 in settings.js in the same release. |
| 6 | Fixed | July 4 holiday | The closed list has Friday July 3. We are open and delivering that day, and closed Saturday the 4th. | 1. index.html?asof=2026-07-03T13:30:00-06:00<br>2. Add anything, local delivery, ZIP 79912.<br>Shows Saturday July 4.<br>Should be Monday July 6. | Counted in problem 5. | Changed 2026-07-03 to 2026-07-04 in closedDates. | Nothing this year. The list stops at Christmas, so January 1, 2027 needs adding before New Year's. | None. |
| 7 | Fixed | BEATHEAT end time | The code quits at 6 pm on July 4, not midnight on July 5. A date with no time is read as midnight UTC, which is 6 pm here the evening before. The site also says "through July 4". | 1. index.html?asof=2026-07-05T12:00:00-06:00<br>2. Add 1 of MO-12S1, code BEATHEAT.<br>Shows "That code isn't active right now."<br>Should take 10% off, \$97.16. | None of the old orders had a code. I reran the 75 retail orders with a pump or motor as if they used it June 29 to July 5. The site refused 10. | Put a time on both dates. The code now works Friday 6 am through 11:59 pm on July 5 and is refused at 12:01 am on the 6th. | Customers whose computer is on Central time see "Good through July 6". It still ends at midnight here. | cart.js lines 48 and 52. Compare dates on the shop's clock and print the end date on the shop's clock. |
| 8 | Fixed | Old carts, old prices | A cart left on the old site comes back with the old prices in it, and that is what the customer pays. The counter sheet says the price on the day they order. | 1. In the browser console, on the site:<br>localStorage.setItem('hueco\_cart', '{"items":\[{"sku":"MO-34S2","n":1,"price":154.95},{"sku":"AP-3440","n":4,"price":8.69}\]}')<br>2. Reload and open the cart.<br>Parts come to \$189.71.<br>Should be \$204.55. | Can't tell from the orders. Old carts never expire, so there could be any number out there. | Gave the new site its own cart name, hueco\_cart\_v4. New carts save and always show the current price. | Anyone with a cart on the old site starts with an empty one. The old carts are still in their browsers, not deleted. | app.js line 54, loadCart. Bring over the part and quantity only, never the price. Then old carts under hueco\_cart can be picked up. |
| 9 | Fixed | Case price, AP-3036 | 30 x 36 aspen pad has the old case price, \$5.83. The price book says \$6.24. | Add 12 of AP-3036.<br>Shows \$5.83 each.<br>Should be \$6.24. | 11 orders, 396 pads. \$175.73 too little with tax. | Corrected in catalog.js. | Nothing. | None. |
| 10 | Fixed | Price, PU-7500 | 7,500 CFM 115 V pump is \$43.95 in the file. The price book says \$34.95. | Add 1 of PU-7500.<br>Shows \$43.95.<br>Should be \$34.95. | 15 orders, 17 pumps. \$157.42 too much with tax. | Corrected in catalog.js. | Nothing. | None. |
| 11 | Fixed | Price, BE-4L750 | 75 in belt has the old price, \$10.95. The price book says \$11.50. | Add 1 of BE-4L750.<br>Shows \$10.95.<br>Should be \$11.50. | None in these two weeks. | Corrected in catalog.js. I checked every other part, price, case price, weight, account and fit chart line against rev 3 and they all match. The two 230 V motors at the old price are right. The price book holds them to August 1. | Nothing. | None. |
| 12 | Still wrong | Free delivery | The site decides on free delivery from list price, before case, trade or BEATHEAT pricing. The rule is \$250 after discounts. | 1. Add 24 of PP-3440.<br>2. Local delivery, ZIP 79928.<br>Parts come to \$208.56 and delivery is free.<br>Should be \$18.00. | 6 of 72 truck orders. \$90.92 given away in two weeks, with tax. BEATHEAT adds a few more: 2 of the 75 in that test. | Left freeOver at \$250. No setting gets this right. Anyone at \$250 or more gets free delivery, as the truck says, and we eat the rest. See the Summary sheet for what the other choices cost. | About \$45 a week in delivery fees we should have charged. | cart.js lines 117 and 146, and the shipping call in priceOrder. Pass the discounted total (merch) to shipping, not the list total (goods). |
| 13 | Still wrong | Double orders | Tapping Place order twice sends two orders with two numbers. The button stays live while the first one goes. The customer only sees the second number. | 1. Add anything, fill in name and mobile.<br>2. Tap Place order twice, quickly.<br>3. TEST\_QUEUE in the console has two orders. | The old site does it too: HC-41894/41895, HC-41953/41954 and HC-42014/42015, 2 to 4 seconds apart. | Can't be fixed in settings. Dana and Curtis look for twins (same name, same parts, same minute) before anything is keyed or pulled, and call the customer if unsure. | About 3 doubles every two weeks, going by the old orders. | app.js line 235, placeOrder. Turn the button off until the order service answers. Reuse one order number per cart. |
| 14 | Still wrong | State doesn't check the ZIP | Tax follows the State box, and nothing checks it against the ZIP. An El Paso address with NM picked pays no tax. A New Mexico customer who leaves it on TX pays tax they don't owe. | 1. Add 1 of MO-12S1.<br>2. Local delivery, ZIP 79912, State NM.<br>Tax shows \$0.00.<br>Should be \$9.90. | None. All 167 states match their ZIPs. | Can't be fixed in settings. Dana checks tax against the ZIP when she keys the order. | Rare, but possible. | app.js, currentOrder. Set the state from the ZIP, and always use TX for the truck. |
| 15 | Check Friday | What the order service charges | The site sends each order to the service with the discounted price already in it. cart.js starts from that price if it is there. If the service works the order out again from what it receives, trade and BEATHEAT come off twice. I can't see the service from here. | 1. Cart with 1 of MO-34S2, account TR-104. The cart says \$153.99.<br>2. Run the lines as sent back through Cart.priceOrder.<br>Comes to \$130.89. | Unknown. It would be every trade and BEATHEAT order with a discounted line. | Three real test orders right after the files go up Friday. See the Friday checks sheet. | Unknown until Friday morning. | app.js line 245, and line.unit in cart.js priceLine. Send part and quantity only. Also, the order time goes over as text, and promoActive refuses BEATHEAT if it gets text. |
| 16 | Amanda to decide | Trade accounts are public | catalog.js lists all 14 account numbers, business names and tiers. Anyone who looks at the page source can read it. Anyone who types a number gets that account's price. The site needs the list to show trade prices. | 1. Open the site, View source, catalog.js.<br>2. Or type TR-104 in any cart. | None. | Left as it was, names included. Curtis checks that the name on each trade order fits the account. If you'd rather not show the names, each one in catalog.js can be changed to 'on file' and the prices still work in the cart. | The numbers and tiers stay readable either way while trade pricing is on. | Look accounts up on the server, with a PIN or the account's ZIP. The comment in catalog.js says the service supplies this list, but app.js line 25 reads it from the file. |
| 17 | Avoid | Don't turn savedCart off by itself | With savedCart off and the old cart name, the site breaks for anyone who has a cart from the old site. No parts show at all. | 1. Use the old cart from problem 8.<br>2. Set savedCart to false, leave storageKey as hueco\_cart.<br>3. Reload. The parts list is empty. | Not counted. | savedCart is on, with the new cart name, so it can't happen. | Nothing, as long as storageKey stays hueco\_cart\_v4. | app.js line 66, welcomeBack. Don't read saved.lines when it isn't there. |
| 18 | Not a fault | Saved carts stay on one device | A cart is kept in the browser it was filled in. One filled at work will not be there on the phone. No setting changes that. | Fill a cart in one browser and open the site in another. | None. | On. People who come back on the same device find their cart. | It does half of what Amanda described. | Carts that follow the customer need a sign in or an emailed link. |
| 19 | Small | UPS at an exact weight limit | When an order weighs exactly 5 lb, 10 lb and so on, some combinations get the next rate up. | 1. Add 3 of AP-2634 and 1 of PU-STR, 5.0 lb.<br>2. UPS, ZIP 88001, NM.<br>Shows \$17.25.<br>Should be \$13.60. | None. All 25 UPS charges are right. | Nothing. Too rare to act on. | A few dollars too much, once in a while. | cart.js line 147. Round the weight to a tenth before looking up the rate. |
| 20 | Small | Special order items | The 6,500 CFM media set (RM-KIT65) is a 4 day special order, but the cart promises the next truck like anything else. CL-R65 needs a lift gate and the site doesn't say so. | Add RM-KIT65, local delivery, ZIP 79912.<br>It promises the next truck day. | None ordered in these two weeks. | Curtis calls anyone who orders either one. | The wrong day shows in the cart. | Add a lead time to the catalog and use it in deliveryDay. |
| 21 | Small | Search and account typing | Search finds "30 x 36" but not "30x36", and "AP-3036" but not "AP3036". TR104 without the dash isn't recognized, and the order can still go through at list. | Type 30x36 in Search parts. 0 parts.<br>Type TR104 as the trade account. "We can't find that trade account." | None. | Nothing. | Some callers will say the part isn't there. | app.js line 91, and account() in cart.js. Ignore spaces and dashes. |

**Sheet: Orders**

| All 167 web orders, June 8 to 21, run through the new site |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each order is run 21 days later, same weekday and time, so June 29 to July 12. Nobody had a promo code. "Should be" is worked separately from the counter sheet and price book. Difference is the new site minus what it should be. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | New site, Friday's settings |   |   |   | Should be |   |
| Order | Placed, El Paso time | Run as | Trade account | Device | How | ZIP | State | Parts | Old site total | Parts | Delivery | Tax | Total | Parts | Delivery |
| HC-41873 | 2026-06-08 07:52 | 2026-06-29 07:52 | TR-104 | Phone | Truck | 79912 | TX | 48 x AP-3036, 3 x PU-5500 | 400.19 | 366.96 | 0 | 30.27 | 397.23 | 366.96 | 0 |
| HC-41874 | 2026-06-08 08:04 | 2026-06-29 08:04 |   | Desktop | Pickup | 79936 | TX | 3 x AP-3440, 1 x PU-7500, 1 x FV-HD, 2 x WT-TAB | 108.11 | 105.6 | 0 | 8.71 | 114.31 | 105.6 | 0 |
| HC-41875 | 2026-06-08 08:11 | 2026-06-29 08:11 | TR-133 | Desktop | Truck | 79915 | TX | 48 x AP-2834 | 298.38 | 278.4 | 0 | 22.97 | 301.37 | 278.4 | 0 |
| HC-41876 | 2026-06-08 10:56 | 2026-06-29 10:56 | TR-112 | Phone | Pickup | 79927 | TX | 1 x MO-34S1, 1 x BE-4L680 | 151.38 | 132.66 | 0 | 10.94 | 143.6 | 132.66 | 0 |
| HC-41877 | 2026-06-08 11:30 | 2026-06-29 11:30 |   | Desktop | Truck | 79922 | TX | 4 x AP-3636, 1 x BE-4L680 | 62.84 | 45.8 | 12 | 4.77 | 62.57 | 45.8 | 12 |
| HC-41878 | 2026-06-08 12:14 | 2026-06-29 12:14 |   | Phone | Truck | 79925 | TX | 3 x AP-2834, 1 x PU-5500 | 65.3 | 48.2 | 12 | 4.97 | 65.17 | 48.2 | 12 |
| HC-41879 | 2026-06-08 16:41 | 2026-06-29 16:41 |   | Phone | Truck | 79821 | TX | 12 x AP-2834, 1 x PU-5500 | 113.78 | 96.05 | 28 | 10.23 | 134.28 | 96.05 | 28 |
| HC-41880 | 2026-06-08 16:52 | 2026-06-29 16:52 |   | Desktop | Truck | 79938 | TX | 3 x AP-2929, 1 x BE-4L460, 1 x MO-12S1 | 152.97 | 135.95 | 18 | 12.7 | 166.65 | 135.95 | 18 |
| HC-41881 | 2026-06-08 18:28 | 2026-06-29 18:28 |   | Desktop | Truck | 79932 | TX | 1 x PU-5500, 1 x CP-30 | 57.26 | 39.9 | 12 | 4.28 | 56.18 | 39.9 | 12 |
| HC-41882 | 2026-06-08 20:01 | 2026-06-29 20:01 |   | Desktop | Pickup | 79924 | TX | 4 x AP-3636, 1 x BE-4L680, 1 x TB-25 | 79.02 | 76.95 | 0 | 6.35 | 83.3 | 76.95 | 0 |
| HC-41883 | 2026-06-09 07:46 | 2026-06-30 07:46 | TR-121 | Phone | Pickup | 79930 | TX | 36 x AP-3440, 4 x BE-4L640 | 311.93 | 301.68 | 0 | 24.89 | 326.57 | 301.68 | 0 |
| HC-41884 | 2026-06-09 08:15 | 2026-06-30 08:15 |   | Phone | Truck | 79915 | TX | 1 x BE-4L420 | 24.35 | 7.85 | 12 | 1.64 | 21.49 | 7.85 | 12 |
| HC-41885 | 2026-06-09 08:57 | 2026-06-30 08:57 |   | Phone | Truck | 79912 | TX | 1 x PU-7500, 1 x BE-4L640, 1 x OV-PIPE | 67.54 | 50.05 | 12 | 5.12 | 67.17 | 50.05 | 12 |
| HC-41886 | 2026-06-09 09:20 | 2026-06-30 09:20 |   | Phone | Truck | 79924 | TX | 1 x CL-S45, 1 x MO-12S2 | 935.23 | 895 | 0 | 73.84 | 968.84 | 895 | 0 |
| HC-41887 | 2026-06-09 09:38 | 2026-06-30 09:38 |   | Desktop | Truck | 79927 | TX | 4 x AP-3036, 1 x FV-STD, 1 x RL-PMP | 82.33 | 64.35 | 18 | 6.79 | 89.14 | 64.35 | 18 |
| HC-41888 | 2026-06-09 10:18 | 2026-06-30 10:18 | TR-139 | Desktop | Pickup | 79925 | TX | 4 x AP-2834 | 29.4 | 29 | 0 | 2.39 | 31.39 | 26.12 | 0 |
| HC-41889 | 2026-06-09 11:44 | 2026-06-30 11:44 |   | Phone | UPS | 79830 | TX | 3 x AP-2929, 1 x PU-3500, 1 x BE-4L460 | 67.72 | 48.1 | 17.25 | 5.39 | 70.74 | 48.1 | 17.25 |
| HC-41890 | 2026-06-09 12:41 | 2026-06-30 12:41 |   | Phone | Truck | 79936 | TX | 1 x MO-12S1, 1 x BE-4L540 | 133.73 | 116.95 | 18 | 11.13 | 146.08 | 116.95 | 18 |
| HC-41891 | 2026-06-09 13:42 | 2026-06-30 13:42 | TR-158 | Phone | Truck | 79924 | TX | 2 x MO-12S2 | 275.93 | 228 | 0 | 18.81 | 246.81 | 228 | 12 |
| HC-41892 | 2026-06-09 15:12 | 2026-06-30 15:12 | TR-115 | Phone | Truck | 79904 | TX | 48 x AP-3036 | 319.16 | 299.52 | 0 | 24.71 | 324.23 | 299.52 | 0 |
| HC-41893 | 2026-06-09 15:49 | 2026-06-30 15:49 |   | Desktop | Truck | 79928 | TX | 3 x AP-3640, 1 x BE-4L680 | 56.14 | 39.2 | 18 | 4.72 | 61.92 | 39.2 | 18 |
| HC-41894 | 2026-06-09 19:04 | 2026-06-30 19:04 |   | Phone | Pickup | 79905 | TX | 3 x AP-3036, 2 x FV-HD, 1 x MO-34S1 | 196.71 | 194.85 | 0 | 16.08 | 210.93 | 194.85 | 0 |
| HC-41895 | 2026-06-09 19:04 | 2026-06-30 19:04 |   | Phone | Pickup | 79905 | TX | 3 x AP-3036, 2 x FV-HD, 1 x MO-34S1 | 196.71 | 194.85 | 0 | 16.08 | 210.93 | 194.85 | 0 |
| HC-41896 | 2026-06-09 20:02 | 2026-06-30 20:02 |   | Phone | Pickup | 79930 | TX | 1 x PU-5500 | 27.01 | 26.45 | 0 | 2.18 | 28.63 | 26.45 | 0 |
| HC-41897 | 2026-06-09 20:53 | 2026-06-30 20:53 |   | Phone | Truck | 79928 | TX | 2 x MO-12S2 | 275.93 | 259.1 | 0 | 21.38 | 280.48 | 259.1 | 0 |
| HC-41898 | 2026-06-09 21:59 | 2026-06-30 21:59 |   | Desktop | Pickup | 79915 | TX | 4 x AP-2634, 1 x PU-5500, 1 x BE-4L540 | 63.54 | 62.45 | 0 | 5.15 | 67.6 | 62.45 | 0 |
| HC-41899 | 2026-06-10 07:15 | 2026-07-01 07:15 | TR-142 | Desktop | Pickup | 79901 | TX | 24 x AP-2834, 24 x AP-3036, 12 x WT-TAB | 423.73 | 416.28 | 0 | 34.34 | 450.62 | 416.28 | 0 |
| HC-41900 | 2026-06-10 09:06 | 2026-07-01 09:06 |   | Phone | Truck | 79936 | TX | 24 x AP-3440, 6 x AP-2834 | 240.9 | 222.06 | 0 | 18.32 | 240.38 | 222.06 | 18 |
| HC-41901 | 2026-06-10 11:15 | 2026-07-01 11:15 | TR-118 | Phone | Pickup | 79907 | TX | 2 x PU-5500, 2 x FV-STD | 73.39 | 64.36 | 0 | 5.31 | 69.67 | 64.36 | 0 |
| HC-41902 | 2026-06-10 12:22 | 2026-07-01 12:22 |   | Desktop | Truck | 79912 | TX | 4 x AP-3036 | 47.8 | 31.2 | 12 | 3.56 | 46.76 | 31.2 | 12 |
| HC-41903 | 2026-06-10 13:10 | 2026-07-01 13:10 |   | Phone | Truck | 79905 | TX | 6 x AP-2828, 1 x PU-3500 | 75.66 | 58.5 | 12 | 5.82 | 76.32 | 58.5 | 12 |
| HC-41904 | 2026-06-10 15:23 | 2026-07-01 15:23 |   | Desktop | UPS | 79701 | TX | 1 x PU-5500, 2 x FV-STD, 1 x MO-34S2 | 251.74 | 212.4 | 34.75 | 20.39 | 267.54 | 212.4 | 34.75 |
| HC-41905 | 2026-06-10 16:01 | 2026-07-01 16:01 |   | Phone | UPS | 88021 | NM | 1 x BE-4L500, 3 x RM-0812 | 157.94 | 140.75 | 23.9 | 0 | 164.65 | 140.75 | 23.9 |
| HC-41906 | 2026-06-10 17:22 | 2026-07-01 17:22 |   | Desktop | UPS | 88021 | NM | 3 x PP-2429, 1 x MO-34V2, 1 x OV-PIPE | 219.12 | 185.8 | 34.75 | 0 | 220.55 | 185.8 | 34.75 |
| HC-41907 | 2026-06-10 20:36 | 2026-07-01 20:36 |   | Tablet | UPS | 88001 | NM | 3 x AP-3036, 1 x PU-5500, 1 x BE-4L570, 1 x FV-LP | 83.81 | 70.5 | 17.25 | 0 | 87.75 | 70.5 | 17.25 |
| HC-41908 | 2026-06-10 21:04 | 2026-07-01 21:04 |   | Desktop | UPS | 79852 | TX | 3 x AP-2834, 1 x PU-5500, 1 x WT-TAB, 1 x MO-34S2 | 268.43 | 229.15 | 34.75 | 21.77 | 285.67 | 229.15 | 34.75 |
| HC-41909 | 2026-06-10 23:47 | 2026-07-01 23:47 |   | Phone | Pickup | 79925 | TX | 1 x PU-5500, 1 x BE-4L600, 1 x FV-HD | 52.92 | 51.45 | 0 | 4.24 | 55.69 | 51.45 | 0 |
| HC-41910 | 2026-06-11 07:35 | 2026-07-02 07:35 | TR-104 | Desktop | Truck | 79912 | TX | 1 x MO-34S2, 1 x MO-13S1, 1 x BE-4L640 | 291.61 | 233.29 | 0 | 19.25 | 252.54 | 233.29 | 12 |
| HC-41911 | 2026-06-11 08:02 | 2026-07-02 08:02 | TR-112 | Phone | Truck | 79927 | TX | 60 x AP-2828, 6 x FV-STD | 385.48 | 356.28 | 0 | 29.39 | 385.67 | 356.28 | 0 |
| HC-41912 | 2026-06-11 08:20 | 2026-07-02 08:20 |   | Tablet | Pickup | 79927 | TX | 3 x AP-3040, 1 x BE-4L600 | 35.68 | 35.1 | 0 | 2.9 | 38 | 35.1 | 0 |
| HC-41913 | 2026-06-11 09:25 | 2026-07-02 09:25 |   | Phone | Pickup | 79928 | TX | 12 x AP-3440, 1 x PU-7500 | 125.95 | 124.23 | 0 | 10.25 | 134.48 | 124.23 | 0 |
| HC-41914 | 2026-06-11 10:12 | 2026-07-02 10:12 |   | Desktop | Pickup | 79938 | TX | 1 x PU-5500, 1 x BE-4L540 | 36.31 | 35.45 | 0 | 2.92 | 38.37 | 35.45 | 0 |
| HC-41915 | 2026-06-11 12:07 | 2026-07-02 12:07 |   | Desktop | Truck | 79904 | TX | 1 x PU-5500, 1 x FV-STD | 52.93 | 35.75 | 12 | 3.94 | 51.69 | 35.75 | 12 |
| HC-41916 | 2026-06-11 13:05 | 2026-07-02 13:05 | TR-151 | Desktop | Truck | 79927 | TX | 3 x AP-3036, 1 x PU-5500 | 66.92 | 47.21 | 18 | 5.38 | 70.59 | 44.87 | 18 |
| HC-41917 | 2026-06-11 15:41 | 2026-07-02 15:41 | TR-126 | Desktop | Pickup | 79925 | TX | 4 x PU-3500 | 82.05 | 72.36 | 0 | 5.97 | 78.33 | 72.36 | 0 |
| HC-41918 | 2026-06-11 17:21 | 2026-07-02 17:21 |   | Desktop | Truck | 79924 | TX | 3 x AP-3036 | 39.91 | 23.4 | 12 | 2.92 | 38.32 | 23.4 | 12 |
| HC-41919 | 2026-06-11 17:54 | 2026-07-02 17:54 |   | Phone | UPS | 79852 | TX | 3 x PP-3036, 1 x PU-7500, 1 x FV-STD, 1 x WT-TAB, 1 x TH-DIG | 175.93 | 152.4 | 17.25 | 14 | 183.65 | 152.4 | 17.25 |
| HC-41920 | 2026-06-11 20:59 | 2026-07-02 20:59 |   | Phone | Truck | 79936 | TX | 12 x PP-3036, 1 x BE-4L640, 1 x CV-D42 | 168.83 | 148.86 | 18 | 13.77 | 180.63 | 148.86 | 18 |
| HC-41921 | 2026-06-11 21:05 | 2026-07-02 21:05 |   | Phone | Truck | 79903 | TX | 1 x PU-3500, 2 x WT-TAB | 64.79 | 47.3 | 12 | 4.89 | 64.19 | 47.3 | 12 |
| HC-41922 | 2026-06-12 07:00 | 2026-07-03 07:00 | TR-126 | Phone | Truck | 79925 | TX | 60 x AP-3036, 24 x WT-TAB | 657.29 | 629.04 | 0 | 51.9 | 680.94 | 629.04 | 0 |
| HC-41923 | 2026-06-12 07:46 | 2026-07-03 07:46 |   | Desktop | Truck | 79928 | TX | 4 x AP-3440 | 53.87 | 37.2 | 18 | 4.55 | 59.75 | 37.2 | 18 |
| HC-41924 | 2026-06-12 08:01 | 2026-07-03 08:01 |   | Desktop | Pickup | 79924 | TX | 3 x AP-2834, 1 x BE-4L540, 1 x WT-TAB | 45.37 | 44.35 | 0 | 3.66 | 48.01 | 44.35 | 0 |
| HC-41925 | 2026-06-12 08:22 | 2026-07-03 08:22 | TR-147 | Desktop | Pickup | 79903 | TX | 1 x MO-12S1 | 108.2 | 95 | 0 | 7.84 | 102.84 | 95 | 0 |
| HC-41926 | 2026-06-12 09:15 | 2026-07-03 09:15 | TR-104 | Phone | Pickup | 79912 | TX | 24 x AP-3640 | 186.8 | 184.32 | 0 | 15.21 | 199.53 | 184.32 | 0 |
| HC-41927 | 2026-06-12 09:29 | 2026-07-03 09:29 |   | Phone | UPS | 79735 | TX | 3 x AP-2834 | 40.72 | 21.75 | 17.25 | 3.22 | 42.22 | 21.75 | 17.25 |
| HC-41928 | 2026-06-12 09:43 | 2026-07-03 09:43 |   | Phone | Pickup | 79936 | TX | 1 x CL-D65, 1 x MO-34S1 | 1146.31 | 1115.8 | 0 | 92.05 | 1207.85 | 1115.8 | 0 |

… (112 more rows and more columns in the original file)

**Sheet: Order lines**

| Every line on those orders, price each |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Order | Part no. | Description | Qty | Old site, each | New site, each | Should be, each | Site priced it as | Difference on the line | Note |
| HC-41873 | AP-3036 | Aspen pad, 30 x 36 in | 48 | 5.83 | 6.24 | 6.24 | Case price | 0 |   |
| HC-41873 | PU-5500 | Pump, up to 5,500 CFM, 115 V | 3 | 24.95 | 22.48 | 22.48 | Trade C | 0 |   |
| HC-41874 | AP-3440 | Aspen pad, 34 x 40 in | 3 | 8.69 | 9.3 | 9.3 | List | 0 |   |
| HC-41874 | PU-7500 | Pump, up to 7,500 CFM, 115 V | 1 | 32.95 | 34.95 | 34.95 | List | 0 |   |
| HC-41874 | FV-HD | Float valve, brass, heavy duty | 1 | 14.95 | 15.55 | 15.55 | List | 0 |   |
| HC-41874 | WT-TAB | Scale and odor tablets, jar | 2 | 12.95 | 13.6 | 13.6 | List | 0 |   |
| HC-41875 | AP-2834 | Aspen pad, 28 x 34 in | 48 | 5.43 | 5.8 | 5.8 | Case price | 0 |   |
| HC-41876 | MO-34S1 | Motor, 3/4 hp, 1 speed, 115 V | 1 | 129.95 | 123.51 | 123.51 | Trade B | 0 |   |
| HC-41876 | BE-4L680 | Belt, 4L, 68 in | 1 | 9.89 | 9.15 | 9.15 | Trade B | 0 |   |
| HC-41877 | AP-3636 | Aspen pad, 36 x 36 in | 4 | 8.29 | 8.85 | 8.85 | List | 0 |   |
| HC-41877 | BE-4L680 | Belt, 4L, 68 in | 1 | 9.89 | 10.4 | 10.4 | List | 0 |   |
| HC-41878 | AP-2834 | Aspen pad, 28 x 34 in | 3 | 6.79 | 7.25 | 7.25 | List | 0 |   |
| HC-41878 | PU-5500 | Pump, up to 5,500 CFM, 115 V | 1 | 24.95 | 26.45 | 26.45 | List | 0 |   |
| HC-41879 | AP-2834 | Aspen pad, 28 x 34 in | 12 | 5.43 | 5.8 | 5.8 | Case price | 0 |   |
| HC-41879 | PU-5500 | Pump, up to 5,500 CFM, 115 V | 1 | 24.95 | 26.45 | 26.45 | List | 0 |   |
| HC-41880 | AP-2929 | Aspen pad, 29 x 29 in | 3 | 6.19 | 6.6 | 6.6 | List | 0 |   |
| HC-41880 | BE-4L460 | Belt, 4L, 46 in | 1 | 7.79 | 8.2 | 8.2 | List | 0 |   |
| HC-41880 | MO-12S1 | Motor, 1/2 hp, 1 speed, 115 V | 1 | 99.95 | 107.95 | 107.95 | List | 0 |   |
| HC-41881 | PU-5500 | Pump, up to 5,500 CFM, 115 V | 1 | 24.95 | 26.45 | 26.45 | List | 0 |   |
| HC-41881 | CP-30 | Motor capacitor, 30 mfd | 1 | 12.95 | 13.45 | 13.45 | List | 0 |   |
| HC-41882 | AP-3636 | Aspen pad, 36 x 36 in | 4 | 8.29 | 8.85 | 8.85 | List | 0 |   |
| HC-41882 | BE-4L680 | Belt, 4L, 68 in | 1 | 9.89 | 10.4 | 10.4 | List | 0 |   |
| HC-41882 | TB-25 | Copper tube, 1/4 in x 25 ft | 1 | 29.95 | 31.15 | 31.15 | List | 0 |   |
| HC-41883 | AP-3440 | Aspen pad, 34 x 40 in | 36 | 6.95 | 7.44 | 7.44 | Case price | 0 |   |
| HC-41883 | BE-4L640 | Belt, 4L, 64 in | 4 | 9.49 | 8.46 | 8.46 | Trade C | 0 |   |
| HC-41884 | BE-4L420 | Belt, 4L, 42 in | 1 | 7.49 | 7.85 | 7.85 | List | 0 |   |
| HC-41885 | PU-7500 | Pump, up to 7,500 CFM, 115 V | 1 | 32.95 | 34.95 | 34.95 | List | 0 |   |
| HC-41885 | BE-4L640 | Belt, 4L, 64 in | 1 | 9.49 | 9.95 | 9.95 | List | 0 |   |
| HC-41885 | OV-PIPE | Overflow pipe and nut | 1 | 4.95 | 5.15 | 5.15 | List | 0 |   |
| HC-41886 | CL-S45 | Side draft cooler, 4,500 CFM, no motor | 1 | 729 | 765.45 | 765.45 | List | 0 |   |
| HC-41886 | MO-12S2 | Motor, 1/2 hp, 2 speed, 115 V | 1 | 119.95 | 129.55 | 129.55 | List | 0 |   |
| HC-41887 | AP-3036 | Aspen pad, 30 x 36 in | 4 | 7.29 | 7.8 | 7.8 | List | 0 |   |
| HC-41887 | FV-STD | Float valve, 1/4 in compression | 1 | 8.95 | 9.3 | 9.3 | List | 0 |   |
| HC-41887 | RL-PMP | Pump relay | 1 | 22.95 | 23.85 | 23.85 | List | 0 |   |
| HC-41888 | AP-2834 | Aspen pad, 28 x 34 in | 4 | 6.79 | 7.25 | 6.53 | List | 2.88 | AP-2834 should be \$6.53 each, tier A. Site charges list, \$7.25. |
| HC-41889 | AP-2929 | Aspen pad, 29 x 29 in | 3 | 6.19 | 6.6 | 6.6 | List | 0 |   |
| HC-41889 | PU-3500 | Pump, up to 3,500 CFM, 115 V | 1 | 18.95 | 20.1 | 20.1 | List | 0 |   |
| HC-41889 | BE-4L460 | Belt, 4L, 46 in | 1 | 7.79 | 8.2 | 8.2 | List | 0 |   |
| HC-41890 | MO-12S1 | Motor, 1/2 hp, 1 speed, 115 V | 1 | 99.95 | 107.95 | 107.95 | List | 0 |   |
| HC-41890 | BE-4L540 | Belt, 4L, 54 in | 1 | 8.59 | 9 | 9 | List | 0 |   |
| HC-41891 | MO-12S2 | Motor, 1/2 hp, 2 speed, 115 V | 2 | 119.95 | 114 | 114 | Trade B | 0 |   |
| HC-41892 | AP-3036 | Aspen pad, 30 x 36 in | 48 | 5.83 | 6.24 | 6.24 | Case price | 0 |   |
| HC-41893 | AP-3640 | Aspen pad, 36 x 40 in | 3 | 8.99 | 9.6 | 9.6 | List | 0 |   |
| HC-41893 | BE-4L680 | Belt, 4L, 68 in | 1 | 9.89 | 10.4 | 10.4 | List | 0 |   |
| HC-41894 | AP-3036 | Aspen pad, 30 x 36 in | 3 | 7.29 | 7.8 | 7.8 | List | 0 |   |
| HC-41894 | FV-HD | Float valve, brass, heavy duty | 2 | 14.95 | 15.55 | 15.55 | List | 0 |   |
| HC-41894 | MO-34S1 | Motor, 3/4 hp, 1 speed, 115 V | 1 | 129.95 | 140.35 | 140.35 | List | 0 |   |
| HC-41895 | AP-3036 | Aspen pad, 30 x 36 in | 3 | 7.29 | 7.8 | 7.8 | List | 0 |   |
| HC-41895 | FV-HD | Float valve, brass, heavy duty | 2 | 14.95 | 15.55 | 15.55 | List | 0 |   |
| HC-41895 | MO-34S1 | Motor, 3/4 hp, 1 speed, 115 V | 1 | 129.95 | 140.35 | 140.35 | List | 0 |   |
| HC-41896 | PU-5500 | Pump, up to 5,500 CFM, 115 V | 1 | 24.95 | 26.45 | 26.45 | List | 0 |   |
| HC-41897 | MO-12S2 | Motor, 1/2 hp, 2 speed, 115 V | 2 | 119.95 | 129.55 | 129.55 | List | 0 |   |
| HC-41898 | AP-2634 | Aspen pad, 26 x 34 in | 4 | 6.29 | 6.75 | 6.75 | List | 0 |   |
| HC-41898 | PU-5500 | Pump, up to 5,500 CFM, 115 V | 1 | 24.95 | 26.45 | 26.45 | List | 0 |   |
| HC-41898 | BE-4L540 | Belt, 4L, 54 in | 1 | 8.59 | 9 | 9 | List | 0 |   |
| HC-41899 | AP-2834 | Aspen pad, 28 x 34 in | 24 | 5.43 | 5.8 | 5.8 | Case price | 0 |   |
| HC-41899 | AP-3036 | Aspen pad, 30 x 36 in | 24 | 5.83 | 6.24 | 6.24 | Case price | 0 |   |
| HC-41899 | WT-TAB | Scale and odor tablets, jar | 12 | 10.1 | 10.61 | 10.61 | Case price | 0 |   |

… (288 more rows in the original file)

**Sheet: File changes**

| What I changed in settings.js and catalog.js |   |   |   |   |   |
|---|---|---|---|---|---|
| Nothing else in either file is different, apart from comments next to the changes. |   |   |   |   |   |
| File | Setting | Dylan sent | Friday | Why | When it goes back |
| settings.js | env | 'staging' | 'production' | Turns the site live. On staging, orders go to a test queue. | Stays. |
| settings.js | features.fitFinder2 | true | false | Problem 3. Wrong parts for down draft coolers. | When Dylan fixes the model match. |
| settings.js | features.lineTax | true | false | Problem 2. No tax on Texas delivery. | When delivery is taxed too, and Dana has confirmed the rule. |
| settings.js | trade.categories | all departments except coolers | took out 'pads' and 'treatment' | Problem 1. Tier came off the case price. | Same release as the fix to priceLine. |
| settings.js | promo.start | '2026-06-26' | '2026-06-26T00:00:00-06:00' | Problem 7. Same day, with the time spelled out. | Stays. Promo is over July 5. |
| settings.js | promo.end | '2026-07-05' | '2026-07-05T23:59:59-06:00' | Problem 7. Code quit a day early. | Stays. |
| settings.js | promo.showBanner | true | false | Problem 4. Covers the Place order button on phones. | If Dylan fixes the phone layout before July 5. |
| settings.js | delivery.cutoffHour | 12 | 11 | Problem 5. Site clock is an hour behind. 11 there is noon here. | Back to 12 in the same release as the clock fix, or on November 1. |
| settings.js | delivery.cutoffHourSat | 10 | 9 | Problem 5. 9 there is 10 am here. | Back to 10 at the same time. |
| settings.js | delivery.closedDates | '2026-07-03' | '2026-07-04' | Problem 6. We close on the day itself. | Stays. Add 2027 dates before New Year's. |
| settings.js | cart.storageKey | 'hueco\_cart' | 'hueco\_cart\_v4' | Problem 8. Old carts bring old prices. | Stays, or new carts get lost too. |
| catalog.js | AP-3036 casePrice | 5.83 | 6.24 | Problem 9. Price book rev 3. | Stays. |
| catalog.js | PU-7500 price | 43.95 | 34.95 | Problem 10. Price book rev 3. | Stays. |
| catalog.js | BE-4L750 price | 10.95 | 11.50 | Problem 11. Price book rev 3. | Stays. |
| settings.js | Left on |   | tradePricing, caseBreaks, heatPromo, routeDelivery, savedCart | Tested with the settings above. |   |
| settings.js | delivery.freeOver | 250 | 250, not changed | Problem 12. Left alone on purpose. See Summary. |   |

**Sheet: Friday checks**

| Friday morning and the first two weeks |   |   |   |   |
|---|---|---|---|---|
| When | Who | Do this | What you should see | If you don't |
| 6:00 am | Curtis | Copy up settings.js and catalog.js from this folder. Not the two in the site folder. | No purple STAGING bar at the top. Search AP-3036: \$7.80, case \$6.24. Search PU-7500: \$34.95. | The old files are still up. Copy them again. |
| 6:05 am | Curtis | Real order 1, no account, no code: 1 of MO-12S1, pickup. | Cart \$116.86, and the order arrives at \$116.86. | Stop. If a plain order is wrong, call Amanda before customers find it. |
| 6:05 am | Curtis | Real order 2, account TR-104: 1 of MO-34S2, pickup. | Cart \$153.99, and the order arrives at \$153.99. If it arrives at \$130.89, the discount came off twice (Problem 15). | Set tradePricing to false in settings.js and copy it up again. Accounts pay list and Curtis credits them. |
| 6:05 am | Curtis | Real order 3, code BEATHEAT: 1 of MO-12S1, pickup. | Cart \$105.18, and the order arrives at \$105.18. \$94.65 means it came off twice. \$116.86 means the code was dropped. | Call Amanda. Turning heatPromo off kills a code that is on 6,000 postcards, so fixing those orders by hand may be better. |
| 6:15 am | Curtis | Cancel the three test orders so nobody pulls them. |   |   |
| Thursday | Counter | Postcards land Thursday and the code starts Friday at 6 am. Tell anyone who calls early. |   |   |
| Every day | Dana | As you key web orders, look for twins: same name, same parts, same minute. | About 3 pairs in two weeks, going by the old orders. | Call the customer, then cancel one. |
| Every day | Dana | Check the tax against the ZIP. Texas ZIPs pay 8.25%, delivery included. |   |   |
| Every day | Curtis | Check that the name on a trade order fits the account. Call anyone who orders RM-KIT65 or CL-R65. |   |   |
| Month end | Curtis | Credit trade accounts for pads and treatment sold at list: the tier percent, plus tax. These are lines under a full case, and WT-BAG at any quantity. | 7 orders and \$27.43 in the two weeks I ran. |   |
| July 1 | Dylan | First: trade price on cases (1), free delivery (12), double orders (13), banner (4). Then tax on delivery (2), the clock (5) and the model search (3). | The File changes sheet says which settings go back with each fix. |   |
| If it goes badly | Amanda | Dylan's notes have no steps for going back to the old site, and the server only takes these two files from us. If something big breaks before July 1, the choices are to turn a switch off or take orders by phone. |   | Don't turn savedCart off without keeping storageKey as it is now (Problem 17). |

## note-to-amanda.docx

[Open the file](output/note-to-amanda.docx) · Word document, 38 KB

**To:** Amanda Greene **Cc:** Curtis Park, Dana Elliott **From:** Joseph Hall **Date:** Thursday, June 25, 2026

#### New web site: go on Friday, with some things off

**Go, but only with the two files I'm handing over, not the ones Dylan left.** I ran the last two weeks' 167 web orders through both. With Dylan's files, 98 come out wrong. With these, 154 are right to the cent. Seven trade orders are charged too much, \$27.43 in all, and Curtis can credit those. Six get free delivery they shouldn't, \$90.92 in all. Staying on the old site would mean no new prices, no trade pricing and no BEATHEAT.

##### What's on and what's off

| **New prices**                  | **On**                            | Three didn't match the price book, so I fixed them: 30 x 36 aspen by the case (\$6.24), the 7,500 CFM 115 V pump (\$34.95) and the 75 in belt (\$11.50).                                                                                                                                                               |
|---------------------------------|-----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Trade pricing**               | **On, except pads and treatment** | Curtis, the site takes the tier off the case price too. That would have cost us \$677 in two weeks, so pads and treatment are out of it. Accounts still get the case price on full cases, and their tier price on everything else but coolers.                                                                         |
| **BEATHEAT**                    | **Code on, banner off**           | The code works from launch through midnight July 5. On phones the banner covers the Place order button, and 98 of the 167 orders came from phones. So the site itself won't mention the code.                                                                                                                          |
| **Delivery days and zone fees** | **On**                            | All 72 truck orders got the right day, with the noon and 10 am cutoffs, open July 3 and closed July 4.                                                                                                                                                                                                                 |
| **Saved carts**                 | **On, new carts only**            | Carts left on the old site would come back at the old prices, so those customers start empty. Amanda, a cart stays on the device it was filled on. One filled at work won't show up on the phone.                                                                                                                      |
| **Typing a model number**       | **Off**                           | It shows side draft parts for 25 of our 27 down draft models. Customers pick from a list, as today.                                                                                                                                                                                                                    |
| **Tax on each line**            | **Off**                           | Dana, I'm sorry, this means you keep keying web orders. Turned on, it stops charging tax on delivery and UPS. Texas does tax those, so the old site had it right and Dylan's notes don't. We would have come up \$75 short in two weeks. Please check with the Comptroller or our accountant before anyone changes it. |

##### What will still be wrong until Dylan can fix it (July 1 or after)

- **Small trade orders of pads and treatment pay list.** That is anything under a full case, plus anode bags. Our letter promised otherwise. Curtis, please tell the accounts, starting with Transmountain and Five Points, and credit these at month end.

- **Free delivery comes too easily.** The site counts \$250 before discounts, not after. I left it, at about \$45 a week, because a higher number would charge people who really did spend \$250, and it's painted on the truck.

- **Tapping Place order twice sends two orders.** The old site does it too, three times in these two weeks. Dana and Curtis, please look for twins before anything is keyed or pulled.

- **Tax follows the State box, not the ZIP.** If a customer picks the wrong state, the tax is wrong. Dana, please check it as you key.

- **The trade list can be seen.** Anyone who digs into the page can read all 14 account numbers, names and tiers. Amanda, if you want the names out before Friday, tell me. The prices still work without them.

##### Friday at 6 am

I can't test the server that takes the orders, and that is what actually charges people. Curtis, right after the files go up, please place the three test orders on the Friday checks sheet in the workbook. If the trade one comes in too low, turn trade pricing off and credit the accounts. Dylan left no steps for going back to the old site, so if something bigger breaks, we take orders by phone.

## settings.js

[Open the file](output/settings.js) · JavaScript code, 3 KB

```
/*
 * settings.js  -  Hueco Cooler Supply web store 4.0.0-rc3
 * The switches and values the shop can change without a code release.
 */
var SETTINGS = {

  env: 'production',               // was 'staging'. Live from Friday June 26, 2026
  orderUrl: '/api/orders',

  features: {
    tradePricing:  true,
    caseBreaks:    true,
    heatPromo:     true,
    routeDelivery: true,
    savedCart:     true,
    fitFinder2:    false,          // OFF: shows side draft parts for down draft coolers. Customers pick from the list
    lineTax:       false           // OFF: it leaves the sales tax off Texas delivery and UPS charges
  },

  trade: {
    // categories that get the account's tier discount
    // 'pads' and 'treatment' are out until cart.js stops taking the tier off the case price.
    // Put them back when Dylan has fixed that.
    categories: ['media', 'pumps', 'motors', 'belts', 'valves', 'controls', 'covers']
  },

  promo: {
    code: 'BEATHEAT',
    percent: 10,
    categories: ['pumps', 'motors'],
    start: '2026-06-26T00:00:00-06:00',
    end: '2026-07-05T23:59:59-06:00',   // needs the time. The date alone stops the code at 6 pm on July 4
    headline: 'Beat the Heat: 10% off every pump and motor with code BEATHEAT',
    showBanner: false              // OFF: on phones it sits on top of the Place order button. The code still works
  },

  delivery: {
    // The site's clock is an hour behind El Paso until November 1, so 11 here is noon and 9 is 10 am.
    // Put back 12 and 10 when Dylan fixes the clock, or on November 1, whichever is first.
    cutoffHour: 11,                // Monday to Friday, 24-hour
    cutoffHourSat: 9,
    cutoffText: 'Order by noon Monday to Friday, or 10 am Saturday, for delivery the same day.',
    closedDates: ['2026-01-01', '2026-05-25', '2026-07-04', '2026-09-07', '2026-11-26', '2026-12-25'],
    freeOver: 250,
    flatRate: 15,                  // used when routeDelivery is off
    zones: [
      { name: 'Zone 1', fee: 12, zips: ['79901', '79902', '79903', '79904', '79905', '79912', '79915', '79922', '79924', '79925', '79930', '79932', '79934', '79935'] },
      { name: 'Zone 2', fee: 18, zips: ['79907', '79927', '79928', '79936', '79938', '79835'] },
      { name: 'Zone 3', fee: 28, zips: ['79821', '79836', '79838', '79849'] }
    ]
  },

  ups: {
    brackets: [
      { upTo: 2,  rate: 10.95 },
      { upTo: 5,  rate: 13.60 },
      { upTo: 10, rate: 17.25 },
      { upTo: 20, rate: 23.90 },
      { upTo: 40, rate: 34.75 },
      { upTo: 70, rate: 49.50 }
    ],
    perLbOver: 0.82
  },

  tax: { TX: 0.0825 },

  cart: {
    storageKey: 'hueco_cart_v4'    // new name on purpose. Carts under the old name bring their old prices along
  }
};

if (typeof module === 'object' && module.exports) module.exports = SETTINGS;
```
