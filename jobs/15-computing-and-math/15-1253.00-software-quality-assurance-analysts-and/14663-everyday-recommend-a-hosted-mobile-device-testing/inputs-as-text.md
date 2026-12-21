# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KVT\_Ride\_regression\_suite\_inventory.xlsx

[Open the file](inputs/KVT_Ride_regression_suite_inventory.xlsx) · Excel workbook, 15 KB

**Sheet: Cases**

| Case | Area | Title | Platforms | Run type | Phone feature | Bench avg, Android (s) | Bench avg, iOS (s) | Apr trial set | Last reviewed | Owner |
|---|---|---|---|---|---|---|---|---|---|---|
| KR-101 | Account and sign-in | Create account with email and verification code | Android, iOS | Nightly |   | 60 | 66 | Y | 2025-10-31 | A. Moreno |
| KR-102 | Account and sign-in | Create account with an email already registered | Android, iOS | Nightly |   | 40 | 43 |   | 2025-12-04 | L. Hawkins |
| KR-103 | Account and sign-in | Sign in with valid password | Android, iOS | Nightly |   | 41 | 42 | Y | 2026-02-09 | T. Willis |
| KR-104 | Account and sign-in | Sign in with wrong password, lockout after five tries | Android, iOS | Nightly |   | 65 | 67 | Y | 2026-02-03 | T. Willis |
| KR-105 | Account and sign-in | Sign in with Face ID | iOS | Nightly | biometric |   | 55 |   | 2026-04-03 | L. Hawkins |
| KR-106 | Account and sign-in | Sign in with fingerprint | Android | Nightly | biometric | 45 |   |   | 2025-11-06 | A. Moreno |
| KR-107 | Account and sign-in | Biometric prompt cancelled, falls back to password | Android, iOS | Nightly | biometric | 124 | 132 | Y | 2025-10-20 | L. Hawkins |
| KR-108 | Account and sign-in | Reset password from emailed link | Android, iOS | Nightly |   | 90 | 94 |   | 2026-01-19 | L. Hawkins |
| KR-109 | Account and sign-in | Sign out clears active ticket from memory | Android, iOS | Nightly |   | 50 | 56 | Y | 2025-12-11 | A. Moreno |
| KR-110 | Account and sign-in | Session expiry after 30 days returns to sign-in | Android, iOS | Nightly |   | 44 | 48 |   | 2025-10-30 | A. Moreno |
| KR-111 | Account and sign-in | Change email address, old address notified | Android, iOS | Nightly |   | 58 | 60 |   | 2026-01-12 | L. Hawkins |
| KR-112 | Account and sign-in | Delete account with unused tickets on file | Android, iOS | Manual |   |   |   |   | 2026-03-09 | T. Willis |
| KR-113 | Account and sign-in | Sign in on second phone moves tickets | Android, iOS | Nightly |   | 81 | 86 | Y | 2026-02-19 | T. Willis |
| KR-121 | Ticket purchase | Buy single adult ride, stored card | Android, iOS | Nightly |   | 74 | 78 | Y | 2025-10-13 | T. Willis |
| KR-122 | Ticket purchase | Buy single reduced-fare ride | Android, iOS | Nightly |   | 118 | 124 | Y | 2025-11-17 | T. Willis |
| KR-123 | Ticket purchase | Buy day pass | Android, iOS | Nightly |   | 74 | 84 | Y | 2026-03-30 | A. Moreno |
| KR-124 | Ticket purchase | Buy 7-day pass | Android, iOS | Nightly |   | 82 | 93 |   | 2025-12-31 | L. Hawkins |
| KR-125 | Ticket purchase | Buy 31-day pass | Android, iOS | Nightly |   | 47 | 52 | Y | 2026-03-02 | L. Hawkins |
| KR-126 | Ticket purchase | Buy 10-ride bundle | Android, iOS | Nightly |   | 46 | 47 | Y | 2025-12-11 | L. Hawkins |
| KR-127 | Ticket purchase | Buy mixed basket, adult and youth | Android, iOS | Nightly |   | 102 | 111 | Y | 2025-10-06 | A. Moreno |
| KR-128 | Ticket purchase | Basket limit of ten tickets enforced | Android, iOS | Nightly |   | 93 | 102 |   | 2025-09-25 | T. Willis |
| KR-129 | Ticket purchase | Remove item from basket updates total | Android, iOS | Nightly |   | 77 | 83 |   | 2025-10-06 | L. Hawkins |
| KR-130 | Ticket purchase | Transfer price applied within 90 minutes | Android, iOS | Nightly | location | 65 | 67 | Y | 2025-10-27 | A. Moreno |
| KR-131 | Ticket purchase | Campus zone free fare for university ID holders | Android, iOS | Nightly | location | 94 | 107 |   | 2026-02-20 | L. Hawkins |
| KR-132 | Ticket purchase | Saturday service fare table loads | Android, iOS | Nightly |   | 88 | 94 |   | 2026-03-19 | A. Moreno |
| KR-133 | Ticket purchase | Fare change takes effect at service-day rollover | Android, iOS | Nightly |   | 75 | 81 | Y | 2025-12-17 | L. Hawkins |
| KR-134 | Ticket purchase | Promo code accepted, single use | Android, iOS | Nightly |   | 55 | 56 | Y | 2026-01-26 | A. Moreno |
| KR-135 | Ticket purchase | Promo code expired | Android, iOS | Nightly |   | 81 | 85 |   | 2026-01-15 | L. Hawkins |
| KR-136 | Ticket purchase | Purchase interrupted by incoming call | Android, iOS | Manual |   |   |   |   | 2026-01-28 | A. Moreno |
| KR-137 | Ticket purchase | Purchase interrupted by app switch | Android, iOS | Nightly |   | 44 | 48 | Y | 2025-11-26 | T. Willis |
| KR-138 | Ticket purchase | Double tap on Pay creates one order | Android, iOS | Nightly |   | 90 | 97 | Y | 2026-04-08 | A. Moreno |
| KR-141 | Payment | Add card, valid Visa test number | Android, iOS | Nightly |   | 34 | 39 | Y | 2026-02-03 | A. Moreno |
| KR-142 | Payment | Add card, failed postal code check | Android, iOS | Nightly |   | 53 | 56 | Y | 2026-02-26 | A. Moreno |
| KR-143 | Payment | Add card by camera scan | Android, iOS | Nightly | camera | 61 | 66 |   | 2026-01-19 | T. Willis |
| KR-144 | Payment | Declined card shows bank message | Android, iOS | Nightly |   | 63 | 69 | Y | 2026-03-02 | A. Moreno |
| KR-145 | Payment | Remove stored card | Android, iOS | Nightly |   | 70 | 77 |   | 2026-02-10 | A. Moreno |
| KR-146 | Payment | Set default card | Android, iOS | Nightly |   | 90 | 96 |   | 2025-11-12 | T. Willis |
| KR-147 | Payment | Pay with Apple Pay sandbox | iOS | Nightly | biometric |   | 38 |   | 2025-09-17 | L. Hawkins |
| KR-148 | Payment | Pay with Google Pay sandbox | Android | Nightly | biometric | 50 |   |   | 2026-04-07 | L. Hawkins |
| KR-149 | Payment | Apple Pay sheet dismissed | iOS | Nightly | biometric |   | 52 |   | 2025-09-23 | A. Moreno |
| KR-150 | Payment | Google Pay sheet dismissed | Android | Nightly | biometric | 48 |   |   | 2026-03-24 | T. Willis |
| KR-151 | Payment | Pay from stored value balance | Android, iOS | Nightly |   | 73 | 77 | Y | 2025-12-15 | A. Moreno |
| KR-152 | Payment | Stored value top-up at minimum and maximum | Android, iOS | Nightly |   | 59 | 61 |   | 2025-09-08 | A. Moreno |
| KR-153 | Payment | Split payment, stored value and card | Android, iOS | Nightly |   | 66 | 67 |   | 2025-12-19 | L. Hawkins |
| KR-154 | Payment | Card gateway timeout, order not created | Android, iOS | Nightly | network | 66 | 70 | Y | 2025-10-01 | T. Willis |
| KR-155 | Payment | Legacy PayPal checkout | Android, iOS | Retired |   |   |   |   | 2025-06-12 | T. Willis |
| KR-161 | Active ticket | Activate single ride, 90-minute timer starts | Android, iOS | Nightly |   | 69 | 75 | Y | 2025-12-08 | A. Moreno |
| KR-162 | Active ticket | Active ticket animation runs and color of the day matches | Android, iOS | Manual |   |   |   |   | 2026-01-20 | A. Moreno |
| KR-163 | Active ticket | Screen brightness raised on active ticket | Android, iOS | Weekly |   | 79 | 84 |   | 2026-01-08 | A. Moreno |
| KR-164 | Active ticket | Timer correct after phone clock moved back | Android, iOS | Nightly |   | 74 | 78 |   | 2025-09-10 | A. Moreno |
| KR-165 | Active ticket | Timer correct after restart of app | Android, iOS | Nightly |   | 30 | 34 | Y | 2025-09-02 | T. Willis |
| KR-166 | Active ticket | Activate two tickets for a companion | Android, iOS | Nightly |   | 136 | 142 | Y | 2025-09-29 | T. Willis |
| KR-167 | Active ticket | Expired ticket moves to history | Android, iOS | Nightly |   | 69 | 71 | Y | 2025-10-21 | L. Hawkins |
| KR-168 | Active ticket | Day pass expires at 3:00 a.m. service-day end | Android, iOS | Nightly |   | 47 | 49 | Y | 2025-11-14 | A. Moreno |
| KR-169 | Active ticket | Screenshot of active ticket blocked | Android | Nightly |   | 42 |   |   | 2025-10-10 | T. Willis |
| KR-170 | Active ticket | Screen recording hides code | iOS | Nightly |   |   | 65 |   | 2025-11-26 | A. Moreno |
| KR-171 | Active ticket | Add ticket to Apple Wallet | iOS | Manual |   |   |   |   | 2025-12-02 | A. Moreno |
| KR-172 | Active ticket | Home screen widget shows active ticket | Android | Nightly |   | 138 |   |   | 2026-04-09 | L. Hawkins |
| KR-181 | QR codes | Scan bus QR to board, valid ticket | Android, iOS | Nightly | camera | 108 | 119 | Y | 2025-12-08 | L. Hawkins |

… (68 more rows in the original file)

**Sheet: Nightly run**

| KVT Ride nightly regression run, as planned from July 1, 2026 |   |
|---|---|
| What runs | Every case marked Nightly, on each phone below for its platform. One session per case per phone. |
| Android phones | Galaxy A15 5G, Android 15 |
|   | Galaxy A16 5G, Android 16 |
|   | Moto G Power 5G (2024), Android 14 |
| iOS phones | iPhone 13, iOS 26 |
|   | iPhone 15, iOS 26 |
|   | iPhone 11, iOS 18 |
| Earliest start | 12:00 a.m. Central, after the fare table sync |
| Must be finished | 4:30 a.m. Central, when the staging database refresh begins |
| Nights | Weeknights. Plan on 260 nights for July 1, 2026 to June 30, 2027 |
| Retries | A failed case is retried once, straight away, in a new session |
| Weekly and Manual cases | Stay on the office bench. Not part of the hosted service run |
| Framework | Appium 2 with pytest, GitHub Actions runner in our Chicago office, tunnel to staging |
| Bench averages | Mean of the last 20 clean runs on the office bench, phones on USB, no session start time included |

## TO7\_Attachment\_B\_device\_testing\_service.docx

[Open the file](inputs/TO7_Attachment_B_device_testing_service.docx) · Word document, 39 KB

#### Attachment B: Hosted device testing service

Task Order 7 pays for one year of a hosted service that runs KVT Ride on real phones, from July 1, 2026 to June 30, 2027. This attachment sets out what the service must do and how the services are compared.

##### 1. Expected use

- The nightly regression run, as set out in the KVT Ride suite inventory.

- Live hands-on testing during the day, about 20 hours a month.

- Six named users: four at Halsted and two District staff who do acceptance testing.

##### 2. Mandatory requirements

A service must meet all six, on the plan and quantities recommended. A service that misses one is not given points, but the evaluation must say which one and by how much.

| **No.** | **Requirement**                                                                                                                                                                                                                                                                                                                    |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M1      | Real phones, both iOS and Android. Simulators and emulators do not count.                                                                                                                                                                                                                                                          |
| M2      | The phones on offer cover at least 75% of KVT Ride sessions from February 1 to April 30, 2026. A session is covered when the service has the same phone model on the same major OS version, in a U.S. data center. Carrier versions of one phone are the same model. Sessions that Analytics reports as (other) stay in the total. |
| M3      | The nightly run fits its window, with 15% of the window left over for retries and uneven loading. Base this on session times measured in the trial.                                                                                                                                                                                |
| M4      | QR scanning can be tested with a supplied camera image on both iOS and Android.                                                                                                                                                                                                                                                    |
| M5      | App builds, video and logs are stored in the United States, and the provider has a SOC 2 Type II report issued on or after May 1, 2025.                                                                                                                                                                                            |
| M6      | First-year cost is \$16,000 or less. Count everything needed for the use in section 1 and to meet M1 to M5, including one-time charges.                                                                                                                                                                                            |

##### 3. Points

[TABLE]

##### 4. Purchase terms

The District will issue the purchase order in its own name. It is exempt from sales and lease transaction taxes, so compare prices before tax. The District's standard terms are:

- No automatic renewal.

- Payment 45 days after invoice.

- The District may end the agreement if its board does not appropriate funds.

These terms are settled at purchase and carry no points. The evaluation should note where the recommended provider's quote differs from them.

## device\_lists\_2026-05-05.xlsx

[Open the file](inputs/device_lists_2026-05-05.xlsx) · Excel workbook, 15 KB

**Sheet: DevicePier**

| Manufacturer | Device | Model | OS | OS version | Data center | Units |
|---|---|---|---|---|---|---|
| Apple | iPhone 11 | iPhone12,1 | iOS | 17.7.2 | Columbus, US | 12 |
| Apple | iPhone 11 | iPhone12,1 | iOS | 18.5 | Columbus, US | 16 |
| Apple | iPhone 11 | iPhone12,1 | iOS | 26.2.1 | Ashburn, US | 11 |
| Apple | iPhone 11 Pro | iPhone12,3 | iOS | 18.5 | Columbus, US | 7 |
| Apple | iPhone 11 Pro | iPhone12,3 | iOS | 26.4 | Ashburn, US | 7 |
| Apple | iPhone 12 | iPhone13,2 | iOS | 17.6.1 | Ashburn, US | 13 |
| Apple | iPhone 12 | iPhone13,2 | iOS | 18.6.2 | Ashburn, US | 11 |
| Apple | iPhone 12 | iPhone13,2 | iOS | 26.3.1 | Columbus, US | 13 |
| Apple | iPhone 12 Pro | iPhone13,3 | iOS | 26.3.1 | Ashburn, US | 2 |
| Apple | iPhone 12 mini | iPhone13,1 | iOS | 26.4 | Frankfurt, DE | 2 |
| Apple | iPhone 13 | iPhone14,5 | iOS | 17.7.2 | Ashburn, US | 14 |
| Apple | iPhone 13 | iPhone14,5 | iOS | 18.5 | Ashburn, US | 13 |
| Apple | iPhone 13 | iPhone14,5 | iOS | 26.3.1 | Columbus, US | 13 |
| Apple | iPhone 13 | iPhone14,5 | iOS | 26.4 | Frankfurt, DE | 9 |
| Apple | iPhone 13 Pro | iPhone14,2 | iOS | 26.3.1 | Columbus, US | 6 |
| Apple | iPhone 13 Pro Max | iPhone14,3 | iOS | 18.7.2 | Columbus, US | 8 |
| Apple | iPhone 13 Pro Max | iPhone14,3 | iOS | 26.3.1 | Ashburn, US | 7 |
| Apple | iPhone 14 | iPhone14,7 | iOS | 17.6.1 | Ashburn, US | 11 |
| Apple | iPhone 14 | iPhone14,7 | iOS | 18.7.2 | Ashburn, US | 10 |
| Apple | iPhone 14 | iPhone14,7 | iOS | 26.3.1 | Columbus, US | 17 |
| Apple | iPhone 14 Plus | iPhone14,8 | iOS | 26.4 | Columbus, US | 4 |
| Apple | iPhone 14 Pro | iPhone15,2 | iOS | 18.7.2 | Columbus, US | 8 |
| Apple | iPhone 14 Pro | iPhone15,2 | iOS | 26.2.1 | Columbus, US | 8 |
| Apple | iPhone 14 Pro Max | iPhone15,3 | iOS | 26.3.1 | Columbus, US | 4 |
| Apple | iPhone 15 | iPhone15,4 | iOS | 17.7.2 | Columbus, US | 14 |
| Apple | iPhone 15 | iPhone15,4 | iOS | 18.7.2 | Ashburn, US | 11 |
| Apple | iPhone 15 | iPhone15,4 | iOS | 26.2.1 | Frankfurt, DE | 17 |
| Apple | iPhone 15 | iPhone15,4 | iOS | 26.3.1 | Columbus, US | 11 |
| Apple | iPhone 15 Plus | iPhone15,5 | iOS | 26.4 | Ashburn, US | 5 |
| Apple | iPhone 15 Pro | iPhone16,1 | iOS | 18.6.2 | Ashburn, US | 3 |
| Apple | iPhone 15 Pro | iPhone16,1 | iOS | 26.4 | Columbus, US | 4 |
| Apple | iPhone 15 Pro Max | iPhone16,2 | iOS | 18.6.2 | Columbus, US | 6 |
| Apple | iPhone 15 Pro Max | iPhone16,2 | iOS | 26.2.1 | Columbus, US | 4 |
| Apple | iPhone 16 | iPhone17,3 | iOS | 18.6.2 | Columbus, US | 7 |
| Apple | iPhone 16 | iPhone17,3 | iOS | 26.3.1 | Frankfurt, DE | 12 |
| Apple | iPhone 16 | iPhone17,3 | iOS | 26.4 | Ashburn, US | 12 |
| Apple | iPhone 16 Pro | iPhone17,1 | iOS | 18.7.2 | Ashburn, US | 5 |
| Apple | iPhone 16 Pro | iPhone17,1 | iOS | 26.3.1 | Ashburn, US | 8 |
| Apple | iPhone 16 Pro Max | iPhone17,2 | iOS | 26.4 | Columbus, US | 2 |
| Apple | iPhone 16e | iPhone17,5 | iOS | 26.2.1 | Ashburn, US | 6 |
| Apple | iPhone 17 | iPhone18,3 | iOS | 26.2.1 | Columbus, US | 5 |
| Apple | iPhone 17 Pro | iPhone18,1 | iOS | 26.4 | Ashburn, US | 3 |
| Apple | iPhone 17 Pro Max | iPhone18,2 | iOS | 26.4 | Columbus, US | 7 |
| Apple | iPhone 8 | iPhone10,1 | iOS | 16.7.12 | Ashburn, US | 3 |
| Apple | iPhone Air | iPhone18,4 | iOS | 26.2.1 | Ashburn, US | 3 |
| Apple | iPhone SE (2nd generation) | iPhone12,8 | iOS | 18.6.2 | Columbus, US | 5 |
| Apple | iPhone SE (2nd generation) | iPhone12,8 | iOS | 26.3.1 | Frankfurt, DE | 2 |
| Apple | iPhone SE (3rd generation) | iPhone14,6 | iOS | 18.6.2 | Columbus, US | 8 |
| Apple | iPhone SE (3rd generation) | iPhone14,6 | iOS | 26.3.1 | Columbus, US | 5 |
| Apple | iPhone XR | iPhone11,8 | iOS | 17.6.1 | Columbus, US | 6 |
| Apple | iPhone XR | iPhone11,8 | iOS | 18.7.2 | Ashburn, US | 2 |
| Apple | iPhone XS | iPhone11,2 | iOS | 18.5 | Ashburn, US | 4 |
| Fairphone | Fairphone 5 | FP5 | Android | 14 | Frankfurt, DE | 5 |
| Google | Pixel 10 | Pixel 10 | Android | 16 | Ashburn, US | 4 |
| Google | Pixel 6a | Pixel 6a | Android | 15 | Columbus, US | 3 |
| Google | Pixel 6a | Pixel 6a | Android | 16 | Ashburn, US | 5 |
| Google | Pixel 7 | Pixel 7 | Android | 15 | Ashburn, US | 2 |
| Google | Pixel 7 | Pixel 7 | Android | 16 | Columbus, US | 8 |
| Google | Pixel 7a | Pixel 7a | Android | 15 | Columbus, US | 4 |

… (69 more rows in the original file)

**Sheet: Handrail**

| Device | OS | Device group | Units online | Location |
|---|---|---|---|---|
| Galaxy A14 5G | Android 14 | Core | 7 | Reno NV |
| Galaxy A15 5G | Android 15 | Core | 10 | Reno NV |
| Galaxy A15 5G | Android 16 | Core | 12 | Reno NV |
| Galaxy A54 5G | Android 15 | Core | 7 | Reno NV |
| Galaxy A54 5G | Android 16 | Core | 8 | Reno NV |
| Galaxy S21 | Android 15 | Core | 6 | Reno NV |
| Galaxy S22 | Android 15 | Core | 4 | Reno NV |
| Galaxy S22 | Android 16 | Core | 2 | Reno NV |
| Galaxy S22 Ultra | Android 16 | Core | 6 | Reno NV |
| Galaxy S23 | Android 15 | Core | 15 | Reno NV |
| Galaxy S23 | Android 16 | Core | 10 | Reno NV |
| Galaxy S23 Ultra | Android 16 | Core | 2 | Reno NV |
| Galaxy S24 | Android 15 | Core | 10 | Reno NV |
| Galaxy S24 | Android 16 | Core | 14 | Reno NV |
| Galaxy S24 Ultra | Android 16 | Core | 6 | Reno NV |
| Galaxy S25 | Android 16 | Core | 4 | Reno NV |
| Galaxy S25 Ultra | Android 16 | Core | 6 | Reno NV |
| Moto G Power 5G (2024) | Android 14 | Core | 10 | Reno NV |
| Pixel 10 | Android 16 | Core | 6 | Reno NV |
| Pixel 6a | Android 16 | Core | 4 | Reno NV |
| Pixel 7 | Android 16 | Core | 3 | Reno NV |
| Pixel 7a | Android 16 | Core | 8 | Reno NV |
| Pixel 8 | Android 15 | Core | 5 | Reno NV |
| Pixel 8 | Android 16 | Core | 5 | Reno NV |
| Pixel 8a | Android 16 | Core | 8 | Reno NV |
| Pixel 9 | Android 16 | Core | 6 | Reno NV |
| Pixel 9 Pro | Android 16 | Core | 7 | Reno NV |
| iPhone 11 | iOS 18 | Core | 13 | Reno NV |
| iPhone 11 | iOS 26 | Core | 8 | Reno NV |
| iPhone 12 | iOS 18 | Core | 15 | Reno NV |
| iPhone 12 | iOS 26 | Core | 12 | Reno NV |
| iPhone 12 Pro | iOS 26 | Core | 6 | Reno NV |
| iPhone 13 | iOS 18 | Core | 13 | Reno NV |
| iPhone 13 | iOS 26 | Core | 9 | Reno NV |
| iPhone 13 Pro | iOS 26 | Core | 3 | Reno NV |
| iPhone 13 Pro Max | iOS 26 | Core | 6 | Reno NV |
| iPhone 14 | iOS 18 | Core | 7 | Reno NV |
| iPhone 14 | iOS 26 | Core | 11 | Reno NV |
| iPhone 14 Pro | iOS 26 | Core | 8 | Reno NV |
| iPhone 14 Pro Max | iOS 26 | Core | 7 | Reno NV |
| iPhone 15 | iOS 18 | Core | 6 | Reno NV |
| iPhone 15 | iOS 26 | Core | 12 | Reno NV |
| iPhone 15 Pro | iOS 26 | Core | 2 | Reno NV |
| iPhone 15 Pro Max | iOS 26 | Core | 4 | Reno NV |
| iPhone 16 | iOS 18 | Core | 15 | Reno NV |
| iPhone 16 | iOS 26 | Core | 15 | Reno NV |
| iPhone 16 Pro | iOS 26 | Core | 6 | Reno NV |
| iPhone 16 Pro Max | iOS 26 | Core | 3 | Reno NV |
| iPhone 17 | iOS 26 | Core | 4 | Reno NV |
| iPhone 17 Pro | iOS 26 | Core | 7 | Reno NV |
| iPhone 17 Pro Max | iOS 26 | Core | 6 | Reno NV |
| iPhone SE (3rd generation) | iOS 26 | Core | 3 | Reno NV |
| iPhone XR | iOS 18 | Core | 4 | Reno NV |
| Galaxy A03s | Android 13 | Extended | 4 | Reno NV |
| Galaxy A13 5G | Android 14 | Extended | 5 | Reno NV |
| Galaxy A14 5G | Android 13 | Extended | 12 | Reno NV |
| Galaxy A14 5G | Android 15 | Extended | 12 | Reno NV |
| Galaxy A16 5G | Android 15 | Extended | 12 | Reno NV |
| Galaxy A16 5G | Android 16 | Extended | 9 | Reno NV |

… (17 more rows in the original file)

**Sheet: Tapfield**

| Name | Platform | Version | Region | Qty |
|---|---|---|---|---|
| Moto G 5G (2024) (moto g 5G - 2024) | Android | 14 | us-central | 3 |
| Moto G 5G (2024) (moto g 5G - 2024) | Android | 15 | us-central | 5 |
| Moto G Play (2024) (moto g play - 2024) | Android | 13 | us-central | 4 |
| Moto G Play (2024) (moto g play - 2024) | Android | 14 | us-central | 8 |
| Moto G Power 5G (2024) (moto g power 5G - 2024) | Android | 14 | us-central | 18 |
| Moto G Power 5G (2024) (moto g power 5G - 2024) | Android | 15 | us-central | 6 |
| POCO X6 (23122PCD1G) | Android | 14 | eu-west | 8 |
| Pixel 10 | Android | 16 | us-central | 5 |
| Pixel 6a | Android | 16 | us-central | 3 |
| Pixel 7 | Android | 16 | eu-west | 5 |
| Pixel 7a | Android | 15 | us-central | 7 |
| Pixel 7a | Android | 16 | us-central | 4 |
| Pixel 8 | Android | 16 | us-central | 4 |
| Pixel 8a | Android | 16 | us-central | 5 |
| Pixel 9 | Android | 16 | us-central | 6 |
| REVVL 7 5G (TMRV07G) | Android | 14 | us-central | 6 |
| Redmi Note 12 (23021RAAEG) | Android | 13 | eu-west | 6 |
| Redmi Note 12 (23021RAAEG) | Android | 14 | eu-west | 4 |
| Redmi Note 13 (23129RAA4G) | Android | 14 | eu-west | 7 |
| Samsung Galaxy A03s (SM-A037U) | Android | 13 | us-central | 5 |
| Samsung Galaxy A13 5G (SM-A136U) | Android | 14 | us-central | 6 |
| Samsung Galaxy A14 5G (SM-A146U) | Android | 14 | us-central | 13 |
| Samsung Galaxy A14 5G (SM-A146U) | Android | 15 | us-central | 6 |
| Samsung Galaxy A15 5G (SM-A156U) | Android | 14 | us-central | 13 |
| Samsung Galaxy A15 5G (SM-A156U) | Android | 15 | us-central | 10 |
| Samsung Galaxy A15 5G (SM-A156U) | Android | 16 | us-central | 8 |
| Samsung Galaxy A16 5G (SM-A166U) | Android | 15 | us-central | 7 |
| Samsung Galaxy A16 5G (SM-A166U) | Android | 16 | us-central | 16 |
| Samsung Galaxy A25 5G (SM-A256U) | Android | 15 | us-central | 3 |
| Samsung Galaxy A35 5G (SM-A356B) | Android | 15 | eu-west | 7 |
| Samsung Galaxy A36 5G (SM-A366U) | Android | 16 | us-central | 4 |
| Samsung Galaxy A53 5G (SM-A536U) | Android | 16 | us-central | 3 |
| Samsung Galaxy A54 5G (SM-A546U) | Android | 15 | us-central | 2 |
| Samsung Galaxy A54 5G (SM-A546U) | Android | 16 | us-central | 8 |
| Samsung Galaxy A55 5G (SM-A556B) | Android | 15 | eu-west | 8 |
| Samsung Galaxy A55 5G (SM-A556B) | Android | 16 | eu-west | 2 |
| Samsung Galaxy S21 (SM-G991U) | Android | 15 | us-central | 8 |
| Samsung Galaxy S22 (SM-S901B) | Android | 15 | eu-west | 8 |
| Samsung Galaxy S22 (SM-S901U) | Android | 16 | us-central | 5 |
| Samsung Galaxy S23 (SM-S911B) | Android | 16 | eu-west | 12 |
| Samsung Galaxy S23 (SM-S911U) | Android | 15 | us-central | 6 |
| Samsung Galaxy S23 (SM-S911U) | Android | 16 | us-central | 13 |
| Samsung Galaxy S23 Ultra (SM-S918U) | Android | 16 | us-central | 6 |
| Samsung Galaxy S24 (SM-S921U) | Android | 16 | us-central | 14 |
| Samsung Galaxy S24 Ultra (SM-S928U) | Android | 16 | us-central | 4 |
| Samsung Galaxy S25 (SM-S931U) | Android | 16 | us-central | 3 |
| Samsung Galaxy S25 Ultra (SM-S938U) | Android | 16 | us-central | 5 |
| iPhone 11 | iOS | 18.7.2 | us-central | 17 |
| iPhone 11 | iOS | 26.2.1 | us-central | 6 |
| iPhone 12 | iOS | 18.7.2 | us-central | 10 |
| iPhone 12 | iOS | 26.4 | us-central | 14 |
| iPhone 12 Pro | iOS | 26.4 | eu-west | 6 |
| iPhone 13 | iOS | 18.5 | us-central | 13 |
| iPhone 13 | iOS | 26.3.1 | us-central | 11 |
| iPhone 13 Pro | iOS | 26.4 | us-central | 7 |
| iPhone 13 Pro Max | iOS | 26.4 | us-central | 3 |
| iPhone 14 | iOS | 18.5 | us-central | 6 |
| iPhone 14 | iOS | 26.3.1 | eu-west | 11 |
| iPhone 14 | iOS | 26.3.1 | us-central | 14 |

… (20 more rows in the original file)

## device\_service\_trial\_April\_2026.xlsx

[Open the file](inputs/device_service_trial_April_2026.xlsx) · Excel workbook, 169 KB

**Sheet: Notes**

| Device service trials, April 13 to May 1, 2026 |   |
|---|---|
| T. Willis, updated May 5 |   |
| Setup | 42 nightly cases that run on both platforms, on four phones, five nights per service, two sessions at a time on each trial account. Same app build (4.9.2, build 2217) and same test code throughout. Start 12:10 a.m. Central. |
| Runs sheet | One row per session. Attempt 2 is the automatic retry after a failed attempt 1. Times in seconds. queue\_s = wait for a phone, start\_s = phone reserved to app open, test\_s = the case itself. A nightly slot is tied up for all three. Session end and release adds nothing worth counting. |
| KVR-1187 | Spanish receipt drops the last zero on totals. Known app defect, open with Logan, fix due in 4.10. It fails everywhere, including on the bench. |
| Bus arriving alert case | Our script has a fixed 20 s wait for the banner. Too short whenever the push is slow. Fails on the bench about as often. Script fix is on my list. |
| Plan trip, one transfer | Stale element error is our script too. Seen on the bench since 4.9.0. |
| Night of April 22 | Our staging server was down from about 1:10 to 1:32 a.m. (disk full). Everything that ran in that time got a 503. Handrail was on trial that week but had no part in it. |
| Tunnel resets | I checked our end for every one. Our runner and firewall logged no drop, so these are the service's tunnel. |
| Phones used | Trial accounts had the full U.S. phone list open. On Handrail the Moto G Power on Android 14 and both iPhones are Core. |
| Suite changes needed | DevicePier: connection settings only. Handrail: connection settings, plus new code in our shared camera and fingerprint helpers (about 60 lines, kept on branch trial/handrail). Tapfield: connection settings only. |

**Sheet: Runs**

| run\_id | service | night | started\_ct | case | platform | phone | os | attempt | queue\_s | start\_s | test\_s | result | message |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48211 | DevicePier | 1 | 2026-04-13 00:10 | KR-101 | Android | Galaxy A15 5G | 15 | 1 | 4 | 22 | 66 | passed |   |
| 48212 | DevicePier | 1 | 2026-04-13 00:10 | KR-101 | Android | Moto G Power 5G (2024) | 14 | 1 | 2 | 15 | 62 | passed |   |
| 48213 | DevicePier | 1 | 2026-04-13 00:11 | KR-101 | iOS | iPhone 13 | 26 | 1 | 2 | 19 | 63 | passed |   |
| 48214 | DevicePier | 1 | 2026-04-13 00:11 | KR-101 | iOS | iPhone 11 | 18 | 1 | 3 | 18 | 69 | passed |   |
| 48215 | DevicePier | 1 | 2026-04-13 00:12 | KR-103 | Android | Galaxy A15 5G | 15 | 1 | 2 | 25 | 47 | passed |   |
| 48216 | DevicePier | 1 | 2026-04-13 00:13 | KR-103 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 22 | 40 | passed |   |
| 48217 | DevicePier | 1 | 2026-04-13 00:14 | KR-103 | iOS | iPhone 13 | 26 | 1 | 2 | 21 | 47 | passed |   |
| 48218 | DevicePier | 1 | 2026-04-13 00:14 | KR-103 | iOS | iPhone 11 | 18 | 1 | 8 | 25 | 43 | passed |   |
| 48219 | DevicePier | 1 | 2026-04-13 00:15 | KR-104 | Android | Galaxy A15 5G | 15 | 1 | 16 | 19 | 69 | passed |   |
| 48220 | DevicePier | 1 | 2026-04-13 00:15 | KR-104 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 18 | 68 | passed |   |
| 48221 | DevicePier | 1 | 2026-04-13 00:16 | KR-104 | iOS | iPhone 13 | 26 | 1 | 1 | 24 | 67 | passed |   |
| 48222 | DevicePier | 1 | 2026-04-13 00:17 | KR-104 | iOS | iPhone 11 | 18 | 1 | 2 | 25 | 73 | passed |   |
| 48223 | DevicePier | 1 | 2026-04-13 00:18 | KR-107 | Android | Galaxy A15 5G | 15 | 1 | 1 | 17 | 136 | passed |   |
| 48224 | DevicePier | 1 | 2026-04-13 00:18 | KR-107 | Android | Moto G Power 5G (2024) | 14 | 1 | 2 | 18 | 133 | passed |   |
| 48225 | DevicePier | 1 | 2026-04-13 00:21 | KR-107 | iOS | iPhone 13 | 26 | 1 | 1 | 20 | 130 | passed |   |
| 48226 | DevicePier | 1 | 2026-04-13 00:21 | KR-107 | iOS | iPhone 11 | 18 | 1 | 1 | 22 | 138 | passed |   |
| 48227 | DevicePier | 1 | 2026-04-13 00:23 | KR-109 | Android | Galaxy A15 5G | 15 | 1 | 1 | 23 | 52 | passed |   |
| 48228 | DevicePier | 1 | 2026-04-13 00:24 | KR-109 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 22 | 54 | passed |   |
| 48229 | DevicePier | 1 | 2026-04-13 00:24 | KR-109 | iOS | iPhone 13 | 26 | 1 | 0 | 25 | 62 | passed |   |
| 48230 | DevicePier | 1 | 2026-04-13 00:25 | KR-109 | iOS | iPhone 11 | 18 | 1 | 4 | 24 | 63 | passed |   |
| 48231 | DevicePier | 1 | 2026-04-13 00:26 | KR-113 | Android | Galaxy A15 5G | 15 | 1 | 1 | 18 | 87 | passed |   |
| 48232 | DevicePier | 1 | 2026-04-13 00:26 | KR-113 | Android | Moto G Power 5G (2024) | 14 | 1 | 4 | 18 | 83 | passed |   |
| 48233 | DevicePier | 1 | 2026-04-13 00:28 | KR-113 | iOS | iPhone 13 | 26 | 1 | 1 | 29 | 85 | passed |   |
| 48234 | DevicePier | 1 | 2026-04-13 00:28 | KR-113 | iOS | iPhone 11 | 18 | 1 | 2 | 16 | 89 | passed |   |
| 48235 | DevicePier | 1 | 2026-04-13 00:30 | KR-121 | Android | Galaxy A15 5G | 15 | 1 | 1 | 21 | 74 | passed |   |
| 48236 | DevicePier | 1 | 2026-04-13 00:30 | KR-121 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 23 | 76 | passed |   |
| 48237 | DevicePier | 1 | 2026-04-13 00:31 | KR-121 | iOS | iPhone 13 | 26 | 1 | 1 | 20 | 85 | passed |   |
| 48238 | DevicePier | 1 | 2026-04-13 00:32 | KR-121 | iOS | iPhone 11 | 18 | 1 | 2 | 17 | 80 | passed |   |
| 48239 | DevicePier | 1 | 2026-04-13 00:33 | KR-122 | Android | Galaxy A15 5G | 15 | 1 | 1 | 13 | 127 | passed |   |
| 48240 | DevicePier | 1 | 2026-04-13 00:33 | KR-122 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 16 | 127 | passed |   |
| 48241 | DevicePier | 1 | 2026-04-13 00:36 | KR-122 | iOS | iPhone 13 | 26 | 1 | 3 | 21 | 123 | passed |   |
| 48242 | DevicePier | 1 | 2026-04-13 00:36 | KR-122 | iOS | iPhone 11 | 18 | 1 | 5 | 21 | 127 | passed |   |
| 48243 | DevicePier | 1 | 2026-04-13 00:38 | KR-123 | Android | Galaxy A15 5G | 15 | 1 | 5 | 24 | 83 | passed |   |
| 48244 | DevicePier | 1 | 2026-04-13 00:38 | KR-123 | Android | Moto G Power 5G (2024) | 14 | 1 | 3 | 17 | 79 | passed |   |
| 48245 | DevicePier | 1 | 2026-04-13 00:40 | KR-123 | iOS | iPhone 13 | 26 | 1 | 7 | 26 | 88 | passed |   |
| 48246 | DevicePier | 1 | 2026-04-13 00:40 | KR-123 | iOS | iPhone 11 | 18 | 1 | 1 | 22 | 92 | passed |   |
| 48247 | DevicePier | 1 | 2026-04-13 00:42 | KR-125 | Android | Galaxy A15 5G | 15 | 1 | 1 | 24 | 53 | passed |   |
| 48248 | DevicePier | 1 | 2026-04-13 00:42 | KR-125 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 19 | 50 | passed |   |
| 48249 | DevicePier | 1 | 2026-04-13 00:43 | KR-125 | iOS | iPhone 13 | 26 | 1 | 0 | 14 | 52 | passed |   |
| 48250 | DevicePier | 1 | 2026-04-13 00:43 | KR-125 | iOS | iPhone 11 | 18 | 1 | 0 | 21 | 53 | passed |   |
| 48251 | DevicePier | 1 | 2026-04-13 00:44 | KR-126 | Android | Galaxy A15 5G | 15 | 1 | 2 | 20 | 42 | passed |   |
| 48252 | DevicePier | 1 | 2026-04-13 00:45 | KR-126 | Android | Moto G Power 5G (2024) | 14 | 1 | 2 | 19 | 48 | passed |   |
| 48253 | DevicePier | 1 | 2026-04-13 00:46 | KR-126 | iOS | iPhone 13 | 26 | 1 | 1 | 15 | 48 | passed |   |
| 48254 | DevicePier | 1 | 2026-04-13 00:46 | KR-126 | iOS | iPhone 11 | 18 | 1 | 6 | 15 | 51 | passed |   |
| 48255 | DevicePier | 1 | 2026-04-13 00:47 | KR-127 | Android | Galaxy A15 5G | 15 | 1 | 0 | 21 | 118 | passed |   |
| 48256 | DevicePier | 1 | 2026-04-13 00:47 | KR-127 | Android | Moto G Power 5G (2024) | 14 | 1 | 6 | 23 | 104 | passed |   |
| 48257 | DevicePier | 1 | 2026-04-13 00:49 | KR-127 | iOS | iPhone 13 | 26 | 1 | 0 | 16 | 104 | passed |   |
| 48258 | DevicePier | 1 | 2026-04-13 00:49 | KR-127 | iOS | iPhone 11 | 18 | 1 | 3 | 22 | 116 | passed |   |
| 48259 | DevicePier | 1 | 2026-04-13 00:51 | KR-130 | Android | Galaxy A15 5G | 15 | 1 | 1 | 21 | 65 | passed |   |
| 48260 | DevicePier | 1 | 2026-04-13 00:52 | KR-130 | Android | Moto G Power 5G (2024) | 14 | 1 | 0 | 22 | 70 | passed |   |
| 48261 | DevicePier | 1 | 2026-04-13 00:52 | KR-130 | iOS | iPhone 13 | 26 | 1 | 4 | 23 | 73 | passed |   |
| 48262 | DevicePier | 1 | 2026-04-13 00:53 | KR-130 | iOS | iPhone 11 | 18 | 1 | 1 | 20 | 71 | passed |   |
| 48263 | DevicePier | 1 | 2026-04-13 00:54 | KR-133 | Android | Galaxy A15 5G | 15 | 1 | 1 | 19 | 84 | passed |   |
| 48264 | DevicePier | 1 | 2026-04-13 00:55 | KR-133 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 26 | 88 | passed |   |
| 48265 | DevicePier | 1 | 2026-04-13 00:56 | KR-133 | iOS | iPhone 13 | 26 | 1 | 2 | 21 | 84 | passed |   |
| 48266 | DevicePier | 1 | 2026-04-13 00:57 | KR-133 | iOS | iPhone 11 | 18 | 1 | 1 | 17 | 89 | passed |   |
| 48267 | DevicePier | 1 | 2026-04-13 00:58 | KR-134 | Android | Galaxy A15 5G | 15 | 1 | 2 | 19 | 58 | passed |   |
| 48268 | DevicePier | 1 | 2026-04-13 00:59 | KR-134 | Android | Moto G Power 5G (2024) | 14 | 1 | 1 | 22 | 66 | passed |   |
| 48269 | DevicePier | 1 | 2026-04-13 00:59 | KR-134 | iOS | iPhone 13 | 26 | 1 | 0 | 14 | 58 | passed |   |

… (2,607 more rows in the original file)

**Sheet: Feature checks**

| Feature | Platform | DevicePier | Handrail | Tapfield |
|---|---|---|---|---|
| QR scan from a supplied camera image | Android | Works | Works, after change to our camera helper | Works |
| QR scan from a supplied camera image | iOS | Works | Works, after change to our camera helper | Works. App is re-signed on upload, no effect seen |
| Fingerprint / Face ID pass and fail | Android | Works | Not offered. Helper falls back to password so the run can continue | Works |
| Fingerprint / Face ID pass and fail | iOS | Works | Works | Works |
| Set phone location | Android | Works | Works | Works |
| Set phone location | iOS | Works | Works | Works |
| No connection and slow connection | Android | Works, can be switched mid-test | Slow profiles work. No connection only by driving the Settings app to airplane mode | Slow profiles work. No connection only by airplane mode through Settings |
| No connection and slow connection | iOS | Works, can be switched mid-test | Slow profiles work. No connection only by a custom profile with 100% packet loss | Slow profiles work. No connection by custom profile, 100% loss |
| TalkBack in a live session | Android | Works, speech heard in browser | Works, speech heard in browser | Works, speech heard in browser |
| VoiceOver in a live session | iOS | Cannot be turned on | Works, rotor gestures mapped to keys | Cannot be turned on |
| Push notification delivered | Both | Works | Works | Works |
| Video, device log and screenshots kept | Both | Yes, 60 days | Yes, 30 days | Yes, 30 days |
| Start and results from GitHub Actions | Both | Works | Works | Works |

## quote\_DevicePier\_DP-26-04417.pdf

[Open the file](inputs/quote_DevicePier_DP-26-04417.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
DevicePier
DevicePier, Inc.  410 Nationwide Row, Columbus, OH
DP-26-04417   Page 1 of 2
Quote no.
DP-26-04417
Date
May 4, 2026. Valid to June 30, 2026
For
Kishwaukee Valley Transit District, DeKalb, IL. Requested by Tunde Willis, Halsted Fare Systems,
Chicago, IL
Term
July 1, 2026 to June 30, 2027
Account manager
Pedro Ruiz
Quoted as requested: five parallel sessions
Item
Qty
Unit price
Year 1
Team plan, parallel session, 12 months
5
$2,760.00
$13,800.00
Platform fee, per organization, 12 months
1
$1,200.00
$1,200.00
Onboarding, two remote sessions (list $750, waived on orders by June
30)
1
$0.00
$0.00
Total before tax
$15,000.00
Parallel session price by quantity
The rate for the quantity ordered applies to every session on the order.
Parallel sessions
Each, per year
1 to 4
$2,940.00
5 to 9
$2,760.00
10 or more
$2,520.00
In the Team plan
Feature
Detail
Phones
Full public list, all data centers. Real devices only.
Use
Automated and live testing share the parallel sessions. Minutes are not metered.
Users
Up to 10 named users
Automation
Appium 2, Espresso, XCUITest
Camera
Image injection on iOS and Android
Single sign-on
SAML and Entra ID, included
Results
Video, device log and screenshots kept 60 days

--- page 2 of 2 ---
DevicePier
DevicePier, Inc.  410 Nationwide Row, Columbus, OH
DP-26-04417   Page 2 of 2
Support
Staffed 24 hours a day, Monday to Friday, U.S. Eastern time, by chat, email and phone. First response for a
service outage is within 2 hours, for other questions within 8 hours.
Security and data
SOC 2 Type II, covering January 1 to December 31, 2025, report issued February 20, 2026. Copy available under
NDA.
Builds, video and logs for U.S. accounts are stored in Ohio and Virginia. Phones are wiped and restarted after
each session.
Terms
1. Invoiced in full at the start of the term. Payment is due 30 days after invoice.
2. The subscription renews for 12 months at the end of the term unless the customer checks “Do not renew” on the
order form or gives notice 30 days before the end date. The price increase at renewal is limited to 7%.
3. Parallel sessions can be added during the term, charged for the remaining months. They cannot be reduced.
4. Fees are not refundable once the term has started.
5. Government customers may attach their own addendum for review. Allow ten business days.
To order
Return the order form with your purchase order number to your account manager. Accounts are opened within two
business days.
```

## quote\_Handrail\_Q-20931.pdf

[Open the file](inputs/quote_Handrail_Q-20931.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Handrail Mobile Cloud
Handrail Mobile Cloud LLC  1290 Terminal Way, Reno, NV
Q-20931   Page 1 of 2
Quote no.
Q-20931
Date
May 5, 2026. Good through July 3, 2026
For
Kishwaukee Valley Transit District, DeKalb, IL. Requested by Tunde Willis, Halsted Fare Systems, Chicago,
IL
Term
July 1, 2026 to June 30, 2027
Prepared by
Jeffrey Munoz
Team plan, five sessions, as requested
Item
Qty
Each
Year 1
Team plan, concurrent session, annual
5
$1,740
$8,700
Total before tax
$8,700
Session price by quantity
All sessions are charged at the rate for the total number ordered.
Concurrent sessions
Each, annual
1 to 5
$1,740
6 to 10
$1,620
11 to 20
$1,500
Options, not in the total above
Option
Annual
Extended device group, all sessions on the account
$1,500
Additional named user, each, above the five included
$180
Single sign-on (SAML)
$900
Private device hosting
By quote
What the Team plan includes
Feature
Detail
Phones
Core device group, real devices only, all in our Reno data center
Use
Automated and live sessions, unlimited minutes
Users
Five named users
Automation
Appium 2, Espresso, XCUITest
Camera
Image injection on iOS and Android through the Handrail helper library
Results
Video, device log and screenshots kept 30 days

--- page 2 of 2 ---
Handrail Mobile Cloud
Handrail Mobile Cloud LLC  1290 Terminal Way, Reno, NV
Q-20931   Page 2 of 2
Support
Email and phone, Monday to Friday, 8:00 a.m. to 6:00 p.m. Pacific. First response by the next business day. Service status
page is updated around the clock.
Security and data
SOC 2 Type II report issued September 12, 2025, for the period July 1, 2024 to June 30, 2025.
All customer builds, recordings and logs are stored in Reno, Nevada. App data is removed from the phone at the end of each
session.
Terms
(a) Annual fee invoiced on the start date, net 45.
(b) This agreement ends on the last day of the term. Renewal is by new quote.
(c) Sessions, users and options may be added at any time, prorated by month.
(d) A public body may cancel without penalty at the end of a fiscal year for which funds are not appropriated.
(e) Either party may end the agreement for a material breach that is not fixed within 30 days.
```

## quote\_Tapfield\_TF-7786.pdf

[Open the file](inputs/quote_Tapfield_TF-7786.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tapfield
Tapfield Software, Inc.  88 Comal Yard, Austin, TX
TF-7786   Page 1 of 2
Quote no.
TF-7786
Date
May 5, 2026. Valid 60 days
For
Kishwaukee Valley Transit District, DeKalb, IL. Requested by Tunde Willis, Halsted Fare Systems,
Chicago, IL
Term
July 1, 2026 to June 30, 2027
Contact
Willie Tucker
Your quote
Item
Qty
Price
Year 1
Growth bundle, 120,000 device minutes, up to 10 sessions at once
1
$7,800
$7,800
Total before tax
$7,800
Bundles
Bundle
Device minutes per year
Sessions at once
Annual price
Extra minutes
Growth
120,000
10
$7,800
$0.055 each
Scale
240,000
10
$13,900
$0.055 each
How device minutes are counted
Minutes run from the time a phone is reserved for you until it is released. Each session is rounded up to the next
full minute. Time waiting in the queue is free, and a session that never gets a phone is free. Automated and live
sessions both use device minutes. Extra minutes are billed monthly once the bundle is used up. Unused minutes
expire at the end of the term.
In both bundles
Feature
Detail
Phones
All public phones in us-central and eu-west. Real devices only.
Users
Unlimited
Automation
Appium 2, Espresso, XCUITest, Maestro
Camera
Image injection on iOS and Android
Single sign-on
Included
Results
Video, device log and screenshots kept 30 days

--- page 2 of 2 ---
Tapfield
Tapfield Software, Inc.  88 Comal Yard, Austin, TX
TF-7786   Page 2 of 2
Support
Staffed chat and email, 24 hours a day, seven days a week. Outages are answered within 1 hour, other questions
within one business day.
Security and data
SOC 2 Type II report issued November 18, 2025, for the period October 1, 2024 to September 30, 2025.
Your account is set to us-central storage. Builds, video and logs stay in that region. Phones are reset between
customers.
Terms
• Bundle price invoiced at the start of the term, extra minutes monthly. Payment net 30.
• Renews each year for the same bundle. To stop renewal, write to us at least 60 days before the end of the term.
• You may move from Growth to Scale during the term by paying the difference. Extra minutes already billed are
not credited.
```

## rider\_devices\_2026-02-01\_2026-04-30.csv

[Open the file](inputs/rider_devices_2026-02-01_2026-04-30.csv) · CSV table, 17 KB

| # ---------------------------------------- |   |   |   |   |   |
|---|---|---|---|---|---|
| # KVT Ride (iOS and Android) - Device and OS |   |   |   |   |   |
| # 20260201-20260430 |   |   |   |   |   |
| # Exported 2026-05-04 by B. Nunez |   |   |   |   |   |
| # ---------------------------------------- |   |   |   |   |   |
| Platform | Device brand | Device model | Device name | OS with version | Sessions |
| Android | Samsung | SM-A166U | Galaxy A16 5G | Android 16 | 1953 |
| Android | Samsung | SM-A156U | Galaxy A15 5G | Android 15 | 1944 |
| Android | Samsung | SM-A146U | Galaxy A14 5G | Android 15 | 1811 |
| (other) | (other) | (other) | (other) | (other) | 1560 |
| iOS | Apple | iPhone14,5 | iPhone 13 | iOS 26.4 | 1522 |
| Android | Motorola | moto g power 5G - 2024 | Moto G Power 5G (2024) | Android 14 | 1417 |
| iOS | Apple | iPhone15,4 | iPhone 15 | iOS 26.4 | 1401 |
| Android | Samsung | SM-A156U | Galaxy A15 5G | Android 16 | 1255 |
| Android | Samsung | SM-A166U | Galaxy A16 5G | Android 15 | 1227 |
| Android | Motorola | moto g power 5G - 2024 | Moto G Power 5G (2024) | Android 15 | 1142 |
| iOS | Apple | iPhone14,5 | iPhone 13 | iOS 26.3.1 | 1104 |
| Android | Samsung | SM-S921U | Galaxy S24 | Android 16 | 1095 |
| Android | Samsung | SM-S911U | Galaxy S23 | Android 16 | 1060 |
| iOS | Apple | iPhone14,7 | iPhone 14 | iOS 26.4 | 1051 |
| Android | Samsung | SM-A136U | Galaxy A13 5G | Android 14 | 1033 |
| iOS | Apple | iPhone12,1 | iPhone 11 | iOS 26.4 | 972 |
| Android | Motorola | moto g 5G - 2024 | Moto G 5G (2024) | Android 14 | 969 |
| iOS | Apple | iPhone17,3 | iPhone 16 | iOS 26.4 | 944 |
| Android | Samsung | SM-A037U | Galaxy A03s | Android 13 | 943 |
| Android | Samsung | SM-A366U | Galaxy A36 5G | Android 16 | 940 |
| iOS | Apple | iPhone15,4 | iPhone 15 | iOS 26.3.1 | 928 |
| Android | Google | Pixel 7a | Pixel 7a | Android 16 | 916 |
| Android | Samsung | SM-S931U | Galaxy S25 | Android 16 | 910 |
| Android | Samsung | SM-S156V | Galaxy A15 5G | Android 15 | 875 |
| Android | Samsung | SM-S901U | Galaxy S22 | Android 16 | 863 |
| Android | Samsung | SM-A146U | Galaxy A14 5G | Android 14 | 857 |
| Android | Samsung | SM-A256U | Galaxy A25 5G | Android 15 | 853 |
| Android | Samsung | SM-G991U | Galaxy S21 | Android 15 | 840 |
| iOS | Apple | iPhone14,7 | iPhone 14 | iOS 26.3.1 | 794 |
| iOS | Apple | iPhone12,1 | iPhone 11 | iOS 26.3.1 | 791 |
| Android | Samsung | SM-S166V | Galaxy A16 5G | Android 16 | 760 |
| iOS | Apple | iPhone12,1 | iPhone 11 | iOS 18.7.2 | 758 |
| Android | Motorola | moto g 5G - 2024 | Moto G 5G (2024) | Android 15 | 754 |
| iOS | Apple | iPhone13,2 | iPhone 12 | iOS 26.4 | 752 |
| Android | Samsung | SM-A546U | Galaxy A54 5G | Android 15 | 730 |
| Android | Samsung | SM-A256U | Galaxy A25 5G | Android 16 | 728 |
| iOS | Apple | iPhone17,3 | iPhone 16 | iOS 26.3.1 | 720 |
| Android | Samsung | SM-S146VL | Galaxy A14 5G | Android 15 | 705 |
| Android | Samsung | SM-S928U | Galaxy S24 Ultra | Android 16 | 698 |
| Android | T-Mobile | TMRV07G | REVVL 7 5G | Android 14 | 657 |
| Android | Samsung | SM-A546U | Galaxy A54 5G | Android 16 | 653 |
| iOS | Apple | iPhone12,1 | iPhone 11 | iOS 18.6.2 | 609 |
| Android | Motorola | moto g play - 2024 | Moto G Play (2024) | Android 13 | 609 |
| iOS | Apple | iPhone13,2 | iPhone 12 | iOS 26.3.1 | 597 |
| iOS | Apple | iPhone11,8 | iPhone XR | iOS 18.7.2 | 593 |
| iOS | Apple | iPhone17,2 | iPhone 16 Pro Max | iOS 26.4 | 565 |
| Android | Samsung | SM-S156V | Galaxy A15 5G | Android 16 | 564 |
| Android | Motorola | moto g play - 2024 | Moto G Play (2024) | Android 14 | 562 |
| Android | TCL | T613P | TCL 50 XL 5G | Android 14 | 550 |
| Android | Samsung | SM-S918U | Galaxy S23 Ultra | Android 16 | 549 |
| Android | Samsung | SM-A536U | Galaxy A53 5G | Android 16 | 542 |
| Android | Google | Pixel 6a | Pixel 6a | Android 16 | 534 |
| Android | Samsung | SM-S938U | Galaxy S25 Ultra | Android 16 | 527 |
| iOS | Apple | iPhone18,3 | iPhone 17 | iOS 26.4 | 519 |

… (261 more rows in the original file)
