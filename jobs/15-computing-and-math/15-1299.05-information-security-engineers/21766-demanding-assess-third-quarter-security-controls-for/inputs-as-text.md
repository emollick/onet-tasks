# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Control\_Indicator\_Catalogue\_v3.2.docx

[Open the file](inputs/01_Control_Indicator_Catalogue_v3.2.docx) · Word document, 39 KB

Brushy Creek Statement Services, Inc. \| Document ISP-014, version 3.2 \| Approved by the Risk Committee January 21, 2026 \| Owner: Director of Information Security

#### 1. Purpose

The Company prints, mails and presents statements for hospitals, credit unions and utilities. This catalogue sets out the six controls on which the Risk Committee receives a quarterly report, the objective of each, and the indicators used to measure them. The reporting quarter is the calendar quarter. Third quarter 2026 is July 1 to September 30, 2026.

#### 2. Controls and objectives

| **Ref** | **Control**              | **Objective**                                                                                                 | **Indicators** |
|---------|--------------------------|---------------------------------------------------------------------------------------------------------------|----------------|
| CTL-01  | Endpoint protection      | Malicious activity on any managed endpoint is blocked or brought to the attention of an analyst.              | KPI-01         |
| CTL-02  | Vulnerability management | Known serious weaknesses on managed endpoints are found and removed within the set time.                      | KPI-02, KPI-03 |
| CTL-03  | Security monitoring      | Attacks on the directory, endpoints and network are seen and acted on promptly, at both sites, day and night. | KPI-04, KPI-05 |
| CTL-04  | Security awareness       | Staff recognize deceptive mail, do not act on it, and report it quickly.                                      | KPI-06         |
| CTL-05  | Removal of leaver access | A person who has left can no longer use the Company's systems.                                                | KPI-07         |
| CTL-06  | Backup and recovery      | Each protected system can be restored within its approved recovery time and recovery point.                   | KPI-08, KPI-09 |

#### 3. Terms

- **Managed endpoint.** Any Company-owned workstation, laptop or server in service at either site or issued to a remote worker, running Windows, macOS or Linux. Printers, telephones, cameras, door controllers, PLCs and network equipment are not managed endpoints.

- **In service.** Seen on the network or signed on to the directory in the last month of the quarter.

- **Healthy agent.** Agent status is Healthy and the agent has reported to the console in the last 14 days of the quarter.

- **Remediated.** The weakness is no longer present on the host. The remediation date is the date of the scan that shows this.

- **Due date.** First seen date plus 15 days for Critical findings and 30 days for High findings. Medium and Low findings are tracked by IT and are not reported to the Committee.

- **Leaver.** An employee whose employment ended, or an agency worker whose assignment ended, in the quarter and who was not hired or re-engaged by the Company. A leaver is counted once, however many accounts the person holds.

#### 4. Indicators

| **Ref** | **Indicator**                 | **Definition**                                                                                                                                                           | **Source**          | **Green** | **Amber**    | **Red** |
|---------|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|-----------|--------------|---------|
| KPI-01  | Endpoint agent coverage       | Managed endpoints with a healthy agent ÷ managed endpoints, at quarter end                                                                                               | EDR console         | ≥ 97%     | 92 to \< 97% | \< 92%  |
| KPI-02  | Scan coverage                 | Managed endpoints scanned in the last month of the quarter ÷ managed endpoints                                                                                           | Scanner console     | ≥ 97%     | 90 to \< 97% | \< 90%  |
| KPI-03  | Remediation within time limit | Critical and High findings with a due date in the quarter that were remediated on or before the due date ÷ all Critical and High findings with a due date in the quarter | Scanner console     | ≥ 90%     | 75 to \< 90% | \< 75%  |
| KPI-04  | Time to acknowledge           | Mean minutes from creation of a High or Critical alert to its acknowledgement by an analyst                                                                              | SIEM                | ≤ 90      | \> 90 to 180 | \> 180  |
| KPI-05  | Log source health             | Onboarded log sources that sent at least one event on the last day of the quarter ÷ onboarded log sources                                                                | SIEM                | ≥ 98%     | 95 to \< 98% | \< 95%  |
| KPI-06  | Simulated phishing click rate | Recipients who opened the link ÷ recipients to whom the message was delivered, all campaigns in the quarter                                                              | Simulation platform | ≤ 5%      | \> 5 to 10%  | \> 10%  |
| KPI-07  | Leaver access removal         | Leavers whose accounts were all disabled within 24 hours of the end of the last shift ÷ leavers                                                                          | Service desk        | ≥ 95%     | 85 to \< 95% | \< 85%  |
| KPI-08  | Backup job completion         | Backup jobs that completed ÷ backup jobs scheduled                                                                                                                       | Backup server       | ≥ 98%     | 95 to \< 98% | \< 95%  |
| KPI-09  | Restore test success          | Restore tests passed ÷ restore tests carried out                                                                                                                         | Server team         | ≥ 95%     | 85 to \< 95% | \< 85%  |

#### 5. Control rating

Each control is rated once a quarter, as it stood at quarter end. The rating is the assessor's professional judgment of whether the objective in section 2 is being met. Indicators inform the rating; they do not decide it.

| **Rating**         | **Meaning**                                                                            |
|--------------------|----------------------------------------------------------------------------------------|
| Effective          | Objective met across the scope of the control. Lapses are isolated.                    |
| Partly effective   | Objective met for most of the scope, with a gap that can be described and bounded.     |
| Not effective      | Objective not met for a material part of the scope, or for a tier 1 system or service. |
| Unable to conclude | The evidence available does not support a rating either way.                           |

#### 6. Version history

| **Version** | **Date**     | **Change**                                   |
|-------------|--------------|----------------------------------------------|
| 3.0         | Jan 14, 2025 | Controls reduced from eleven to six          |
| 3.1         | Jul 9, 2025  | KPI-07 extended to agency workers            |
| 3.2         | Jan 21, 2026 | KPI-05 added. Amber bands widened for KPI-03 |

## 02\_asset\_sources\_2026-10-01.xlsx

[Open the file](inputs/02_asset_sources_2026-10-01.xlsx) · Excel workbook, 105 KB

**Sheet: CMDB**

| Asset register export, 2026-10-01 07:10 ET |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| asset\_tag | hostname | serial | mac | type | model\_description | os | site | status | last\_audited |
| BC-3004 | HAY-LT-101 | DGHHJYY | A4:BB:6D:1B:82:3A | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2025-11-21 |
| BC-3008 | HAY-LT-102 | HS3JNZV | A4:BB:6D:A0:A4:E8 | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2026-01-08 |
| BC-3009 | HAY-LT-103 | 25NS7JK | 3C:52:82:0F:25:9F | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2026-01-12 |
| BC-3010 | HAY-LT-104 | JVTKFQP | 3C:52:82:2B:F8:42 | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2026-07-20 |
| BC-3011 | HAY-LT-105 | 54JXMLC | 3C:52:82:AD:6B:DE | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2025-10-18 |
| BC-3014 | HAY-LT-106 | 36K3TBZ | F8:75:A4:54:14:44 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-04-20 |
| BC-3017 | HAY-LT-107 | 6VF1QF1 | 3C:52:82:B3:40:5A | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2026-05-12 |
| BC-3020 | HAY-LT-108 | ZN7C5CJ | A4:BB:6D:DA:1A:B5 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-06-10 |
| BC-3024 | HAY-LT-109 | L47X7KZ | 00:68:EB:E4:FD:B4 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-07-30 |
| BC-3027 | HAY-LT-110 | R4KTD50 | 3C:52:82:3E:99:C9 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-02-26 |
| BC-3031 | HAY-LT-111 | 0C9NPPW | 00:68:EB:AA:FC:3C | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-04-13 |
| BC-3032 | HAY-LT-112 | LVLGBP1 | 00:68:EB:B1:7A:57 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2025-10-17 |
| BC-3034 | HAY-LT-113 | L0HZ5NR | F8:75:A4:11:62:00 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-03-23 |
| BC-3037 | HAY-LT-114 | RJV9S9H | 00:68:EB:17:F9:75 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2025-12-27 |
| BC-3040 | HAY-LT-115 | RD0XQJ6 | F8:75:A4:C4:2F:C4 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-01-19 |
| BC-3042 | HAY-LT-116 | ZRHFW5D | F8:75:A4:3D:95:50 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2025-12-06 |
| BC-3045 | HAY-LT-117 | QTTVC4M | 3C:52:82:7F:E2:91 | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2026-06-08 |
| BC-3046 | HAY-LT-118 | MR57WC2 | 3C:52:82:08:1E:EC | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-01-24 |
| BC-3048 | BCS-X3H705 | X3H705F | 00:68:EB:49:B7:B2 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-01-18 |
| BC-3049 | HAY-LT-120 | XNDDDKR | F8:75:A4:37:09:E4 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-08-01 |
| BC-3053 | HAY-LT-121 | PYXN12R | A4:BB:6D:BE:72:F9 | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2025-11-11 |
| BC-3057 | HAY-LT-122 | X9PV2DT | 00:68:EB:53:85:E0 | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2026-07-04 |
| BC-3059 | HAY-LT-123 | 49TXKRR | 3C:52:82:B7:88:ED | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2025-10-07 |
| BC-3060 | HAY-LT-124 | J7121HX | 3C:52:82:25:A8:00 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-01-04 |
| BC-3061 | BCS-1BRW42 | 1BRW42X | 00:68:EB:99:35:BA | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-03-19 |
| BC-3063 | HAY-LT-126 | RC68ZXV | A4:BB:6D:C8:70:C4 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2025-11-17 |
| BC-3064 | HAY-LT-127 | S14V914 | F8:75:A4:A8:5A:7F | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2025-11-28 |
| BC-3065 | HAY-LT-128 | 1S0Q0ZH | 00:68:EB:C3:17:FA | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-03-02 |
| BC-3066 | HAY-LT-129 | 905BBQ4 | 00:68:EB:47:F7:01 | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2025-11-19 |
| BC-3070 | HAY-LT-130 | D991BP2 | 00:68:EB:D3:29:56 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2025-10-11 |
| BC-3073 | HAY-LT-132 | YWNV810 | F8:75:A4:17:A5:96 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-01-18 |
| BC-3074 | HAY-LT-133 | X0ZCDZ4 | 3C:52:82:F5:93:A3 | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2025-11-09 |
| BC-3077 | HAY-LT-134 | Z8FNHFK | 00:68:EB:B3:EF:14 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-03-11 |
| BC-3080 | HAY-LT-135 | YJG2ZZ9 | F8:75:A4:73:AF:1B | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2025-12-23 |
| BC-3081 | HAY-LT-136 | ZB7V46W | A4:BB:6D:7C:EA:B7 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-04-10 |
| BC-3083 | HAY-LT-137 | BXYPM43 | 00:68:EB:0F:E4:B9 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2025-12-27 |
| BC-3086 | HAY-LT-138 | 5201H0K | A4:BB:6D:CE:7F:BF | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-07-13 |
| BC-3090 | BCS-8S9L10 | 8S9L10N | F8:75:A4:34:F2:45 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-02-27 |
| BC-3093 | HAY-LT-140 | P3KPJ3D | F8:75:A4:44:C6:FB | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-07-18 |
| BC-3096 | HAY-LT-141 | 5FD2HS2 | A4:BB:6D:33:68:45 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-08-27 |
| BC-3100 | HAY-LT-142 | JBKC3W2 | A4:BB:6D:CA:E5:9E | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-07-28 |
| BC-3101 | HAY-LT-143 | 5VR1JFQ | 3C:52:82:4D:53:D6 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2025-11-15 |
| BC-3102 | HAY-LT-144 | NH6XF15 | F8:75:A4:4A:CF:C0 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-06-16 |
| BC-3104 | HAY-LT-145 | M4B7ZZM | F8:75:A4:78:7E:D1 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-07-26 |
| BC-3105 | HAY-LT-146 | CY9JNZM | A4:BB:6D:77:AB:CF | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2026-07-25 |
| BC-3108 | HAY-LT-147 | NP09SBK | 3C:52:82:67:B6:1F | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2026-04-21 |
| BC-3111 | HAY-LT-148 | 3PD0TV4 | 00:68:EB:5D:BA:05 | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2025-10-30 |
| BC-3112 | HAY-LT-149 | D3HWDFR | F8:75:A4:61:E5:38 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2025-12-27 |
| BC-3113 | HAY-LT-150 | YM7QDWJ | 00:68:EB:77:92:81 | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2026-04-02 |
| BC-3115 | HAY-LT-151 | BHWS5DX | 3C:52:82:70:94:C3 | Laptop | ThinkPad T14 | Windows 11 Enterprise | Haywood Rd | In service | 2026-02-12 |
| BC-3116 | HAY-LT-152 | V0D8MD0 | 00:68:EB:2A:BC:8F | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2025-11-21 |
| BC-3118 | HAY-LT-153 | JYBPYF1 | 00:68:EB:8A:85:B2 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2025-12-12 |
| BC-3119 | HAY-LT-154 | C2MLG98 | A4:BB:6D:91:7C:49 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-09-12 |
| BC-3123 | HAY-LT-155 | RWHM5JZ | 3C:52:82:40:72:36 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2025-11-17 |
| BC-3126 | HAY-LT-156 | VPGBCWF | 3C:52:82:11:E0:FF | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-06-26 |
| BC-3129 | HAY-LT-157 | NX7NWST | 3C:52:82:25:82:37 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2026-05-10 |
| BC-3131 | HAY-LT-158 | XM0X8B5 | A4:BB:6D:BA:D1:10 | Laptop | Latitude 7440 | Windows 11 Enterprise | Haywood Rd | In service | 2025-10-08 |
| BC-3132 | HAY-LT-159 | VS1NHQK | F8:75:A4:EA:49:59 | Laptop | Latitude 5450 | Windows 11 Enterprise | Haywood Rd | In service | 2026-07-14 |

… (475 more rows in the original file)

**Sheet: AD\_computers**

| Directory computer objects, 2026-10-01 07:14 ET. Times UTC. |   |   |   |   |   |
|---|---|---|---|---|---|
| name | operating\_system | enabled | last\_logon\_timestamp | ou | created |
| HAY-LT-101 | Windows 11 Enterprise | TRUE | 2026-09-28 13:55 | Laptops | 2025-01-13 |
| HAY-LT-102 | Windows 11 Enterprise | TRUE | 2026-09-24 07:55 | Laptops | 2025-03-02 |
| HAY-LT-103 | Windows 11 Enterprise | TRUE | 2026-09-30 17:27 | Laptops | 2023-12-28 |
| HAY-LT-104 | Windows 11 Enterprise | TRUE | 2026-09-21 05:09 | Laptops | 2024-11-01 |
| HAY-LT-105 | Windows 11 Enterprise | TRUE | 2026-09-24 03:50 | Laptops | 2022-10-08 |
| HAY-LT-106 | Windows 11 Enterprise | TRUE | 2026-09-19 09:56 | Laptops | 2022-08-29 |
| HAY-LT-107 | Windows 11 Enterprise | TRUE | 2026-09-20 19:22 | Laptops | 2021-06-29 |
| HAY-LT-108 | Windows 11 Enterprise | TRUE | 2026-09-19 17:50 | Laptops | 2024-06-28 |
| HAY-LT-109 | Windows 11 Enterprise | TRUE | 2026-09-19 02:06 | Laptops | 2022-07-29 |
| HAY-LT-110 | Windows 11 Enterprise | TRUE | 2026-09-22 07:50 | Laptops | 2022-03-29 |
| HAY-LT-111 | Windows 11 Enterprise | TRUE | 2026-09-23 19:03 | Laptops | 2022-09-06 |
| HAY-LT-112 | Windows 11 Enterprise | TRUE | 2026-09-22 02:59 | Laptops | 2023-06-24 |
| HAY-LT-113 | Windows 11 Enterprise | TRUE | 2026-09-30 11:27 | Laptops | 2022-07-05 |
| HAY-LT-114 | Windows 11 Enterprise | TRUE | 2026-09-30 13:12 | Laptops | 2024-05-12 |
| HAY-LT-115 | Windows 11 Enterprise | TRUE | 2026-09-20 18:08 | Laptops | 2025-03-23 |
| HAY-LT-116 | Windows 11 Enterprise | TRUE | 2026-09-23 09:31 | Laptops | 2026-05-25 |
| HAY-LT-117 | Windows 11 Enterprise | TRUE | 2026-09-30 00:42 | Laptops | 2025-06-01 |
| HAY-LT-118 | Windows 11 Enterprise | TRUE | 2026-09-23 06:21 | Laptops | 2025-01-26 |
| HAY-LT-119 | Windows 11 Enterprise | TRUE | 2026-09-28 08:56 | Laptops | 2021-04-25 |
| HAY-LT-120 | Windows 11 Enterprise | TRUE | 2026-09-21 21:12 | Laptops | 2026-05-22 |
| HAY-LT-121 | Windows 11 Enterprise | TRUE | 2026-09-27 07:27 | Laptops | 2024-07-30 |
| HAY-LT-122 | Windows 11 Enterprise | TRUE | 2026-09-21 02:19 | Laptops | 2022-11-15 |
| HAY-LT-123 | Windows 11 Enterprise | TRUE | 2026-09-27 21:25 | Laptops | 2026-01-02 |
| HAY-LT-124 | Windows 11 Enterprise | TRUE | 2026-09-20 09:19 | Laptops | 2026-02-09 |
| HAY-LT-125 | Windows 11 Enterprise | TRUE | 2026-09-27 02:04 | Laptops | 2025-07-10 |
| HAY-LT-126 | Windows 11 Enterprise | TRUE | 2026-09-24 11:02 | Laptops | 2024-10-07 |
| HAY-LT-127 | Windows 11 Enterprise | TRUE | 2026-09-21 22:23 | Laptops | 2024-04-05 |
| HAY-LT-128 | Windows 11 Enterprise | TRUE | 2026-09-27 18:23 | Laptops | 2023-01-26 |
| HAY-LT-129 | Windows 11 Enterprise | TRUE | 2026-09-28 05:35 | Laptops | 2022-03-12 |
| HAY-LT-130 | Windows 11 Enterprise | TRUE | 2026-09-28 16:32 | Laptops | 2026-04-27 |
| HAY-LT-131 | Windows 11 Enterprise | TRUE | 2026-09-20 08:59 | Laptops | 2023-08-04 |
| HAY-LT-132 | Windows 11 Enterprise | TRUE | 2026-09-26 01:05 | Laptops | 2021-06-21 |
| HAY-LT-133 | Windows 11 Enterprise | TRUE | 2026-09-26 22:32 | Laptops | 2025-02-18 |
| HAY-LT-134 | Windows 11 Enterprise | TRUE | 2026-09-27 19:05 | Laptops | 2024-09-10 |
| HAY-LT-135 | Windows 11 Enterprise | TRUE | 2026-09-23 12:52 | Laptops | 2026-04-29 |
| HAY-LT-136 | Windows 11 Enterprise | TRUE | 2026-09-27 01:21 | Laptops | 2024-06-17 |
| HAY-LT-137 | Windows 11 Enterprise | TRUE | 2026-09-27 18:19 | Laptops | 2024-06-05 |
| HAY-LT-138 | Windows 11 Enterprise | TRUE | 2026-09-27 14:01 | Laptops | 2023-07-18 |
| HAY-LT-139 | Windows 11 Enterprise | TRUE | 2026-09-19 14:07 | Laptops | 2024-01-04 |
| HAY-LT-140 | Windows 11 Enterprise | TRUE | 2026-09-23 10:39 | Laptops | 2023-10-20 |
| HAY-LT-141 | Windows 11 Enterprise | TRUE | 2026-09-19 02:09 | Laptops | 2023-06-05 |
| HAY-LT-142 | Windows 11 Enterprise | TRUE | 2026-09-25 01:03 | Laptops | 2021-08-13 |
| HAY-LT-143 | Windows 11 Enterprise | TRUE | 2026-09-23 20:54 | Laptops | 2025-03-11 |
| HAY-LT-144 | Windows 11 Enterprise | TRUE | 2026-09-19 10:25 | Laptops | 2021-08-27 |
| HAY-LT-145 | Windows 11 Enterprise | TRUE | 2026-09-30 20:51 | Laptops | 2021-10-13 |
| HAY-LT-146 | Windows 11 Enterprise | TRUE | 2026-09-24 13:39 | Laptops | 2024-11-07 |
| HAY-LT-147 | Windows 11 Enterprise | TRUE | 2026-09-20 15:46 | Laptops | 2022-09-20 |
| HAY-LT-148 | Windows 11 Enterprise | TRUE | 2026-09-28 11:33 | Laptops | 2024-11-22 |
| HAY-LT-149 | Windows 11 Enterprise | TRUE | 2026-09-30 16:16 | Laptops | 2024-12-16 |
| HAY-LT-150 | Windows 11 Enterprise | TRUE | 2026-09-29 21:27 | Laptops | 2025-09-25 |
| HAY-LT-151 | Windows 11 Enterprise | TRUE | 2026-09-27 13:55 | Laptops | 2023-08-18 |
| HAY-LT-152 | Windows 11 Enterprise | TRUE | 2026-09-23 15:34 | Laptops | 2025-09-26 |
| HAY-LT-153 | Windows 11 Enterprise | TRUE | 2026-09-19 18:30 | Laptops | 2023-04-05 |
| HAY-LT-154 | Windows 11 Enterprise | TRUE | 2026-09-25 18:47 | Laptops | 2024-04-10 |
| HAY-LT-155 | Windows 11 Enterprise | TRUE | 2026-09-24 16:08 | Laptops | 2021-08-23 |
| HAY-LT-156 | Windows 11 Enterprise | TRUE | 2026-09-25 06:59 | Laptops | 2026-05-16 |
| HAY-LT-157 | Windows 11 Enterprise | TRUE | 2026-09-23 02:18 | Laptops | 2021-09-22 |
| HAY-LT-158 | Windows 11 Enterprise | TRUE | 2026-09-27 00:57 | Laptops | 2025-04-14 |

… (399 more rows in the original file)

**Sheet: EDR\_agents**

| EDR console, device list, all records, 2026-10-01 07:20 ET. Times UTC. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| agent\_id | hostname | serial | os | site\_group | policy | agent\_version | status | last\_seen |
| 8622353eadfe | DESKTOP-1YYTFBV | GRNPJFZ | Windows 11 Enterprise | Haywood Rd | Prevent | 7.2.11 | Healthy | 2026-04-20 23:27 |
| 9d719de0ba8b | DESKTOP-35P6LN3 | PYXN12R | Windows 11 Enterprise | Haywood Rd | Prevent | 7.2.11 | Healthy | 2026-07-14 11:57 |
| fd173a8f1814 | DESKTOP-6H47YB2 | VNT0X96 | Windows 11 Enterprise | Remote | Prevent | 7.2.11 | Healthy | 2026-04-11 19:02 |
| 1aefb95cd469 | DESKTOP-6M8HXRV | K66RF86 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.2.11 | Healthy | 2026-07-07 20:17 |
| f49691b9fecc | DESKTOP-8VVPPJ1 | CRN12QD | Windows 11 Enterprise | Haywood Rd | Prevent | 7.2.11 | Healthy | 2026-07-11 13:26 |
| fa206de84c12 | DESKTOP-DG0TKH9 | PDMRWMZ | Windows 11 Enterprise | Remote | Prevent | 7.2.11 | Healthy | 2026-04-18 16:11 |
| ce1ecae4cbbe | DESKTOP-JXSGGXN | YJG2ZZ9 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.2.11 | Healthy | 2026-07-11 16:26 |
| 0a8ad7fa7682 | DESKTOP-M5TH46L | 3F3KK4K | Windows 11 Enterprise | White Horse Rd | Prevent | 7.2.11 | Healthy | 2026-07-17 08:25 |
| 2dfb212838b9 | DESKTOP-SCXCWWP | 0L3ZM0J | Windows 11 Enterprise | Haywood Rd | Prevent | 7.2.11 | Healthy | 2026-06-12 05:45 |
| 6ff0246d7ae3 | HAY-LT-101 | DGHHJYY | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-25 05:34 |
| 2abd139888f8 | HAY-LT-102 | HS3JNZV | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-29 01:08 |
| 1fbb512fae7c | HAY-LT-103 | 25NS7JK | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-26 05:49 |
| a7c4f82d16ef | HAY-LT-104 | JVTKFQP | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-24 12:25 |
| 8ca3a357bdaa | HAY-LT-105 | 54JXMLC | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-25 18:35 |
| 37e4478449a8 | HAY-LT-106 | 36K3TBZ | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-24 18:21 |
| 64601703f6a2 | HAY-LT-107 | 6VF1QF1 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-28 01:51 |
| 18a3fe7170d1 | HAY-LT-108 | ZN7C5CJ | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-30 04:41 |
| e06de5ce2df1 | HAY-LT-109 | L47X7KZ | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-08-26 14:38 |
| 644939d1d077 | HAY-LT-110 | R4KTD50 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-25 04:05 |
| e677c9b85a3b | HAY-LT-111 | 0C9NPPW | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-30 17:34 |
| 97b6eacc70f3 | HAY-LT-112 | LVLGBP1 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-27 21:52 |
| 4094f8bfaf02 | HAY-LT-113 | L0HZ5NR | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-26 04:14 |
| 22391df69290 | HAY-LT-114 | RJV9S9H | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-30 12:14 |
| 3a3f8aff2218 | HAY-LT-115 | RD0XQJ6 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-10-01 03:49 |
| d8a19e259405 | HAY-LT-116 | ZRHFW5D | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-28 20:26 |
| 4d2f005e3283 | HAY-LT-117 | QTTVC4M | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-27 04:10 |
| e4f88e72dc6c | HAY-LT-118 | MR57WC2 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-29 17:05 |
| 11f135c214d9 | HAY-LT-119 | X3H705F | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-26 03:36 |
| 9b24814f7684 | HAY-LT-120 | XNDDDKR | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-27 04:09 |
| 2a2f18281288 | HAY-LT-121 | PYXN12R | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-28 10:33 |
| f0b061bbf0f3 | HAY-LT-122 | X9PV2DT | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-29 16:30 |
| b1d8ed4f46c3 | HAY-LT-123 | 49TXKRR | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-26 08:19 |
| 21754e05faeb | HAY-LT-124 | J7121HX | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-26 23:01 |
| 7d702f7294df | HAY-LT-125 | 1BRW42X | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-24 08:26 |
| d916cf025582 | HAY-LT-126 | RC68ZXV | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-27 12:15 |
| aebbe4938f0d | HAY-LT-127 | S14V914 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-24 10:28 |
| 912ef6680a29 | HAY-LT-128 | 1S0Q0ZH | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-28 05:50 |
| d1273422b8e2 | HAY-LT-129 | 905BBQ4 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-26 02:56 |
| db3b2fca6210 | HAY-LT-130 | D991BP2 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-26 12:00 |
| 46e9bc065f46 | HAY-LT-131 | 9SSJZVZ | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-28 20:18 |
| d4bf866a5446 | HAY-LT-132 | YWNV810 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-26 20:27 |
| d25164019acd | HAY-LT-133 | X0ZCDZ4 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-27 03:55 |
| cacd0c535bf8 | HAY-LT-134 | Z8FNHFK | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-28 10:36 |
| 1a2e52d1b508 | HAY-LT-135 | YJG2ZZ9 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-25 01:19 |
| 4eade42880da | HAY-LT-136 | ZB7V46W | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-29 05:42 |
| fa48ab07f2fc | HAY-LT-137 | BXYPM43 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-29 11:19 |
| 5446c57b9c4b | HAY-LT-138 | 5201H0K | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-25 23:58 |
| db3298b41fcf | HAY-LT-139 | 8S9L10N | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-30 01:44 |
| 54f37f6d1334 | HAY-LT-140 | P3KPJ3D | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-10-01 01:15 |
| 898c5ba1a963 | HAY-LT-141 | 5FD2HS2 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-24 05:08 |
| 467df485566d | HAY-LT-142 | JBKC3W2 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.3.40 | Healthy | 2026-09-29 22:05 |
| 1f20b53fb665 | HAY-LT-143 | 5VR1JFQ | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-30 05:04 |
| 24679b82b8d8 | HAY-LT-144 | NH6XF15 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-28 22:17 |
| 9f1a9e0be18f | HAY-LT-145 | M4B7ZZM | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-28 04:01 |
| 4e5e421319a9 | HAY-LT-146 | CY9JNZM | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-27 00:56 |
| db0c9f5a426f | HAY-LT-147 | NP09SBK | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-27 07:46 |
| 4e21e2348d88 | HAY-LT-148 | 3PD0TV4 | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-28 09:09 |
| 93e793b11fb8 | HAY-LT-149 | D3HWDFR | Windows 11 Enterprise | Haywood Rd | Prevent | 7.4.18 | Healthy | 2026-09-26 01:35 |

… (356 more rows in the original file)

**Sheet: NAC\_September**

| Network access control, endpoints seen 1-30 Sep 2026. Times UTC. VPN clients are not recorded here. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| mac | hostname | site | segment | profiled\_as | identity\_group | last\_seen |
| 00:1D:9C:EF:9C:13 |   | White Horse Rd | WHR-PROD 40 | PLC | Corporate | 2026-09-11 11:02 |
| 3C:52:82:41:83:BC | INS-16 | White Horse Rd | WHR-PROD 40 | Windows workstation | Corporate | 2026-09-29 07:52 |
| 00:1D:9C:4C:5D:EC |   | White Horse Rd | WHR-PROD 40 | PLC | Corporate | 2026-09-19 07:09 |
| 3C:52:82:03:C2:50 | WHR-WS-357 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-25 00:51 |
| 3C:52:82:57:14:C4 | HAYAPP02 | Haywood Rd | Server VLAN | Windows server | Corporate | 2026-09-28 21:48 |
| 00:68:EB:84:8B:F1 | HAY-LT-211 | Haywood Rd | Corp Wi-Fi | Windows workstation | Corporate | 2026-09-27 02:36 |
| F8:75:A4:68:64:27 | WHR-LT-453 | White Horse Rd | Corp Wi-Fi | Windows workstation | Corporate | 2026-09-26 02:44 |
| A4:BB:6D:82:0D:CB | WHR-WS-352 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-24 02:29 |
| 80:5E:C0:DE:B8:42 |   | Haywood Rd | Voice VLAN | IP phone | Corporate | 2026-09-21 07:11 |
| F8:75:A4:8A:4C:A9 | HAY-LT-185 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-23 12:46 |
| 3C:52:82:78:C2:C4 | HAY-WS-207 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-30 06:19 |
| F8:75:A4:3D:95:50 | HAY-LT-116 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-28 05:41 |
| 00:68:EB:6E:3B:9D | WHR-WS-321 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-28 16:56 |
| 3C:52:82:0D:0B:4D | WHR-LT-438 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-30 20:40 |
| A4:BB:6D:DD:1D:59 | HAY-WS-238 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-25 02:12 |
| 3C:52:82:FB:02:8F | WHR-WS-328 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-24 22:59 |
| A4:BB:6D:5D:D6:D9 | KERN-FSE3 | White Horse Rd | Vendor Wi-Fi | Windows workstation | Guest | 2026-09-06 12:48 |
| DA:A1:19:F5:DC:F8 |   | Haywood Rd | Guest Wi-Fi | Mobile device | Guest | 2026-09-16 02:00 |
| 00:68:EB:5D:BA:05 | HAY-LT-148 | Haywood Rd | Corp Wi-Fi | Windows workstation | Corporate | 2026-09-24 12:58 |
| 80:5E:C0:B1:57:1D |   | Haywood Rd | Voice VLAN | IP phone | Corporate | 2026-09-13 14:14 |
| 80:5E:C0:84:77:0F |   | White Horse Rd | Voice VLAN | IP phone | Corporate | 2026-09-18 22:48 |
| 3C:52:82:B3:40:5A | HAY-LT-107 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-30 17:11 |
| 3C:52:82:48:42:C0 | HAY-LT-190 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-24 19:51 |
| 00:17:C8:F0:12:EF | PRN | Haywood Rd | Printer VLAN | Printer | Corporate | 2026-09-21 05:35 |
| 00:68:EB:3D:10:A2 | HAY-LT-184 | Haywood Rd | Corp Wi-Fi | Windows workstation | Corporate | 2026-09-24 06:05 |
| 3C:52:82:5E:E7:6A | WHR-LT-432 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-29 14:59 |
| 3C:52:82:CD:7F:D2 | WHR-WS-339 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-26 09:59 |
| F8:75:A4:C4:2F:C4 | HAY-LT-115 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-21 02:07 |
| A4:BB:6D:B1:50:D0 | HAY-WS-243 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-21 13:05 |
| 00:68:EB:7F:DB:F8 | WHR-WS-341 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-26 06:35 |
| 80:5E:C0:4E:32:97 |   | White Horse Rd | Voice VLAN | IP phone | Corporate | 2026-09-18 05:37 |
| 3C:52:82:33:51:11 | HAY-LT-171 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-25 01:41 |
| 00:68:EB:8A:85:B2 | HAY-LT-153 | Haywood Rd | Corp Wi-Fi | Windows workstation | Corporate | 2026-09-29 18:01 |
| A4:BB:6D:7F:25:1F | HAY-LT-192 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-30 04:45 |
| F8:75:A4:74:A3:F6 | WHR-LT-409 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-30 05:40 |
| 3C:52:82:7A:99:3C | HAY-LT-179 | Haywood Rd | Corp Wi-Fi | Windows workstation | Corporate | 2026-09-27 15:06 |
| 3C:52:82:5B:5D:9C | WHR-WS-338 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-28 21:26 |
| A4:BB:6D:2F:92:27 | HAYPKI01 | Haywood Rd | Server VLAN | Windows server | Corporate | 2026-09-30 18:05 |
| F8:75:A4:A8:5A:7F | HAY-LT-127 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-24 23:30 |
| DA:A1:19:F3:1A:7A |   | White Horse Rd | Guest Wi-Fi | Mobile device | Guest | 2026-09-04 03:11 |
| 80:5E:C0:9C:6D:C8 |   | White Horse Rd | Voice VLAN | IP phone | Corporate | 2026-09-06 10:16 |
| F8:75:A4:08:4C:50 | WHR-WS-315 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-23 10:44 |
| 3C:52:82:C2:18:22 | HAY-MB-23 | Haywood Rd | User VLAN | macOS | Corporate | 2026-09-28 21:07 |
| 3C:52:82:08:1E:EC | HAY-LT-118 | Haywood Rd | Corp Wi-Fi | Windows workstation | Corporate | 2026-09-21 00:52 |
| F8:75:A4:2F:3F:DD | HAY-LT-196 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-26 21:26 |
| 3C:52:82:FC:CD:6C | HAY-LT-167 | Haywood Rd | Corp Wi-Fi | Windows workstation | Corporate | 2026-09-21 07:42 |
| DA:A1:19:EF:65:71 |   | Haywood Rd | Guest Wi-Fi | Mobile device | Guest | 2026-09-03 09:47 |
| F8:75:A4:9E:E7:6A | WHR-WS-345 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-24 13:39 |
| 80:5E:C0:F4:37:10 |   | Haywood Rd | Voice VLAN | IP phone | Corporate | 2026-09-29 00:38 |
| 00:68:EB:0F:E4:B9 | HAY-LT-137 | Haywood Rd | Corp Wi-Fi | Windows workstation | Corporate | 2026-09-28 17:11 |
| B8:A4:4F:4D:5D:B6 |   | Haywood Rd | CCTV VLAN | IP camera | Corporate | 2026-09-08 04:03 |
| F8:75:A4:CC:B7:7D | HAY-LT-210 | Haywood Rd | User VLAN | Windows workstation | Corporate | 2026-09-21 14:55 |
| 00:68:EB:F7:DD:00 | WHR-WS-330 | White Horse Rd | User VLAN | Windows workstation | Corporate | 2026-09-26 15:14 |
| 3C:52:82:DB:0D:D0 | INS-03 | White Horse Rd | WHR-PROD 40 | Windows workstation | Corporate | 2026-09-27 23:52 |
| F8:75:A4:B1:45:21 | HAYSQL02 | Haywood Rd | Server VLAN | Windows server | Corporate | 2026-09-26 11:58 |
| 80:5E:C0:B4:A8:58 |   | White Horse Rd | Voice VLAN | IP phone | Corporate | 2026-09-28 18:33 |
| 3C:52:82:70:94:C3 | HAY-LT-151 | Haywood Rd | Corp Wi-Fi | Windows workstation | Corporate | 2026-09-26 13:43 |
| F8:75:A4:F9:69:7F | HAYWEB01 | Haywood Rd | Server VLAN | Linux server | Corporate | 2026-09-26 12:20 |

… (582 more rows in the original file)

## 03\_vuln\_findings\_2026-10-01.csv

[Open the file](inputs/03_vuln_findings_2026-10-01.csv) · CSV table, 331 KB

| finding\_id | hostname | ip | check\_id | title | severity | check\_type | first\_seen | last\_seen | state | fixed\_date |
|---|---|---|---|---|---|---|---|---|---|---|
| F-440239 | HAYSIEM1 | 10.20.10.26 | 184776 | SSL certificate expires within 30 days | Medium | Remote | 2026-04-05 | 2026-05-31 | Fixed | 2026-06-07 |
| F-440742 | HAYBKP01 | 10.20.10.25 | 180555 | VMware Tools: security update (April 2026) | Medium | Local | 2026-04-19 | 2026-05-31 | Fixed | 2026-06-07 |
| F-440829 | REM-LT-528 | 10.60.23.13 | 180147 | Zoom Workplace: security update (April 2026) | Medium | Local | 2026-04-19 | 2026-05-31 | Fixed | 2026-06-07 |
| F-440916 | HAYSIEM1 | 10.20.10.26 | 180679 | curl / libcurl: security update (April 2026) | High | Local | 2026-04-19 | 2026-06-21 | Fixed | 2026-06-28 |
| F-440941 | WHRCMP01 | 10.40.10.14 | 180860 | PostScript / LPD service reports vulnerable version (April 2026) | High | Remote | 2026-04-19 | 2026-05-31 | Fixed | 2026-06-07 |
| F-440955 | HAYSFTP2 | 10.20.10.29 | 180579 | 7-Zip: security update (April 2026) | High | Local | 2026-04-19 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441113 | HAYHV01 | 10.20.10.31 | 180185 | Windows Server: cumulative security update (April 2026) | High | Local | 2026-04-19 | 2026-06-28 | Fixed | 2026-07-05 |
| F-441533 | HAYSQL01 | 10.20.10.17 | 181330 | VMware Tools: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441544 | HAYWSUS1 | 10.20.10.23 | 181525 | OpenSSH service banner reports vulnerable version (May 2026) | High | Remote | 2026-05-17 | 2026-06-21 | Fixed | 2026-06-28 |
| F-441550 | HAYDC01 | 10.20.10.11 | 181420 | curl / libcurl: security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441562 | HAYAPP01 | 10.20.10.19 | 181264 | Microsoft ODBC / OLE DB driver: security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441578 | HAYSQL02 | 10.20.10.18 | 181264 | Microsoft ODBC / OLE DB driver: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441591 | HAYAPP03 | 10.20.10.21 | 181064 | Windows Server: cumulative security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441597 | HAYSFTP2 | 10.20.10.29 | 181277 | SQL Server client components: security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441599 | HAYWSUS1 | 10.20.10.23 | 181291 | OpenSSL library bundled with application: update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441609 | HAYPKI01 | 10.20.10.22 | 181143 | Windows Server: servicing stack update (May 2026) | Medium | Local | 2026-05-17 | 2026-08-09 | Fixed | 2026-08-16 |
| F-441622 | HAYFS01 | 10.20.10.14 | 181511 | HTTP service banner reports vulnerable version (May 2026) | High | Remote | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441647 | WHR-WS-308 | 10.40.22.13 | 181036 | Zoom Workplace: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441672 | HAYSIEM1 | 10.20.10.26 | 181297 | Java Runtime: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441673 | HAYERP02 | 10.20.10.13 | 181330 | VMware Tools: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441680 | WHRSPL02 | 10.40.10.24 | 181449 | RHEL 9: kernel security update (May 2026) | High | Local | 2026-05-17 | 2026-07-26 | Fixed | 2026-08-02 |
| F-441681 | HAYHV03 | 10.20.10.33 | 181181 | Windows Server: Secure Boot DBX update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441683 | WHRDC01 | 10.40.10.11 | 181277 | SQL Server client components: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441687 | HAY-WS-241 | 10.20.22.71 | 180899 | Microsoft Edge: security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441689 | HAYAPP02 | 10.20.10.20 | 181291 | OpenSSL library bundled with application: update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441692 | HAYWEC01 | 10.20.10.27 | 181420 | curl / libcurl: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441702 | HAY-WS-255 | 10.20.23.72 | 181013 | .NET Runtime: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441705 | WHRCMP02 | 10.40.10.15 | 181420 | curl / libcurl: security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441714 | HAY-LT-222 | 10.20.21.56 | 181013 | .NET Runtime: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-28 | Fixed | 2026-07-05 |
| F-441718 | HAYAPP01 | 10.20.10.19 | 181330 | VMware Tools: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441728 | HAYPKI01 | 10.20.10.22 | 181330 | VMware Tools: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441738 | HAYAPP03 | 10.20.10.21 | 181330 | VMware Tools: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441751 | HAYRDG01 | 10.20.10.30 | 181143 | Windows Server: servicing stack update (May 2026) | Medium | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441759 | HAYPKI01 | 10.20.10.22 | 181246 | Microsoft Visual C++ Redistributable: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441767 | HAYRDG01 | 10.20.10.30 | 181511 | HTTP service banner reports vulnerable version (May 2026) | High | Remote | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441769 | HAY-WS-237 | 10.20.23.66 | 181013 | .NET Runtime: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441780 | HAYFS01 | 10.20.10.14 | 181214 | .NET Runtime: security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441788 | HAYSQL01 | 10.20.10.17 | 181264 | Microsoft ODBC / OLE DB driver: security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441806 | WHR-WS-360 | 10.40.21.30 | 181036 | Zoom Workplace: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441821 | HAYMON01 | 10.20.10.40 | 181525 | OpenSSH service banner reports vulnerable version (May 2026) | High | Remote | 2026-05-17 | 2026-06-14 | Fixed | 2026-06-21 |
| F-441833 | HAY-LT-229 | 10.20.23.49 | 181013 | .NET Runtime: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-14 | Fixed | 2026-06-21 |
| F-441837 | HAYFS02 | 10.20.10.15 | 181214 | .NET Runtime: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-14 | Fixed | 2026-06-21 |
| F-441843 | WHRHV01 | 10.40.10.20 | 181131 | Windows Server: Print Spooler security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441849 | HAYSQL01 | 10.20.10.17 | 181131 | Windows Server: Print Spooler security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441853 | REM-LT-537 | 10.60.23.18 | 180884 | Windows 11: security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441856 | WHR-LT-424 | 10.40.21.35 | 181036 | Zoom Workplace: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441860 | HAY-WS-229 | 10.20.22.67 | 181036 | Zoom Workplace: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-28 | Fixed | 2026-07-05 |
| F-441864 | WHRPRT01 | 10.40.10.18 | 181143 | Windows Server: servicing stack update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441876 | HAYHV01 | 10.20.10.31 | 181330 | VMware Tools: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441911 | HAYERP02 | 10.20.10.13 | 181181 | Windows Server: Secure Boot DBX update (May 2026) | High | Local | 2026-05-17 | 2026-06-14 | Fixed | 2026-06-21 |
| F-441914 | HAY-LT-157 | 10.20.22.30 | 181013 | .NET Runtime: security update (May 2026) | Medium | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441919 | WHRIMG01 | 10.40.10.16 | 181143 | Windows Server: servicing stack update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441927 | HAYWEB01 | 10.20.10.35 | 181464 | RHEL 9: openssl security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441928 | HAYAPP01 | 10.20.10.19 | 181365 | Windows Defender platform: update (May 2026) | Medium | Local | 2026-05-17 | 2026-06-28 | Fixed | 2026-07-05 |
| F-441930 | WHRMES01 | 10.40.10.19 | 181225 | ASP.NET Core Runtime: security update (May 2026) | High | Local | 2026-05-17 | 2026-06-28 | Fixed | 2026-07-05 |
| F-441932 | HAYSFTP2 | 10.20.10.29 | 181131 | Windows Server: Print Spooler security update (May 2026) | High | Local | 2026-05-17 | 2026-06-07 | Fixed | 2026-06-14 |
| F-441950 | HAYAPP02 | 10.20.10.20 | 181365 | Windows Defender platform: update (May 2026) | Medium | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441954 | HAYSQL02 | 10.20.10.18 | 181381 | Backup agent: security update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |
| F-441959 | HAYHV03 | 10.20.10.33 | 181291 | OpenSSL library bundled with application: update (May 2026) | High | Local | 2026-05-17 | 2026-05-31 | Fixed | 2026-06-07 |

… (2,427 more rows in the original file)

## 04\_scan\_host\_log\_Jun-Sep\_2026.csv

[Open the file](inputs/04_scan_host_log_Jun-Sep_2026.csv) · CSV table, 383 KB

| scan\_date | hostname | ip | result | credentialed | duration\_min | engine\_note |
|---|---|---|---|---|---|---|
| 2026-06-07 | HAY-LT-101 | 10.20.23.11 | Completed | Full | 25.9 |   |
| 2026-06-07 | HAY-LT-102 | 10.20.21.11 | Completed | Full | 17.1 |   |
| 2026-06-07 | HAY-LT-103 | 10.20.23.12 | Completed | Full | 14.8 |   |
| 2026-06-07 | HAY-LT-104 | 10.20.22.11 | Completed | Full | 22.3 |   |
| 2026-06-07 | HAY-LT-105 | 10.20.21.12 | Completed | Full | 24.0 |   |
| 2026-06-07 | HAY-LT-106 | 10.20.21.13 | Completed | Full | 11.1 |   |
| 2026-06-07 | HAY-LT-107 | 10.20.22.12 | Completed | Full | 14.6 |   |
| 2026-06-07 | HAY-LT-108 | 10.20.21.14 | Completed | Full | 11.7 |   |
| 2026-06-07 | HAY-LT-109 | 10.20.23.13 | Completed | Full | 19.4 |   |
| 2026-06-07 | HAY-LT-110 | 10.20.23.14 | Completed | Full | 16.8 |   |
| 2026-06-07 | HAY-LT-111 | 10.20.22.13 | Completed | Full | 23.0 |   |
| 2026-06-07 | HAY-LT-112 | 10.20.21.15 | Completed | Full | 24.4 |   |
| 2026-06-07 | HAY-LT-113 | 10.20.21.16 | Completed | Full | 14.8 |   |
| 2026-06-07 | HAY-LT-114 | 10.20.21.17 | Completed | Full | 18.1 |   |
| 2026-06-07 | HAY-LT-115 | 10.20.21.18 | Completed | Full | 19.9 |   |
| 2026-06-07 | HAY-LT-116 | 10.20.22.14 | Completed | Full | 21.4 |   |
| 2026-06-07 | HAY-LT-117 | 10.20.22.15 | Completed | Full | 23.1 |   |
| 2026-06-07 | HAY-LT-118 | 10.20.22.16 | Completed | Full | 21.5 |   |
| 2026-06-07 | HAY-LT-119 | 10.20.22.17 | Completed | Full | 15.0 |   |
| 2026-06-07 | HAY-LT-120 | 10.20.22.18 | Completed | Full | 24.8 |   |
| 2026-06-07 | HAY-LT-121 | 10.20.23.15 | Completed | Full | 12.6 |   |
| 2026-06-07 | HAY-LT-122 | 10.20.21.19 | Completed | Full | 19.0 |   |
| 2026-06-07 | HAY-LT-123 | 10.20.21.20 | Completed | Full | 17.2 |   |
| 2026-06-07 | HAY-LT-124 | 10.20.21.21 | Completed | Full | 24.4 |   |
| 2026-06-07 | HAY-LT-125 | 10.20.23.16 | Completed | Full | 21.7 |   |
| 2026-06-07 | HAY-LT-126 | 10.20.23.17 | Completed | Full | 13.5 |   |
| 2026-06-07 | HAY-LT-127 | 10.20.23.18 | Completed | Full | 12.7 |   |
| 2026-06-07 | HAY-LT-128 | 10.20.23.19 | Completed | Full | 25.7 |   |
| 2026-06-07 | HAY-LT-129 | 10.20.21.22 | Completed | Full | 22.2 |   |
| 2026-06-07 | HAY-LT-130 | 10.20.23.20 | Completed | Full | 20.0 |   |
| 2026-06-07 | HAY-LT-131 | 10.20.22.19 | Completed | Full | 24.4 |   |
| 2026-06-07 | HAY-LT-132 | 10.20.22.20 | Completed | Full | 17.0 |   |
| 2026-06-07 | HAY-LT-133 | 10.20.23.21 | Completed | Full | 24.4 |   |
| 2026-06-07 | HAY-LT-134 | 10.20.22.21 | Completed | Full | 17.7 |   |
| 2026-06-07 | HAY-LT-135 | 10.20.23.22 | Completed | Full | 25.7 |   |
| 2026-06-07 | HAY-LT-136 | 10.20.22.22 | Completed | Full | 19.6 |   |
| 2026-06-07 | HAY-LT-137 | 10.20.22.23 | Completed | Full | 15.6 |   |
| 2026-06-07 | HAY-LT-138 | 10.20.23.23 | Completed | Full | 22.8 |   |
| 2026-06-07 | HAY-LT-139 | 10.20.21.23 | Completed | Full | 11.9 |   |
| 2026-06-07 | HAY-LT-140 | 10.20.21.24 | Completed | Full | 11.7 |   |
| 2026-06-07 | HAY-LT-141 | 10.20.21.25 | Not reached |   |   |   |
| 2026-06-07 | HAY-LT-142 | 10.20.23.24 | Completed | Full | 22.5 |   |
| 2026-06-07 | HAY-LT-143 | 10.20.21.26 | Completed | Full | 12.3 |   |
| 2026-06-07 | HAY-LT-144 | 10.20.22.24 | Completed | Full | 22.4 |   |
| 2026-06-07 | HAY-LT-145 | 10.20.23.25 | Completed | Full | 19.8 |   |
| 2026-06-07 | HAY-LT-146 | 10.20.22.25 | Completed | Full | 19.4 |   |
| 2026-06-07 | HAY-LT-147 | 10.20.21.27 | Completed | Full | 14.7 |   |
| 2026-06-07 | HAY-LT-148 | 10.20.21.28 | Completed | Full | 17.9 |   |
| 2026-06-07 | HAY-LT-149 | 10.20.21.29 | Completed | Full | 17.2 |   |
| 2026-06-07 | HAY-LT-150 | 10.20.23.26 | Completed | Full | 12.6 |   |
| 2026-06-07 | HAY-LT-151 | 10.20.22.26 | Completed | Full | 17.9 |   |
| 2026-06-07 | HAY-LT-152 | 10.20.23.27 | Completed | Full | 16.0 |   |
| 2026-06-07 | HAY-LT-153 | 10.20.22.27 | Completed | Full | 17.6 |   |
| 2026-06-07 | HAY-LT-154 | 10.20.22.28 | Completed | Full | 21.6 |   |
| 2026-06-07 | HAY-LT-155 | 10.20.22.29 | Completed | Full | 16.1 |   |
| 2026-06-07 | HAY-LT-156 | 10.20.21.30 | Completed | Full | 23.3 |   |
| 2026-06-07 | HAY-LT-157 | 10.20.22.30 | Completed | Full | 16.2 |   |
| 2026-06-07 | HAY-LT-158 | 10.20.21.31 | Completed | Full | 12.0 |   |
| 2026-06-07 | HAY-LT-159 | 10.20.21.32 | Completed | Full | 22.2 |   |

… (6,656 more rows in the original file)

## 05\_siem\_alerts\_Apr-Sep\_2026.csv

[Open the file](inputs/05_siem_alerts_Apr-Sep_2026.csv) · CSV table, 559 KB

| alert\_id | created\_utc | severity | rule\_id | rule\_name | log\_source | host | acknowledged\_utc | acknowledged\_by | closed\_utc | disposition |
|---|---|---|---|---|---|---|---|---|---|---|
| A88142 | 2026-04-01T05:40:33Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-125 | 2026-04-01T05:55:56Z | oncall | 2026-04-01T06:11:12Z | Benign - expected activity |
| A88143 | 2026-04-01T11:51:52Z | High | R-1112 | Domain account created outside provisioning | HAYDC01 | HAYDC01 | 2026-04-01T23:21:04Z | f.long | 2026-04-01T23:28:26Z | Benign - expected activity |
| A88147 | 2026-04-01T12:31:03Z | Critical | R-2110 | Credential access: LSASS handle | EDR | WHR-LT-427 | 2026-04-01T12:45:39Z | j.huang | 2026-04-01T13:32:10Z | Benign - expected activity |
| A88150 | 2026-04-01T12:31:24Z | High | R-3105 | Large outbound transfer over clear-text protocol | WHRFW01 | WHR-WS-346 | 2026-04-01T13:29:07Z | j.huang | 2026-04-01T18:30:17Z | False positive |
| A88151 | 2026-04-01T12:31:47Z | High | R-2107 | New service from user-writable path | EDR | HAY-LT-227 | 2026-04-01T12:56:22Z | j.huang | 2026-04-01T13:50:48Z | False positive |
| A88154 | 2026-04-01T13:00:10Z | Medium | R-1119 | Multiple account lockouts | WHRDC02 | WHRDC02 | 2026-04-01T14:01:00Z | j.huang | 2026-04-01T16:49:10Z | False positive |
| A88157 | 2026-04-01T13:22:33Z | High | R-2101 | Encoded PowerShell command line | EDR | WHR-WS-353 | 2026-04-01T13:23:18Z | svc-soar | 2026-04-01T13:41:31Z | Auto-closed - playbook |
| A88158 | 2026-04-01T14:12:05Z | High | R-3105 | Large outbound transfer over clear-text protocol | WHRFW01 | WHR-LT-436 | 2026-04-01T14:28:55Z | f.long | 2026-04-01T14:34:59Z | True positive - contained |
| A88162 | 2026-04-01T14:53:20Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-125 | 2026-04-01T15:01:10Z | j.stevens | 2026-04-01T15:14:52Z | False positive |
| A88164 | 2026-04-01T16:34:55Z | Medium | R-4107 | Mailbox forwarding rule created | MAILGW | MAILGW | 2026-04-01T19:52:49Z | j.huang | 2026-04-01T20:02:53Z | Benign - expected activity |
| A88166 | 2026-04-01T17:43:34Z | Medium | R-1121 | Service account interactive logon | WHRDC02 | WHRDC02 | 2026-04-01T18:27:47Z | j.huang | 2026-04-01T18:40:15Z | False positive |
| A88169 | 2026-04-01T18:47:12Z | High | R-2101 | Encoded PowerShell command line | EDR | HAY-LT-109 | 2026-04-01T18:56:00Z | j.huang | 2026-04-01T20:07:12Z | Benign - expected activity |
| A88170 | 2026-04-01T19:36:19Z | High | R-3102 | Outbound connection to known bad address | HAYFW01 | HAY-LT-168 | 2026-04-01T19:37:03Z | svc-soar | 2026-04-01T20:27:03Z | True positive - contained |
| A88175 | 2026-04-01T21:49:34Z | Medium | R-2115 | Malware blocked | EDR | WHR-WS-322 | 2026-04-01T23:06:22Z | oncall | 2026-04-02T00:12:14Z | False positive |
| A88179 | 2026-04-01T21:49:50Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-187 | 2026-04-02T12:41:13Z | f.long | 2026-04-02T13:19:26Z | Benign - expected activity |
| A88181 | 2026-04-01T22:37:28Z | High | R-2101 | Encoded PowerShell command line | EDR | WHR-LT-438 | 2026-04-01T22:38:31Z | svc-soar | 2026-04-01T23:01:51Z | Auto-closed - playbook |
| A88186 | 2026-04-01T22:59:20Z | Medium | R-1119 | Multiple account lockouts | WHRDC02 | WHRDC02 | 2026-04-02T06:06:13Z | f.long | 2026-04-02T06:51:01Z | True positive - contained |
| A88190 | 2026-04-01T23:39:35Z | High | R-1107 | Kerberos service ticket requests, unusual volume or cipher | WHRDC02 | WHRDC02 | 2026-04-02T08:05:57Z | oncall | 2026-04-02T10:29:17Z | True positive - contained |
| A88194 | 2026-04-02T00:48:42Z | Medium | R-2115 | Malware blocked | EDR | WHR-WS-340 | 2026-04-02T08:41:02Z | f.long | 2026-04-02T09:50:05Z | Duplicate |
| A88196 | 2026-04-02T06:48:55Z | High | R-2101 | Encoded PowerShell command line | EDR | WHR-LT-419 | 2026-04-02T06:49:03Z | svc-soar | 2026-04-02T07:03:18Z | Auto-closed - playbook |
| A88198 | 2026-04-02T09:12:50Z | Medium | R-2115 | Malware blocked | EDR | WHR-WS-357 | 2026-04-02T09:48:18Z | f.long | 2026-04-02T10:51:39Z | Benign - expected activity |
| A88201 | 2026-04-02T09:46:57Z | Medium | R-1119 | Multiple account lockouts | HAYDC01 | HAYDC01 | 2026-04-02T10:26:30Z | f.long | 2026-04-02T10:51:30Z | True positive - contained |
| A88203 | 2026-04-02T12:16:04Z | High | R-3102 | Outbound connection to known bad address | HAYFW01 | HAY-WS-258 | 2026-04-02T12:16:19Z | svc-soar | 2026-04-02T13:20:53Z | Auto-closed - playbook |
| A88205 | 2026-04-02T12:33:35Z | High | R-3102 | Outbound connection to known bad address | HAYFW01 | HAY-LT-232 | 2026-04-02T12:34:01Z | svc-soar | 2026-04-02T12:49:10Z | True positive - contained |
| A88210 | 2026-04-02T12:51:39Z | Medium | R-1121 | Service account interactive logon | HAYDC01 | HAYDC01 | 2026-04-02T13:44:34Z | j.stevens | 2026-04-02T14:03:57Z | False positive |
| A88212 | 2026-04-02T12:52:26Z | High | R-2107 | New service from user-writable path | EDR | WHR-WS-329 | 2026-04-02T13:09:53Z | f.long | 2026-04-02T14:35:10Z | Benign - expected activity |
| A88217 | 2026-04-02T13:30:55Z | High | R-3102 | Outbound connection to known bad address | HAYFW01 | HAYSFTP1 | 2026-04-02T13:37:49Z | j.huang | 2026-04-02T13:43:12Z | False positive |
| A88218 | 2026-04-02T13:37:23Z | Medium | R-1119 | Multiple account lockouts | WHRDC01 | WHRDC01 | 2026-04-02T13:47:35Z | j.huang | 2026-04-02T21:52:30Z | False positive |
| A88222 | 2026-04-02T14:26:04Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-176 | 2026-04-02T14:43:16Z | f.long | 2026-04-02T15:47:36Z | Benign - expected activity |
| A88223 | 2026-04-02T14:35:55Z | Medium | R-2115 | Malware blocked | EDR | HAY-WS-254 | 2026-04-02T14:59:20Z | f.long | 2026-04-02T15:11:33Z | False positive |
| A88225 | 2026-04-02T16:24:39Z | High | R-2101 | Encoded PowerShell command line | EDR | WHR-LT-441 | 2026-04-02T16:25:35Z | svc-soar | 2026-04-02T16:39:01Z | Auto-closed - playbook |
| A88227 | 2026-04-02T17:11:57Z | High | R-1107 | Kerberos service ticket requests, unusual volume or cipher | WHRDC01 | WHRDC01 | 2026-04-02T18:33:56Z | f.long | 2026-04-02T18:50:01Z | Benign - expected activity |
| A88230 | 2026-04-02T17:28:48Z | Medium | R-2115 | Malware blocked | EDR | WHR-LT-424 | 2026-04-02T17:44:58Z | j.huang | 2026-04-02T18:22:22Z | Benign - expected activity |
| A88235 | 2026-04-02T17:46:14Z | Medium | R-1119 | Multiple account lockouts | HAYDC01 | HAYDC01 | 2026-04-02T18:23:50Z | f.long | 2026-04-02T18:34:52Z | Benign - expected activity |
| A88236 | 2026-04-02T18:04:53Z | High | R-4102 | Delivered mail with malicious link, post-delivery verdict | MAILGW | MAILGW | 2026-04-02T18:05:14Z | svc-soar | 2026-04-02T18:19:56Z | True positive - contained |
| A88238 | 2026-04-02T18:11:47Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-149 | 2026-04-02T18:38:08Z | f.long | 2026-04-02T19:03:37Z | Benign - expected activity |
| A88240 | 2026-04-02T18:27:20Z | Medium | R-1121 | Service account interactive logon | HAYDC01 | HAYDC01 | 2026-04-02T18:53:58Z | f.long | 2026-04-02T19:11:47Z | False positive |
| A88243 | 2026-04-02T19:04:50Z | High | R-4102 | Delivered mail with malicious link, post-delivery verdict | MAILGW | MAILGW | 2026-04-02T19:05:00Z | svc-soar | 2026-04-02T19:48:20Z | Auto-closed - playbook |
| A88245 | 2026-04-02T21:30:59Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-166 | 2026-04-02T21:59:43Z | oncall | 2026-04-02T22:28:43Z | False positive |
| A88246 | 2026-04-02T21:52:07Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-147 | 2026-04-02T22:35:18Z | f.long | 2026-04-02T23:01:00Z | False positive |
| A88251 | 2026-04-03T00:12:09Z | Medium | R-1121 | Service account interactive logon | WHRDC01 | WHRDC01 | 2026-04-03T00:30:06Z | oncall | 2026-04-03T04:06:12Z | True positive - contained |
| A88256 | 2026-04-03T04:45:30Z | Medium | R-1119 | Multiple account lockouts | HAYDC01 | HAYDC01 | 2026-04-03T12:04:11Z | f.long | 2026-04-03T12:28:59Z | False positive |
| A88260 | 2026-04-03T04:54:35Z | High | R-4102 | Delivered mail with malicious link, post-delivery verdict | MAILGW | MAILGW | 2026-04-03T04:55:03Z | svc-soar | 2026-04-03T08:02:12Z | Auto-closed - playbook |
| A88261 | 2026-04-03T05:37:34Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-139 | 2026-04-03T12:15:34Z | f.long | 2026-04-03T12:41:36Z | Benign - expected activity |
| A88262 | 2026-04-03T08:08:33Z | Medium | R-2115 | Malware blocked | EDR | WHR-WS-355 | 2026-04-03T08:59:51Z | oncall | 2026-04-03T11:55:21Z | False positive |
| A88263 | 2026-04-03T09:51:20Z | High | R-1113 | Member added to privileged group | WHRDC02 | WHRDC02 | 2026-04-03T10:33:26Z | oncall | 2026-04-03T11:30:01Z | False positive |
| A88266 | 2026-04-03T12:18:10Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-175 | 2026-04-03T12:28:58Z | j.stevens | 2026-04-03T12:50:17Z | False positive |
| A88271 | 2026-04-03T12:21:26Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-138 | 2026-04-03T12:58:48Z | j.huang | 2026-04-03T13:01:06Z | Benign - expected activity |
| A88276 | 2026-04-03T13:18:47Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-150 | 2026-04-03T15:04:32Z | f.long | 2026-04-03T15:45:59Z | Benign - expected activity |
| A88279 | 2026-04-03T14:34:34Z | Medium | R-4107 | Mailbox forwarding rule created | MAILGW | MAILGW | 2026-04-03T14:37:14Z | f.long | 2026-04-03T15:37:39Z | False positive |
| A88284 | 2026-04-03T15:08:30Z | High | R-3105 | Large outbound transfer over clear-text protocol | WHRFW01 | WHR-LT-402 | 2026-04-03T15:32:21Z | j.stevens | 2026-04-03T16:19:07Z | Benign - expected activity |
| A88288 | 2026-04-03T15:38:11Z | High | R-1107 | Kerberos service ticket requests, unusual volume or cipher | HAYDC01 | HAYDC01 | 2026-04-03T15:51:25Z | f.long | 2026-04-03T17:54:07Z | False positive |
| A88290 | 2026-04-03T16:39:54Z | Medium | R-2115 | Malware blocked | EDR | HAY-LT-230 | 2026-04-03T16:48:00Z | j.stevens | 2026-04-03T17:03:32Z | Benign - expected activity |
| A88293 | 2026-04-03T17:35:45Z | Critical | R-1109 | Directory replication request from non-DC | WHRDC02 | WHRDC02 | 2026-04-03T18:00:54Z | j.huang | 2026-04-03T18:44:09Z | False positive |
| A88294 | 2026-04-03T17:38:20Z | Medium | R-1119 | Multiple account lockouts | WHRDC02 | WHRDC02 | 2026-04-03T17:59:27Z | f.long | 2026-04-03T18:10:07Z | Benign - expected activity |
| A88298 | 2026-04-03T17:44:51Z | Medium | R-3110 | Port scan from internal host | WHRFW01 | WHR-WS-334 | 2026-04-03T18:23:08Z | f.long | 2026-04-03T19:25:52Z | Benign - expected activity |
| A88300 | 2026-04-03T18:17:47Z | Medium | R-3110 | Port scan from internal host | WHRFW01 | WHR-LT-440 | 2026-04-03T18:29:23Z | j.stevens | 2026-04-03T20:51:09Z | False positive |
| A88305 | 2026-04-03T18:27:03Z | Medium | R-2115 | Malware blocked | EDR | WHR-LT-417 | 2026-04-03T18:43:28Z | f.long | 2026-04-03T19:09:34Z | True positive - contained |
| A88309 | 2026-04-03T18:44:59Z | High | R-2101 | Encoded PowerShell command line | EDR | WHR-LT-410 | 2026-04-03T18:51:07Z | f.long | 2026-04-03T20:42:42Z | False positive |

… (3,494 more rows in the original file)

## 06\_siem\_source\_volumes\_daily.csv

[Open the file](inputs/06_siem_source_volumes_daily.csv) · CSV table, 311 KB

| date\_utc | log\_source | site | source\_type | events\_received | last\_event\_utc | status |
|---|---|---|---|---|---|---|
| 2026-06-01 | EDR | Cloud | Endpoint agent console | 1177736 | 2026-06-01T23:59:36Z | Reporting |
| 2026-06-01 | HAYAPP01 | Haywood Rd | Server | 75797 | 2026-06-01T23:58:48Z | Reporting |
| 2026-06-01 | HAYAPP02 | Haywood Rd | Server | 42011 | 2026-06-01T23:54:51Z | Reporting |
| 2026-06-01 | HAYBKP01 | Haywood Rd | Server | 72556 | 2026-06-01T23:54:31Z | Reporting |
| 2026-06-01 | HAYDC01 | Haywood Rd | Domain controller | 540437 | 2026-06-01T23:58:47Z | Reporting |
| 2026-06-01 | HAYERP01 | Haywood Rd | Server | 53647 | 2026-06-01T23:58:24Z | Reporting |
| 2026-06-01 | HAYFS01 | Haywood Rd | Server | 80017 | 2026-06-01T23:59:04Z | Reporting |
| 2026-06-01 | HAYFS02 | Haywood Rd | Server | 81622 | 2026-06-01T23:57:36Z | Reporting |
| 2026-06-01 | HAYFW01 | Haywood Rd | Firewall | 4951399 | 2026-06-01T23:58:16Z | Reporting |
| 2026-06-01 | HAYPKI01 | Haywood Rd | Server | 15115 | 2026-06-01T23:57:59Z | Reporting |
| 2026-06-01 | HAYRDG01 | Haywood Rd | Server | 61321 | 2026-06-01T23:56:26Z | Reporting |
| 2026-06-01 | HAYSFTP1 | Haywood Rd | Server | 74708 | 2026-06-01T23:58:29Z | Reporting |
| 2026-06-01 | HAYSFTP2 | Haywood Rd | Server | 68226 | 2026-06-01T23:57:07Z | Reporting |
| 2026-06-01 | HAYSQL01 | Haywood Rd | Server | 83148 | 2026-06-01T23:55:32Z | Reporting |
| 2026-06-01 | HAYVPN01 | Haywood Rd | VPN | 38478 | 2026-06-01T23:56:07Z | Reporting |
| 2026-06-01 | HAYWEB01 | Haywood Rd | Server | 59930 | 2026-06-01T23:57:44Z | Reporting |
| 2026-06-01 | HAYWEB02 | Haywood Rd | Server | 45464 | 2026-06-01T23:58:53Z | Reporting |
| 2026-06-01 | IDP | Cloud | Identity provider | 153743 | 2026-06-01T23:58:22Z | Reporting |
| 2026-06-01 | MAILGW | Cloud | Mail gateway | 94681 | 2026-06-01T23:56:44Z | Reporting |
| 2026-06-01 | NAC | Haywood Rd | Network access control | 85027 | 2026-06-01T23:56:50Z | Reporting |
| 2026-06-01 | WEBPROXY | Cloud | Web proxy | 2550804 | 2026-06-01T23:54:38Z | Reporting |
| 2026-06-01 | WHRCMP01 | White Horse Rd | Server | 77622 | 2026-06-01T23:54:03Z | Reporting |
| 2026-06-01 | WHRCMP02 | White Horse Rd | Server | 68571 | 2026-06-01T23:57:53Z | Reporting |
| 2026-06-01 | WHRDC01 | White Horse Rd | Domain controller | 800980 | 2026-06-01T23:57:24Z | Reporting |
| 2026-06-01 | WHRDC02 | White Horse Rd | Domain controller | 502772 | 2026-06-01T23:54:05Z | Reporting |
| 2026-06-01 | WHRFS01 | White Horse Rd | Server | 62572 | 2026-06-01T23:55:52Z | Reporting |
| 2026-06-01 | WHRFW01 | White Horse Rd | Firewall | 4203467 | 2026-06-01T23:59:27Z | Reporting |
| 2026-06-01 | WHRIMG01 | White Horse Rd | Server | 69574 | 2026-06-01T23:59:42Z | Reporting |
| 2026-06-01 | WHRMES01 | White Horse Rd | Server | 73295 | 2026-06-01T23:56:26Z | Reporting |
| 2026-06-01 | WHRPRT01 | White Horse Rd | Server | 34732 | 2026-06-01T23:59:55Z | Reporting |
| 2026-06-01 | WHRSPL01 | White Horse Rd | Server | 39232 | 2026-06-01T23:59:35Z | Reporting |
| 2026-06-01 | WHRSPL02 | White Horse Rd | Server | 47410 | 2026-06-01T23:54:32Z | Reporting |
| 2026-06-01 | WHRSQL01 | White Horse Rd | Server | 17894 | 2026-06-01T23:56:26Z | Reporting |
| 2026-06-02 | EDR | Cloud | Endpoint agent console | 1431795 | 2026-06-02T23:54:56Z | Reporting |
| 2026-06-02 | HAYAPP01 | Haywood Rd | Server | 87343 | 2026-06-02T23:56:50Z | Reporting |
| 2026-06-02 | HAYAPP02 | Haywood Rd | Server | 37107 | 2026-06-02T23:59:44Z | Reporting |
| 2026-06-02 | HAYBKP01 | Haywood Rd | Server | 75261 | 2026-06-02T23:58:41Z | Reporting |
| 2026-06-02 | HAYDC01 | Haywood Rd | Domain controller | 538929 | 2026-06-02T23:59:18Z | Reporting |
| 2026-06-02 | HAYERP01 | Haywood Rd | Server | 47241 | 2026-06-02T23:55:40Z | Reporting |
| 2026-06-02 | HAYFS01 | Haywood Rd | Server | 83381 | 2026-06-02T23:55:04Z | Reporting |
| 2026-06-02 | HAYFS02 | Haywood Rd | Server | 72783 | 2026-06-02T23:56:53Z | Reporting |
| 2026-06-02 | HAYFW01 | Haywood Rd | Firewall | 4767252 | 2026-06-02T23:55:49Z | Reporting |
| 2026-06-02 | HAYPKI01 | Haywood Rd | Server | 13183 | 2026-06-02T23:55:25Z | Reporting |
| 2026-06-02 | HAYRDG01 | Haywood Rd | Server | 63653 | 2026-06-02T23:56:47Z | Reporting |
| 2026-06-02 | HAYSFTP1 | Haywood Rd | Server | 68864 | 2026-06-02T23:55:08Z | Reporting |
| 2026-06-02 | HAYSFTP2 | Haywood Rd | Server | 57791 | 2026-06-02T23:56:57Z | Reporting |
| 2026-06-02 | HAYSQL01 | Haywood Rd | Server | 81969 | 2026-06-02T23:54:27Z | Reporting |
| 2026-06-02 | HAYVPN01 | Haywood Rd | VPN | 41796 | 2026-06-02T23:56:12Z | Reporting |
| 2026-06-02 | HAYWEB01 | Haywood Rd | Server | 50916 | 2026-06-02T23:56:56Z | Reporting |
| 2026-06-02 | HAYWEB02 | Haywood Rd | Server | 48916 | 2026-06-02T23:57:50Z | Reporting |
| 2026-06-02 | IDP | Cloud | Identity provider | 152229 | 2026-06-02T23:56:01Z | Reporting |
| 2026-06-02 | MAILGW | Cloud | Mail gateway | 98812 | 2026-06-02T23:56:43Z | Reporting |
| 2026-06-02 | NAC | Haywood Rd | Network access control | 79673 | 2026-06-02T23:56:34Z | Reporting |
| 2026-06-02 | WEBPROXY | Cloud | Web proxy | 3020732 | 2026-06-02T23:56:03Z | Reporting |
| 2026-06-02 | WHRCMP01 | White Horse Rd | Server | 72940 | 2026-06-02T23:54:32Z | Reporting |
| 2026-06-02 | WHRCMP02 | White Horse Rd | Server | 74030 | 2026-06-02T23:57:18Z | Reporting |
| 2026-06-02 | WHRDC01 | White Horse Rd | Domain controller | 696802 | 2026-06-02T23:58:23Z | Reporting |
| 2026-06-02 | WHRDC02 | White Horse Rd | Domain controller | 475820 | 2026-06-02T23:58:43Z | Reporting |
| 2026-06-02 | WHRFS01 | White Horse Rd | Server | 63507 | 2026-06-02T23:59:21Z | Reporting |

… (3,967 more rows in the original file)

## 07\_detection\_tests\_2026.xlsx

[Open the file](inputs/07_detection_tests_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Tests**

| Detection validation exercises, rounds 1 and 2. Times UTC. Testers: J. Stevens, F. Long. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| A test counts as detected when the expected rule raises an alert on the target within 60 minutes of execution (see SIEM alert extract). |   |   |   |   |   |   |   |
| test\_ref | round | executed\_utc | attack\_technique | description | target | expected\_rule | tester\_note |
| DT-26-101 | 1 | 2026-07-15 13:05 | T1110.003 | Password spraying, 1 password x 120 accounts | WHRDC01 | R-1104 |   |
| DT-26-102 | 1 | 2026-07-15 13:25 | T1558.003 | Kerberoasting, 14 service tickets (RC4) | WHRDC02 | R-1107 |   |
| DT-26-103 | 1 | 2026-07-15 13:54 | T1003.006 | DCSync using test replication account | WHRDC01 | R-1109 | Test replication account disabled after run |
| DT-26-104 | 1 | 2026-07-15 14:20 | T1136.002 | Create domain account outside provisioning | WHRDC02 | R-1112 |   |
| DT-26-105 | 1 | 2026-07-15 14:38 | T1098 | Add test account to Server Operators | WHRDC01 | R-1113 |   |
| DT-26-106 | 1 | 2026-07-15 14:55 | T1070.001 | Clear Security event log | WHRDC02 | R-1116 | Log backed up before clearing |
| DT-26-107 | 1 | 2026-07-15 15:14 | T1110.003 | Password spraying, 1 password x 120 accounts | HAYDC01 | R-1104 |   |
| DT-26-108 | 1 | 2026-07-15 15:32 | T1558.003 | Kerberoasting, 14 service tickets (RC4) | HAYDC01 | R-1107 |   |
| DT-26-109 | 1 | 2026-07-15 16:00 | T1059.001 | PowerShell with encoded command | HAY-WS-233 | R-2101 |   |
| DT-26-110 | 1 | 2026-07-15 16:17 | T1053.005 | Scheduled task running from user profile | HAY-LT-118 | R-2104 |   |
| DT-26-111 | 1 | 2026-07-15 16:43 | T1543.003 | New service from ProgramData path | WHRCMP02 | R-2107 |   |
| DT-26-112 | 1 | 2026-07-15 17:08 | T1003.001 | LSASS memory read (test tool) | HAYAPP02 | R-2110 |   |
| DT-26-113 | 1 | 2026-07-15 17:31 | T1486 | File-encryption simulator, 500 sample files | INS-07 | R-2120 | Host isolated from job traffic for the test |
| DT-26-114 | 1 | 2026-07-15 17:56 | T1048.003 | Transfer of 2 GB marked file over FTP | WHR-WS-320 | R-3105 |   |
| DT-26-115 | 1 | 2026-07-15 18:23 | T1071.004 | DNS command channel simulator | HAY-WS-233 | R-3112 |   |
| DT-26-116 | 1 | 2026-07-15 18:48 | T1566.002 | Link to test malware page, seeded mailbox | MAILGW | R-4102 |   |
| DT-26-201 | 2 | 2026-09-16 13:10 | T1110.003 | Password spraying, 1 password x 120 accounts | WHRDC01 | R-1104 |   |
| DT-26-202 | 2 | 2026-09-16 13:34 | T1558.003 | Kerberoasting, 14 service tickets (RC4) | WHRDC02 | R-1107 |   |
| DT-26-203 | 2 | 2026-09-16 14:04 | T1003.006 | DCSync using test replication account | WHRDC01 | R-1109 | Test replication account disabled after run |
| DT-26-204 | 2 | 2026-09-16 14:27 | T1136.002 | Create domain account outside provisioning | WHRDC02 | R-1112 |   |
| DT-26-205 | 2 | 2026-09-16 14:53 | T1098 | Add test account to Server Operators | WHRDC01 | R-1113 |   |
| DT-26-206 | 2 | 2026-09-16 15:12 | T1070.001 | Clear Security event log | WHRDC02 | R-1116 | Log backed up before clearing |
| DT-26-207 | 2 | 2026-09-16 15:37 | T1110.003 | Password spraying, 1 password x 120 accounts | HAYDC01 | R-1104 |   |
| DT-26-208 | 2 | 2026-09-16 15:58 | T1558.003 | Kerberoasting, 14 service tickets (RC4) | HAYDC01 | R-1107 |   |
| DT-26-209 | 2 | 2026-09-16 16:25 | T1059.001 | PowerShell with encoded command | HAY-WS-233 | R-2101 |   |
| DT-26-210 | 2 | 2026-09-16 16:43 | T1053.005 | Scheduled task running from user profile | HAY-LT-118 | R-2104 |   |
| DT-26-211 | 2 | 2026-09-16 17:09 | T1543.003 | New service from ProgramData path | WHRCMP02 | R-2107 |   |
| DT-26-212 | 2 | 2026-09-16 17:32 | T1003.001 | LSASS memory read (test tool) | HAYAPP02 | R-2110 |   |
| DT-26-213 | 2 | 2026-09-16 17:52 | T1486 | File-encryption simulator, 500 sample files | INS-07 | R-2120 | Host isolated from job traffic for the test |
| DT-26-214 | 2 | 2026-09-16 18:10 | T1048.003 | Transfer of 2 GB marked file over FTP | WHR-WS-320 | R-3105 |   |
| DT-26-215 | 2 | 2026-09-16 18:27 | T1071.004 | DNS command channel simulator | HAY-WS-233 | R-3112 |   |
| DT-26-216 | 2 | 2026-09-16 18:48 | T1566.002 | Link to test malware page, seeded mailbox | MAILGW | R-4102 |   |

## 08\_phishing\_simulations\_Q2-Q3\_2026.xlsx

[Open the file](inputs/08_phishing_simulations_Q2-Q3_2026.xlsx) · Excel workbook, 95 KB

**Sheet: Campaigns**

| Simulation platform export. Cue count and premise alignment entered by campaign author. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| campaign | subject\_line | premise | cue\_count | premise\_alignment | launch\_utc | delivered |
| PS-26-04 | Parcel held at depot | Generic parcel carrier notice | 19 | Low | 2026-04-14 14:00 | 368 |
| PS-26-05 | You have won a gift card | Generic prize draw | 17 | Low | 2026-05-12 14:30 | 368 |
| PS-26-06 | Password expires today | IT service desk look-alike | 11 | Medium | 2026-06-16 13:30 | 367 |
| PS-26-07 | Shared document waiting | File-share notice, internal sender name | 12 | Medium | 2026-07-21 13:45 | 369 |
| PS-26-08 | Revised holiday overtime schedule | HR look-alike, plant rota wording | 6 | High | 2026-08-25 14:15 | 368 |
| PS-26-09 | Q4 benefits enrollment: action needed | Benefits administrator look-alike, correct plan name | 5 | High | 2026-09-22 14:00 | 368 |

**Sheet: Events**

| campaign | recipient | department | site | event | event\_utc | source\_ip | user\_agent |
|---|---|---|---|---|---|---|---|
| PS-26-04 | P1157 | Client Services | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1248 | Client Services | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1391 | Composition | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1587 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1778 | Plant - Insert | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1994 | Plant - Mail | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1886 | Plant - Insert | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1691 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1301 | IT | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P2074 | Plant - Mail | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1580 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1603 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P2103 | Maintenance | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1365 | Composition | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1529 | HR and Admin | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1608 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1704 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1073 | Claims and Remittance | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1783 | Plant - Insert | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1254 | IT | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1419 | Composition | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1557 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1100 | Claims and Remittance | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1486 | Sales | Remote | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1321 | Composition | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1872 | Plant - Insert | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1440 | Sales | Remote | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1487 | Sales | Remote | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1746 | Plant - Insert | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1108 | Claims and Remittance | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1863 | Plant - Insert | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1127 | Client Services | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1627 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P2090 | Maintenance | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1560 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1555 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1268 | IT | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1384 | Composition | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1856 | Plant - Insert | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1506 | HR and Admin | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1757 | Plant - Insert | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1568 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1705 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P2023 | Plant - Mail | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1012 | Finance | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1784 | Plant - Insert | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1969 | Plant - Mail | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1790 | Plant - Insert | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1432 | Sales | Remote | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1630 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1664 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1993 | Plant - Mail | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1611 | Plant - Print | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1345 | Composition | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1526 | HR and Admin | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1024 | Finance | Haywood | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1448 | Sales | Remote | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P2085 | Maintenance | White Horse | Delivered | 2026-04-14 14:00 |   |   |
| PS-26-04 | P1085 | Claims and Remittance | Haywood | Delivered | 2026-04-14 14:00 |   |   |

… (2,936 more rows in the original file)

## 09\_joiners\_leavers\_Q3\_2026.xlsx

[Open the file](inputs/09_joiners_leavers_Q3_2026.xlsx) · Excel workbook, 19 KB

**Sheet: HR\_separations**

| HRIS report, separations 1 Jul - 30 Sep 2026. Times Eastern. |   |   |   |   |   |
|---|---|---|---|---|---|
| employee\_id | department | site | last\_shift\_end\_et | entered\_in\_hris\_et | reason |
| E7658 | Sales | Remote | 2026-07-01 15:00 | 2026-07-06 11:33 | Resignation |
| E3051 | Plant - Print | White Horse Rd | 2026-07-02 23:00 | 2026-06-29 16:36 | Retirement |
| E8582 | Finance | Haywood Rd | 2026-07-03 17:00 | 2026-06-26 11:35 | Resignation |
| E7848 | Finance | Haywood Rd | 2026-07-09 17:00 | 2026-07-02 13:18 | Involuntary |
| E8315 | Plant - Insert | White Horse Rd | 2026-07-10 15:00 | 2026-07-03 14:14 | Retirement |
| E3445 | Composition | Haywood Rd | 2026-07-13 15:30 | 2026-07-10 14:57 | Involuntary |
| E5002 | HR and Admin | Haywood Rd | 2026-07-15 17:00 | 2026-07-10 12:32 | Resignation |
| E6100 | Client Services | Haywood Rd | 2026-07-16 15:30 | 2026-07-20 14:36 | Resignation |
| E4051 | HR and Admin | Haywood Rd | 2026-07-21 17:00 | 2026-07-13 14:47 | Resignation |
| E8989 | Plant - Mail | White Horse Rd | 2026-07-22 15:30 | 2026-07-27 10:19 | Resignation |
| E6127 | HR and Admin | Haywood Rd | 2026-07-24 17:00 | 2026-07-17 08:50 | Resignation |
| E5462 | Client Services | Haywood Rd | 2026-07-27 15:00 | 2026-07-22 11:36 | Involuntary |
| E8653 | Plant - Print | White Horse Rd | 2026-07-28 23:00 | 2026-07-27 14:53 | Resignation |
| E2371 | Sales | Remote | 2026-07-29 17:00 | 2026-07-23 08:37 | Resignation |
| E6362 | Plant - Insert | White Horse Rd | 2026-07-30 23:00 | 2026-07-27 14:07 | Resignation |
| E4004 | Composition | Haywood Rd | 2026-07-31 17:00 | 2026-07-27 16:16 | Resignation |
| E3031 | Composition | Haywood Rd | 2026-08-03 15:00 | 2026-08-10 11:35 | Resignation |
| E2421 | Plant - Insert | White Horse Rd | 2026-08-04 23:30 | 2026-07-31 15:45 | Resignation |
| E5355 | Plant - Insert | White Horse Rd | 2026-08-05 23:00 | 2026-08-04 15:20 | Resignation |
| E2144 | Composition | Haywood Rd | 2026-08-07 17:00 | 2026-07-31 15:04 | Involuntary |
| E3209 | Plant - Print | White Horse Rd | 2026-08-10 23:30 | 2026-08-05 09:08 | Resignation |
| E3159 | IT | Haywood Rd | 2026-08-13 17:00 | 2026-08-10 09:13 | Involuntary |
| E6375 | Composition | Haywood Rd | 2026-08-14 17:00 | 2026-08-17 15:46 | Resignation |
| E6724 | Sales | Remote | 2026-08-18 15:00 | 2026-08-14 11:23 | Resignation |
| E5867 | Plant - Insert | White Horse Rd | 2026-08-24 15:00 | 2026-08-27 16:16 | Resignation |
| E8874 | Plant - Print | White Horse Rd | 2026-08-25 23:30 | 2026-08-18 14:45 | Retirement |
| E5692 | Finance | Haywood Rd | 2026-08-26 17:30 | 2026-08-19 16:45 | Resignation |
| E3224 | Plant - Insert | White Horse Rd | 2026-08-27 15:00 | 2026-08-21 14:06 | Resignation |
| E7715 | Plant - Mail | White Horse Rd | 2026-08-28 15:00 | 2026-08-24 15:11 | Resignation |
| E8575 | HR and Admin | Haywood Rd | 2026-09-01 17:30 | 2026-08-27 16:29 | Retirement |
| E3037 | Client Services | Haywood Rd | 2026-09-03 17:00 | 2026-08-28 10:43 | Retirement |
| E2956 | Plant - Print | White Horse Rd | 2026-09-04 15:30 | 2026-08-28 12:26 | Resignation |
| E4995 | Client Services | Haywood Rd | 2026-09-07 16:00 | 2026-09-03 13:30 | Resignation |
| E3133 | Finance | Haywood Rd | 2026-09-08 17:30 | 2026-09-07 09:34 | Resignation |
| E8572 | Plant - Mail | White Horse Rd | 2026-09-11 15:30 | 2026-09-04 13:24 | Involuntary |
| E8672 | Plant - Insert | White Horse Rd | 2026-09-14 15:00 | 2026-09-11 10:59 | Resignation |
| E7559 | Client Services | Haywood Rd | 2026-09-15 17:00 | 2026-09-11 08:49 | Resignation |
| E5555 | Plant - Mail | White Horse Rd | 2026-09-17 23:30 | 2026-09-11 12:05 | Resignation |
| E5363 | Plant - Insert | White Horse Rd | 2026-09-18 23:30 | 2026-09-15 10:18 | Resignation |
| E5263 | Client Services | Haywood Rd | 2026-09-22 17:00 | 2026-09-18 08:57 | Resignation |
| E8193 | HR and Admin | Haywood Rd | 2026-09-23 17:00 | 2026-09-16 08:22 | Involuntary |
| E7973 | Composition | Haywood Rd | 2026-09-24 17:30 | 2026-09-23 11:09 | Resignation |
| E4696 | Finance | Haywood Rd | 2026-09-25 17:00 | 2026-09-18 15:19 | Resignation |
| E3344 | Composition | Haywood Rd | 2026-09-28 17:30 | 2026-09-25 12:10 | Involuntary |

**Sheet: HR\_hires**

| HRIS report, hires 1 Jul - 30 Sep 2026. |   |   |   |   |
|---|---|---|---|---|
| employee\_id | hire\_date | department | site | former\_agency\_id |
| E3693 | 2026-07-03 | Plant - Mail | Haywood Rd |   |
| E5032 | 2026-07-09 | Plant - Insert | White Horse Rd | T7765 |
| E5923 | 2026-07-24 | HR and Admin | Haywood Rd |   |
| E3926 | 2026-07-30 | Composition | Haywood Rd |   |
| E3735 | 2026-08-04 | Plant - Insert | White Horse Rd |   |
| E8360 | 2026-08-06 | HR and Admin | Haywood Rd |   |
| E2411 | 2026-08-14 | Finance | White Horse Rd |   |
| E5874 | 2026-08-18 | Client Services | Haywood Rd |   |
| E4622 | 2026-08-19 | Plant - Insert | Haywood Rd |   |
| E3715 | 2026-08-23 | Plant - Insert | White Horse Rd | T8631 |
| E5372 | 2026-09-02 | Plant - Print | Haywood Rd |   |
| E5053 | 2026-09-03 | Composition | White Horse Rd |   |
| E5006 | 2026-09-09 | Plant - Print | White Horse Rd | T5561 |
| E3860 | 2026-09-10 | Client Services | White Horse Rd |   |
| E6205 | 2026-09-11 | Finance | White Horse Rd |   |
| E8354 | 2026-09-17 | Plant - Insert | White Horse Rd |   |
| E8715 | 2026-09-21 | Sales | Haywood Rd |   |
| E8352 | 2026-09-27 | Plant - Print | White Horse Rd | T6730 |

**Sheet: Agency\_roster**

| Combined agency roster, assignments ended in quarter and current rows for the same workers. Times Eastern. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| worker\_id | agency | department | site | assignment\_start | last\_shift\_end\_et | status |
| T4397 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-03-24 | 2026-07-01 15:00 | Client request |
| T5378 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-04-24 | 2026-07-07 15:00 | Client request |
| T7765 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-05-10 | 2026-07-07 23:00 | Assignment complete |
| T3979 | Foothills Staffing | Plant - Insert | White Horse Rd | 2026-02-18 | 2026-07-08 07:00 | Did not return |
| T8742 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-06-02 | 2026-07-08 23:00 | Assignment complete |
| T4219 | Foothills Staffing | Plant - Insert | White Horse Rd | 2026-03-03 | 2026-07-09 07:00 | Assignment complete |
| T8938 | Foothills Staffing | Plant - Print | White Horse Rd | 2026-06-19 | 2026-07-09 07:00 | Assignment complete |
| T6956 | Foothills Staffing | Client Services | Haywood Rd | 2026-02-07 | 2026-07-09 15:00 | Assignment complete |
| T8930 | Foothills Staffing | Plant - Insert | White Horse Rd | 2026-02-10 | 2026-07-10 15:00 | Assignment complete |
| T2085 | Foothills Staffing | Plant - Insert | White Horse Rd | 2026-04-05 | 2026-07-14 15:00 | Assignment complete |
| T5987 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-03-02 | 2026-07-15 15:00 | Did not return |
| T6990 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-06-25 | 2026-07-15 15:00 | Assignment complete |
| T5377 | Saluda Workforce Partners | Plant - Mail | White Horse Rd | 2026-05-07 | 2026-07-17 23:00 | Did not return |
| T6294 | Foothills Staffing | Plant - Insert | White Horse Rd | 2026-06-01 | 2026-07-18 23:00 | Client request |
| T4770 | Saluda Workforce Partners | Plant - Print | White Horse Rd | 2026-02-24 | 2026-07-20 15:00 | Did not return |
| T5856 | Saluda Workforce Partners | Plant - Print | White Horse Rd | 2026-03-10 | 2026-07-25 23:00 | Assignment complete |
| T8745 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-06-07 | 2026-07-26 15:00 | Client request |
| T2026 | Saluda Workforce Partners | Plant - Print | White Horse Rd | 2026-07-07 | 2026-07-27 23:00 | Did not return |
| T7309 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-07-06 | 2026-07-29 07:00 | Assignment complete |
| T8241 | Saluda Workforce Partners | Client Services | Haywood Rd | 2026-03-18 | 2026-07-29 07:00 | Assignment complete |
| T6751 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-04-14 | 2026-07-29 15:00 | Assignment complete |
| T3550 | Saluda Workforce Partners | Plant - Mail | White Horse Rd | 2026-06-05 | 2026-07-31 07:00 | Assignment complete |
| T4184 | Saluda Workforce Partners | Plant - Mail | White Horse Rd | 2026-06-02 | 2026-07-31 15:00 | Assignment complete |
| T2144 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-04-18 | 2026-08-02 15:00 | Assignment complete |
| T2940 | Foothills Staffing | Plant - Insert | White Horse Rd | 2026-03-14 | 2026-08-02 15:00 | Did not return |
| T4281 | Foothills Staffing | Plant - Print | White Horse Rd | 2026-06-07 | 2026-08-03 07:00 | Client request |
| T7592 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-05-31 | 2026-08-03 07:00 | Did not return |
| T2636 | Saluda Workforce Partners | Plant - Mail | White Horse Rd | 2026-05-27 | 2026-08-05 23:00 | Assignment complete |
| T4458 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-05-29 | 2026-08-06 07:00 | Assignment complete |
| T2991 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-05-05 | 2026-08-09 15:00 | Assignment complete |
| T4398 | Saluda Workforce Partners | Plant - Mail | White Horse Rd | 2026-04-26 | 2026-08-15 07:00 | Did not return |
| T2968 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-05-30 | 2026-08-18 15:00 | Client request |
| T3200 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-05-14 | 2026-08-21 15:00 | Did not return |
| T8631 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-07-26 | 2026-08-21 23:00 | Assignment complete |
| T4470 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-06-02 | 2026-08-22 07:00 | Client request |
| T4347 | Foothills Staffing | Plant - Insert | White Horse Rd | 2026-06-07 | 2026-08-24 15:00 | Assignment complete |
| T6263 | Foothills Staffing | Client Services | Haywood Rd | 2026-04-06 | 2026-08-25 23:00 | Assignment complete |
| T3509 | Foothills Staffing | Plant - Insert | White Horse Rd | 2026-06-22 | 2026-08-27 15:00 | Client request |
| T2812 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-05-21 | 2026-08-31 15:00 | Assignment complete |
| T6547 | Foothills Staffing | Plant - Insert | White Horse Rd | 2026-06-07 | 2026-08-31 15:00 | Assignment complete |
| T4752 | Foothills Staffing | Plant - Print | White Horse Rd | 2026-07-27 | 2026-09-01 15:00 | Did not return |
| T3109 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-08-06 | 2026-09-05 15:00 | Assignment complete |
| T5879 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-06-06 | 2026-09-05 15:00 | Assignment complete |
| T6499 | Foothills Staffing | Plant - Print | White Horse Rd | 2026-04-24 | 2026-09-05 23:00 | Client request |
| T6631 | Foothills Staffing | Client Services | Haywood Rd | 2026-04-16 | 2026-09-06 07:00 | Client request |
| T5561 | Foothills Staffing | Plant - Print | White Horse Rd | 2026-06-12 | 2026-09-07 07:00 | Assignment complete |
| T6605 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-08-18 | 2026-09-07 07:00 | Assignment complete |
| T6813 | Foothills Staffing | Plant - Insert | White Horse Rd | 2026-08-10 | 2026-09-08 23:00 | Assignment complete |
| T8650 | Foothills Staffing | Plant - Mail | White Horse Rd | 2026-05-28 | 2026-09-10 15:00 | Client request |
| T8707 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-04-09 | 2026-09-11 15:00 | Client request |
| T4787 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-04-14 | 2026-09-13 15:00 | Assignment complete |
| T7941 | Saluda Workforce Partners | Plant - Insert | White Horse Rd | 2026-07-28 | 2026-09-16 15:00 | Client request |
| T8506 | Saluda Workforce Partners | Plant - Mail | White Horse Rd | 2026-07-04 | 2026-09-16 15:00 | Client request |
| T7793 | Saluda Workforce Partners | Client Services | Haywood Rd | 2026-08-23 | 2026-09-17 15:00 | Assignment complete |
| T5577 | Foothills Staffing | Plant - Print | White Horse Rd | 2026-06-12 | 2026-09-22 07:00 | Client request |
| T6053 | Saluda Workforce Partners | Plant - Mail | White Horse Rd | 2026-09-03 | 2026-09-23 15:00 | Assignment complete |
| T2729 | Saluda Workforce Partners | Client Services | Haywood Rd | 2026-05-09 | 2026-09-24 15:00 | Assignment complete |
| T6730 | Foothills Staffing | Plant - Print | White Horse Rd | 2026-08-27 | 2026-09-26 15:00 | Assignment complete |

… (3 more rows in the original file)

**Sheet: Directory\_accounts**

| Directory extract 2026-10-01 07:30 ET for IDs on the other sheets. Times UTC. |   |   |   |   |   |
|---|---|---|---|---|---|
| account | person\_id | account\_type | state | disabled\_utc | last\_sign\_in\_utc |
| u50474 | E2144 | Standard | Disabled | 2026-08-08 01:55 | 2026-08-07 06:59 |
| u79748 | E2371 | Standard | Disabled | 2026-07-29 21:49 | 2026-07-29 15:00 |
| u64876 | E2421 | Standard | Disabled | 2026-08-05 04:41 | 2026-08-04 03:46 |
| u76487 | E2956 | Standard | Disabled | 2026-09-04 22:08 | 2026-09-04 08:44 |
| u65051 | E3031 | Standard | Disabled | 2026-08-10 20:27 | 2026-08-02 17:06 |
| u67307 | E3037 | Standard | Disabled | 2026-09-04 00:34 | 2026-09-02 20:38 |
| u75474 | E3051 | Standard | Disabled | 2026-07-03 03:22 | 2026-07-02 03:19 |
| u73705 | E3133 | Standard | Disabled | 2026-09-08 23:02 | 2026-09-08 16:35 |
| u53749 | E3159 | Standard | Disabled | 2026-08-14 05:03 | 2026-08-13 14:25 |
| adm-u53749 | E3159 | Administrator | Disabled | 2026-09-01 23:00 | 2026-08-11 20:00 |
| u56297 | E3209 | Standard | Disabled | 2026-08-11 07:33 | 2026-08-11 01:32 |
| u70246 | E3224 | Standard | Disabled | 2026-08-27 23:43 | 2026-08-27 12:53 |
| u66799 | E3344 | Standard | Disabled | 2026-09-29 18:55 | 2026-09-28 19:45 |
| u51855 | E3445 | Standard | Disabled | 2026-07-13 22:24 | 2026-07-13 16:31 |
| u79553 | E4004 | Standard | Disabled | 2026-08-01 02:37 | 2026-07-31 03:36 |
| u62642 | E4051 | Standard | Disabled | 2026-07-22 05:00 | 2026-07-21 15:18 |
| u50914 | E4696 | Standard | Disabled | 2026-09-26 02:53 | 2026-09-24 22:49 |
| u42492 | E4995 | Standard | Disabled | 2026-09-08 03:17 | 2026-09-07 10:24 |
| u52957 | E5002 | Standard | Disabled | 2026-07-16 01:16 | 2026-07-14 22:40 |
| u41791 | E5263 | Standard | Disabled | 2026-09-22 22:23 | 2026-09-22 17:51 |
| u68986 | E5355 | Standard | Disabled | 2026-08-08 08:24 | 2026-08-05 13:33 |
| u54126 | E5363 | Standard | Disabled | 2026-09-19 11:13 | 2026-09-18 08:53 |
| u67669 | E5462 | Standard | Disabled | 2026-07-28 01:04 | 2026-07-27 08:40 |
| u64788 | E5555 | Standard | Disabled | 2026-09-18 09:21 | 2026-09-17 06:17 |
| u49310 | E5692 | Standard | Disabled | 2026-08-26 22:38 | 2026-08-25 21:00 |
| u48651 | E5867 | Standard | Disabled | 2026-08-27 22:47 | 2026-08-24 08:06 |
| u70724 | E6100 | Standard | Disabled | 2026-07-21 00:18 | 2026-07-16 04:56 |
| u51828 | E6127 | Standard | Disabled | 2026-07-25 19:47 | 2026-07-23 20:58 |
| u73799 | E6362 | Standard | Disabled | 2026-07-31 04:29 | 2026-07-30 17:14 |
| u63325 | E6375 | Standard | Disabled | 2026-08-17 22:27 | 2026-08-13 15:22 |
| u79385 | E6724 | Standard | Disabled | 2026-08-19 00:31 | 2026-08-17 14:44 |
| u66809 | E7559 | Standard | Disabled | 2026-09-16 00:35 | 2026-09-15 15:13 |
| u50897 | E7658 | Standard | Disabled | 2026-07-06 22:39 | 2026-07-03 02:12 |
| u43001 | E7715 | Standard | Disabled | 2026-08-29 02:31 | 2026-08-28 00:47 |
| u74914 | E7848 | Standard | Disabled | 2026-07-09 23:34 | 2026-07-09 07:36 |
| u61681 | E7973 | Standard | Disabled | 2026-09-25 03:35 | 2026-09-24 10:52 |
| u56701 | E8193 | Standard | Disabled | 2026-09-23 23:25 | 2026-09-23 09:14 |
| u44322 | E8315 | Standard | Disabled | 2026-07-11 01:34 | 2026-07-09 13:07 |
| u51048 | E8572 | Standard | Disabled | 2026-09-11 20:08 | 2026-09-11 12:31 |
| u57660 | E8575 | Standard | Disabled | 2026-09-02 05:45 | 2026-08-31 20:31 |
| u42496 | E8582 | Standard | Disabled | 2026-07-04 03:10 | 2026-07-03 09:48 |
| u42965 | E8653 | Standard | Disabled | 2026-07-29 07:32 | 2026-07-28 23:37 |
| u42465 | E8672 | Standard | Disabled | 2026-09-15 17:33 | 2026-09-14 04:55 |
| u78252 | E8874 | Standard | Disabled | 2026-08-27 00:25 | 2026-08-25 20:22 |
| u64560 | E8989 | Standard | Disabled | 2026-07-27 15:30 | 2026-07-22 03:00 |
| u76401 | T2026 | Standard | Enabled |   | 2026-07-27 22:40 |
| u60602 | T2085 | Standard | Enabled |   | 2026-07-14 17:01 |
| u45199 | T2144 | Standard | Disabled | 2026-08-03 12:34 | 2026-08-02 13:03 |
| u42229 | T2636 | Standard | Disabled | 2026-08-06 10:31 | 2026-08-05 21:36 |
| u53578 | T2729 | Standard | Enabled |   | 2026-09-24 13:26 |
| u49951 | T2812 | Standard | Disabled | 2026-08-31 21:33 | 2026-08-31 12:41 |
| u53866 | T2940 | Standard | Disabled | 2026-08-13 01:47 | 2026-08-02 18:17 |
| u71441 | T2968 | Standard | Disabled | 2026-09-19 12:07 | 2026-08-18 18:16 |
| u42532 | T2991 | Standard | Disabled | 2026-08-09 22:16 | 2026-08-09 13:33 |
| u52910 | T3109 | Standard | Disabled | 2026-09-06 10:27 | 2026-09-05 18:13 |
| u60171 | T3200 | Standard | Disabled | 2026-09-07 15:17 | 2026-08-24 00:11 |
| u74262 | T3509 | Standard | Disabled | 2026-09-12 08:46 | 2026-08-27 13:12 |
| u74565 | T3550 | Standard | Disabled | 2026-07-31 20:51 | 2026-07-31 07:34 |

… (45 more rows in the original file)

**Sheet: Leaver\_tickets**

| Service desk, request type "Leaver". Times Eastern. |   |   |   |   |
|---|---|---|---|---|
| ticket | person\_id | released\_et | closed\_et | state |
| REQ-61232 | E7658 | 2026-07-06 11:44 | 2026-07-06 18:41 | Closed |
| REQ-61279 | E3051 | 2026-07-02 23:00 | 2026-07-02 23:24 | Closed |
| REQ-61334 | E8582 | 2026-07-03 17:00 | 2026-07-03 23:14 | Closed |
| REQ-61346 | E7848 | 2026-07-09 17:00 | 2026-07-09 19:38 | Closed |
| REQ-61364 | E8315 | 2026-07-10 15:00 | 2026-07-10 21:38 | Closed |
| REQ-61387 | E3445 | 2026-07-13 15:30 | 2026-07-13 18:28 | Closed |
| REQ-61399 | E5002 | 2026-07-15 17:00 | 2026-07-15 21:18 | Closed |
| REQ-61452 | E6100 | 2026-07-20 14:42 | 2026-07-20 20:20 | Closed |
| REQ-61475 | E4051 | 2026-07-21 17:00 | 2026-07-22 01:01 | Closed |
| REQ-61496 | E8989 | 2026-07-27 10:39 | 2026-07-27 11:35 | Closed |
| REQ-61516 | E6127 | 2026-07-24 17:00 | 2026-07-25 15:49 | Closed |
| REQ-61566 | E5462 | 2026-07-27 15:00 | 2026-07-27 21:05 | Closed |
| REQ-61587 | E8653 | 2026-07-28 23:00 | 2026-07-29 03:36 | Closed |
| REQ-61638 | E2371 | 2026-07-29 17:00 | 2026-07-29 17:50 | Closed |
| REQ-61669 | E6362 | 2026-07-30 23:00 | 2026-07-31 00:33 | Closed |
| REQ-61696 | E4004 | 2026-07-31 17:00 | 2026-07-31 22:41 | Closed |
| REQ-61750 | E3031 | 2026-08-10 11:41 | 2026-08-10 16:31 | Closed |
| REQ-61800 | E2421 | 2026-08-04 23:30 | 2026-08-05 00:46 | Closed |
| REQ-61853 | E5355 | 2026-08-05 23:00 | 2026-08-08 04:25 | Closed |
| REQ-61870 | E2144 | 2026-08-07 17:00 | 2026-08-07 21:58 | Closed |
| REQ-61887 | E3209 | 2026-08-10 23:30 | 2026-08-11 03:37 | Closed |
| REQ-61933 | E3159 | 2026-08-13 17:00 | 2026-08-14 01:06 | Closed |
| REQ-61967 | E6375 | 2026-08-17 15:51 | 2026-08-17 18:31 | Closed |
| REQ-62006 | E6724 | 2026-08-18 15:00 | 2026-08-18 20:36 | Closed |
| REQ-62037 | E5867 | 2026-08-27 16:23 | 2026-08-27 18:50 | Closed |
| REQ-62050 | E8874 | 2026-08-25 23:30 | 2026-08-26 20:29 | Closed |
| REQ-62070 | E5692 | 2026-08-26 17:30 | 2026-08-26 18:42 | Closed |
| REQ-62121 | E3224 | 2026-08-27 15:00 | 2026-08-27 19:45 | Closed |
| REQ-62167 | E7715 | 2026-08-28 15:00 | 2026-08-28 22:36 | Closed |
| REQ-62193 | E8575 | 2026-09-01 17:30 | 2026-09-02 01:48 | Closed |
| REQ-62233 | E3037 | 2026-09-03 17:00 | 2026-09-03 20:37 | Closed |
| REQ-62245 | E2956 | 2026-09-04 15:30 | 2026-09-04 18:13 | Closed |
| REQ-62275 | E4995 | 2026-09-07 16:00 | 2026-09-07 23:22 | Closed |
| REQ-62331 | E3133 | 2026-09-08 17:30 | 2026-09-08 19:04 | Closed |
| REQ-62361 | E8572 | 2026-09-11 15:30 | 2026-09-11 16:13 | Closed |
| REQ-62384 | E8672 | 2026-09-14 15:00 | 2026-09-15 13:34 | Closed |
| REQ-62421 | E7559 | 2026-09-15 17:00 | 2026-09-15 20:36 | Closed |
| REQ-62455 | E5555 | 2026-09-17 23:30 | 2026-09-18 05:22 | Closed |
| REQ-62514 | E5363 | 2026-09-18 23:30 | 2026-09-19 07:14 | Closed |
| REQ-62572 | E5263 | 2026-09-22 17:00 | 2026-09-22 18:27 | Closed |
| REQ-62595 | E8193 | 2026-09-23 17:00 | 2026-09-23 19:27 | Closed |
| REQ-62615 | E7973 | 2026-09-24 17:30 | 2026-09-24 23:37 | Closed |
| REQ-62642 | E4696 | 2026-09-25 17:00 | 2026-09-25 22:58 | Closed |
| REQ-62673 | E3344 | 2026-09-28 17:30 | 2026-09-29 14:59 | Closed |

## 10\_backup\_and\_restore\_Q3\_2026.xlsx

[Open the file](inputs/10_backup_and_restore_Q3_2026.xlsx) · Excel workbook, 135 KB

**Sheet: Protected\_systems**

| Recovery objectives approved by business owners, March 2026. Protected size as at 1 July 2026. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| system | service | site | tier | rto\_hours | rpo\_hours | protected\_gb | other\_copy |
| WHRSQL01 | Composition and job-tracking database | White Horse Rd | 1 | 8 | 24 | 6420 | None |
| WHRIMG01 | Statement image archive (client re-print) | White Horse Rd | 1 | 24 | 24 | 11300 | Replica at Haywood Rd, 15 min |
| HAYERP01 | ERP and billing | Haywood Rd | 1 | 8 | 24 | 910 | None |
| HAYDC01 | Directory services | Haywood Rd | 1 | 4 | 24 | 64 | Multi-master |
| HAYSFTP1 | Client file intake | Haywood Rd | 1 | 8 | 24 | 780 | None |
| HAYSQL01 | Reporting database | Haywood Rd | 2 | 24 | 24 | 1450 | None |
| HAYSQL02 | Finance reporting | Haywood Rd | 2 | 24 | 24 | 620 | None |
| WHRMES01 | Plant scheduling | White Horse Rd | 2 | 24 | 24 | 540 | None |
| WHRCMP01 | Composition server 1 | White Horse Rd | 2 | 24 | 24 | 330 | None |
| WHRCMP02 | Composition server 2 | White Horse Rd | 2 | 24 | 24 | 335 | None |
| WHRSPL01 | Print spool 1 | White Horse Rd | 2 | 24 | 24 | 410 | None |
| WHRSPL02 | Print spool 2 | White Horse Rd | 2 | 24 | 24 | 405 | None |
| HAYFS01 | Department shares | Haywood Rd | 2 | 24 | 24 | 3900 | None |
| HAYFS02 | Finance shares | Haywood Rd | 2 | 24 | 24 | 1250 | None |
| WHRFS01 | Plant shares | White Horse Rd | 2 | 24 | 24 | 1720 | None |
| HAYEXA01 | Mail relay | Haywood Rd | 2 | 24 | 24 | 95 | None |
| HAYPKI01 | Certificate services | Haywood Rd | 2 | 24 | 24 | 70 | None |
| HAYWEB01 | Client portal front end | Haywood Rd | 2 | 24 | 24 | 110 | None |
| HAYWEB02 | Client portal front end | Haywood Rd | 2 | 24 | 24 | 112 | None |
| HAYAPP01 | Client portal application | Haywood Rd | 2 | 24 | 24 | 240 | None |
| HAYSFTP2 | Client file intake (standby) | Haywood Rd | 2 | 24 | 24 | 775 | None |
| WHRDC01 | Directory services | White Horse Rd | 2 | 24 | 24 | 66 | Multi-master |
| WHRDC02 | Directory services | White Horse Rd | 2 | 24 | 24 | 65 | Multi-master |
| HAYAPP02 | Intranet | Haywood Rd | 3 | 72 | 48 | 180 | None |
| HAYAPP03 | Document control | Haywood Rd | 3 | 72 | 48 | 210 | None |
| HAYWSUS1 | Update server | Haywood Rd | 3 | 72 | 48 | 890 | None |
| HAYPRT01 | Print server | Haywood Rd | 3 | 72 | 48 | 85 | None |
| WHRPRT01 | Print server | White Horse Rd | 3 | 72 | 48 | 88 | None |
| HAYGIT01 | Source control | Haywood Rd | 3 | 72 | 48 | 260 | None |
| HAYMON01 | Monitoring | Haywood Rd | 3 | 72 | 48 | 190 | None |
| HAYLOG01 | Log relay | Haywood Rd | 3 | 72 | 48 | 420 | None |
| HAYMGT01 | Management host | Haywood Rd | 3 | 72 | 48 | 120 | None |
| HAYRDG01 | Remote desktop gateway | Haywood Rd | 3 | 72 | 48 | 90 | None |
| HAYPRX01 | Proxy | Haywood Rd | 3 | 72 | 48 | 75 | None |

**Sheet: Job\_log**

| Backup server HAYBKP01, nightly jobs 1 Jul - 30 Sep 2026. Times Eastern. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| job\_id | system | started | ended | type | data\_read\_gb | result | message |
| 204119 | WHRSQL01 | 2026-07-01 19:02 | 2026-07-01 19:20 | Incremental | 198.9 | Success |   |
| 204120 | WHRIMG01 | 2026-07-01 19:13 | 2026-07-01 19:52 | Incremental | 427.8 | Success |   |
| 204121 | HAYERP01 | 2026-07-01 19:18 | 2026-07-01 19:23 | Incremental | 26.9 | Success |   |
| 204122 | HAYDC01 | 2026-07-01 19:30 | 2026-07-01 19:34 | Incremental | 1.6 | Success |   |
| 204123 | HAYSFTP1 | 2026-07-01 19:38 | 2026-07-01 19:43 | Incremental | 25.1 | Success |   |
| 204124 | HAYSQL01 | 2026-07-01 19:46 | 2026-07-01 19:52 | Incremental | 31.9 | Success |   |
| 204125 | HAYSQL02 | 2026-07-01 19:57 | 2026-07-01 20:01 | Incremental | 24.6 | Success |   |
| 204126 | WHRMES01 | 2026-07-01 20:08 | 2026-07-01 20:13 | Incremental | 17.8 | Success |   |
| 204127 | WHRCMP01 | 2026-07-01 20:16 | 2026-07-01 20:21 | Incremental | 9.3 | Success |   |
| 204128 | WHRCMP02 | 2026-07-01 20:26 | 2026-07-01 20:30 | Incremental | 10.3 | Success |   |
| 204129 | WHRSPL01 | 2026-07-01 20:30 | 2026-07-01 20:35 | Incremental | 10.7 | Success |   |
| 204130 | WHRSPL02 | 2026-07-01 20:42 | 2026-07-01 20:47 | Incremental | 11.5 | Success |   |
| 204131 | HAYFS01 | 2026-07-01 20:49 | 2026-07-01 21:01 | Incremental | 92.2 | Success |   |
| 204132 | HAYFS02 | 2026-07-01 20:58 | 2026-07-01 21:06 | Incremental | 50.9 | Success |   |
| 204133 | WHRFS01 | 2026-07-01 21:06 | 2026-07-01 21:16 | Incremental | 54.6 | Success |   |
| 204134 | HAYEXA01 | 2026-07-01 21:17 | 2026-07-01 21:21 | Incremental | 3.3 | Success |   |
| 204135 | HAYPKI01 | 2026-07-01 21:28 | 2026-07-01 21:32 | Incremental | 2.2 | Success |   |
| 204136 | HAYWEB01 | 2026-07-01 21:38 | 2026-07-01 21:41 | Incremental | 2 | Success |   |
| 204137 | HAYWEB02 | 2026-07-01 21:42 | 2026-07-01 21:47 | Incremental | 3.8 | Success |   |
| 204138 | HAYAPP01 | 2026-07-01 21:56 | 2026-07-01 21:59 | Incremental | 8.4 | Success |   |
| 204139 | HAYSFTP2 | 2026-07-01 22:05 | 2026-07-01 22:11 | Incremental | 16.5 | Success |   |
| 204140 | WHRDC01 | 2026-07-01 22:14 | 2026-07-01 22:17 | Incremental | 1.5 | Success |   |
| 204141 | WHRDC02 | 2026-07-01 22:22 | 2026-07-01 22:27 | Incremental | 2 | Success |   |
| 204142 | HAYAPP02 | 2026-07-01 22:28 | 2026-07-01 22:34 | Incremental | 5 | Success |   |
| 204143 | HAYAPP03 | 2026-07-01 22:41 | 2026-07-01 22:46 | Incremental | 7 | Success |   |
| 204144 | HAYWSUS1 | 2026-07-01 22:50 | 2026-07-01 22:56 | Incremental | 33.3 | Success |   |
| 204145 | HAYPRT01 | 2026-07-01 22:58 | 2026-07-01 23:02 | Incremental | 3.2 | Success with warnings | 2 temporary files in use skipped (C:\\Windows\\Temp) |
| 204146 | WHRPRT01 | 2026-07-01 23:05 | 2026-07-01 23:10 | Incremental | 2.8 | Success |   |
| 204147 | HAYGIT01 | 2026-07-01 23:14 | 2026-07-01 23:20 | Incremental | 10.5 | Success |   |
| 204148 | HAYMON01 | 2026-07-01 23:23 | 2026-07-01 23:27 | Incremental | 5.1 | Success |   |
| 204149 | HAYLOG01 | 2026-07-01 23:32 | 2026-07-01 23:38 | Incremental | 16.1 | Success |   |
| 204150 | HAYMGT01 | 2026-07-01 23:41 | 2026-07-01 23:44 | Incremental | 3.4 | Success |   |
| 204151 | HAYRDG01 | 2026-07-01 23:48 | 2026-07-01 23:53 | Incremental | 2.2 | Success |   |
| 204152 | HAYPRX01 | 2026-07-01 23:59 | 2026-07-02 00:03 | Incremental | 1.8 | Success |   |
| 204153 | WHRSQL01 | 2026-07-02 19:02 | 2026-07-02 19:17 | Incremental | 140.6 | Success |   |
| 204154 | WHRIMG01 | 2026-07-02 19:14 | 2026-07-02 19:54 | Incremental | 396.7 | Success |   |
| 204155 | HAYERP01 | 2026-07-02 19:22 | 2026-07-02 19:29 | Incremental | 34.1 | Success |   |
| 204156 | HAYDC01 | 2026-07-02 19:31 | 2026-07-02 19:34 | Incremental | 1.7 | Success |   |
| 204157 | HAYSFTP1 | 2026-07-02 19:38 | 2026-07-02 19:45 | Incremental | 29.4 | Success |   |
| 204158 | HAYSQL01 | 2026-07-02 19:48 | 2026-07-02 19:55 | Incremental | 42.8 | Success |   |
| 204159 | HAYSQL02 | 2026-07-02 19:59 | 2026-07-02 20:02 | Incremental | 18.6 | Success |   |
| 204160 | WHRMES01 | 2026-07-02 20:03 | 2026-07-02 20:06 | Incremental | 15.4 | Success |   |
| 204161 | WHRCMP01 | 2026-07-02 20:15 | 2026-07-02 20:20 | Incremental | 9 | Success |   |
| 204162 | WHRCMP02 | 2026-07-02 20:26 | 2026-07-02 20:32 | Incremental | 12.8 | Success |   |
| 204163 | WHRSPL01 | 2026-07-02 20:35 | 2026-07-02 20:39 | Incremental | 11.1 | Success |   |
| 204164 | WHRSPL02 | 2026-07-02 20:44 | 2026-07-02 20:49 | Incremental | 11.1 | Success |   |
| 204165 | HAYFS01 | 2026-07-02 20:49 | 2026-07-02 20:59 | Incremental | 100.4 | Success |   |
| 204166 | HAYFS02 | 2026-07-02 21:02 | 2026-07-02 21:08 | Incremental | 44.7 | Success |   |
| 204167 | WHRFS01 | 2026-07-02 21:09 | 2026-07-02 21:19 | Incremental | 65.8 | Success with warnings | Excluded by policy: pagefile.sys, hiberfil.sys |
| 204168 | HAYEXA01 | 2026-07-02 21:16 | 2026-07-02 21:21 | Incremental | 3.3 | Success |   |
| 204169 | HAYPKI01 | 2026-07-02 21:24 | 2026-07-02 21:27 | Incremental | 2.5 | Success |   |
| 204170 | HAYWEB01 | 2026-07-02 21:35 | 2026-07-02 21:40 | Incremental | 2.2 | Success |   |
| 204171 | HAYWEB02 | 2026-07-02 21:44 | 2026-07-02 21:47 | Incremental | 3.1 | Success |   |
| 204172 | HAYAPP01 | 2026-07-02 21:56 | 2026-07-02 21:59 | Incremental | 8.1 | Success |   |
| 204173 | HAYSFTP2 | 2026-07-02 22:03 | 2026-07-02 22:09 | Incremental | 17.3 | Success |   |
| 204174 | WHRDC01 | 2026-07-02 22:10 | 2026-07-02 22:14 | Incremental | 1.2 | Success |   |
| 204175 | WHRDC02 | 2026-07-02 22:18 | 2026-07-02 22:21 | Incremental | 2.1 | Success |   |
| 204176 | HAYAPP02 | 2026-07-02 22:28 | 2026-07-02 22:32 | Incremental | 6.4 | Success |   |

… (3,070 more rows in the original file)

**Sheet: Restore\_tests**

| Scheduled restore tests, Q3 2026. Times Eastern. All restores from HAYBKP01 repository. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| test\_ref | system | scope | started | ended | restored\_gb | result | performed\_by |
| RT-26-21 | HAYFS02 | Folder set, Finance month-end | 2026-07-09 09:10 | 2026-07-09 10:07 | 212 | Pass | S. Jordan |
| RT-26-22 | HAYAPP03 | Full virtual machine | 2026-07-23 13:00 | 2026-07-23 13:50 | 206 | Pass | S. Jordan |
| RT-26-23 | HAYDC01 | System state, isolated network | 2026-08-06 09:30 | 2026-08-06 09:49 | 61 | Pass | Server team |
| RT-26-24 | WHRPRT01 | Full virtual machine | 2026-08-20 10:15 | 2026-08-20 10:40 | 86 | Pass | Server team |
| RT-26-25 | HAYSQL02 | Full virtual machine, database opened | 2026-08-27 09:00 | 2026-08-27 11:26 | 604 | Pass | S. Jordan |
| RT-26-26 | WHRFS01 | Folder set, job tickets 2026 | 2026-09-10 13:20 | 2026-09-10 14:58 | 388 | Pass | S. Jordan |
| RT-26-27 | HAYGIT01 | Full virtual machine | 2026-09-24 09:05 | 2026-09-24 10:11 | 255 | Pass | Server team |

## 11\_change\_register\_Jul-Sep\_2026.csv

[Open the file](inputs/11_change_register_Jul-Sep_2026.csv) · CSV table, 7 KB

| change\_ref | date | summary | category | site | owner | outcome | closing\_note |
|---|---|---|---|---|---|---|---|
| CHG-4413 | 2026-07-01 | Add two operators to ERP billing approver role | Applications | Haywood Rd | S. Jordan | Completed | Approved by H. Reyes |
| CHG-4416 | 2026-07-02 | Firewall rule: new credit union SFTP source range | Network | Haywood Rd | S. Jordan | Completed |   |
| CHG-4417 | 2026-07-06 | Label printer replacement, Mail dock 2 | Plant systems | White Horse Rd | G. Fisher | Completed |   |
| CHG-4421 | 2026-07-06 | Rotate scanner service account password (svc-vscan) | Security | Haywood Rd | J. Stevens | Completed | Tested on three hosts per OS before close |
| CHG-4423 | 2026-07-07 | Rebuild HAYWEB02 after disk fault | Servers | Haywood Rd | S. Jordan | Completed | Back in pool 9 Jul |
| CHG-4424 | 2026-07-08 | Client portal release 26.7 | Applications | Haywood Rd | S. Jordan | Completed | Approved at weekly CAB |
| CHG-4426 | 2026-07-09 | Replace UPS batteries, plant comms room | Facilities | White Horse Rd | G. Fisher | Completed |   |
| CHG-4427 | 2026-07-10 | Endpoint agent 7.4.18 to early group | Endpoints | Haywood Rd | J. Stevens | Completed | 25 laptops |
| CHG-4430 | 2026-07-13 | Endpoint agent 7.4.18 to all | Endpoints | Both | J. Stevens | Completed |   |
| CHG-4434 | 2026-07-14 | Onboard hospital statement feed, test only | Applications | Haywood Rd | S. Jordan | Completed |   |
| CHG-4436 | 2026-07-16 | Presort software rate table, July | Plant systems | White Horse Rd | G. Fisher | Completed | Vendor on site |
| CHG-4440 | 2026-07-18 | HAYFW01 firmware upgrade, HA pair | Network | Haywood Rd | S. Jordan | Completed | Logging interrupted about 14 h on secondary |
| CHG-4441 | 2026-07-18 | July security updates, workstations | Endpoints | Both | J. Stevens | Completed |   |
| CHG-4443 | 2026-07-20 | Laptop refresh, batch 3 | Endpoints | Haywood Rd | J. Stevens | Completed | 12 devices |
| CHG-4444 | 2026-07-21 | Extend datastore HAY-DS04 by 4 TB | Servers | Haywood Rd | S. Jordan | Completed |   |
| CHG-4446 | 2026-07-22 | Kyocera MFP firmware, first floor | Endpoints | Haywood Rd | J. Stevens | Completed |   |
| CHG-4450 | 2026-07-24 | New VLAN tag on SW-11 for camera stations | Network | White Horse Rd | S. Jordan | Completed |   |
| CHG-4453 | 2026-07-25 | Server maintenance window, July security updates | Servers | Both | S. Jordan | Cancelled | Month-end statement volumes. Roll to August |
| CHG-4455 | 2026-07-28 | Renew TLS certificate, client portal | Servers | Haywood Rd | S. Jordan | Completed | Expires Aug 2027 |
| CHG-4459 | 2026-07-29 | Composition template library, credit union rebrand | Applications | White Horse Rd | G. Fisher | Completed |   |
| CHG-4461 | 2026-07-31 | Disable three unused SFTP client accounts | Applications | Haywood Rd | S. Jordan | Completed | Client confirmation on file |
| CHG-4462 | 2026-08-03 | VPN concentrator firmware | Network | Haywood Rd | S. Jordan | Completed | Out of hours |
| CHG-4464 | 2026-08-04 | Mail gateway: link detonation at delivery, pilot group Finance and Claims and Remittance | Messaging | Cloud | F. Long | Completed | Pilot to 30 Nov, then review |
| CHG-4468 | 2026-08-05 | Client portal release 26.8 | Applications | Haywood Rd | S. Jordan | Completed | Approved at weekly CAB |
| CHG-4470 | 2026-08-06 | Inserter 4 camera recalibration and software patch | Plant systems | White Horse Rd | G. Fisher | Completed | Vendor on site |
| CHG-4472 | 2026-08-10 | ERP patch set 26.2 | Applications | Haywood Rd | S. Jordan | Backed out | Invoice rounding fault in test |
| CHG-4473 | 2026-08-11 | Web proxy category update: block new file-share sites | Security | Both | F. Long | Completed |   |
| CHG-4474 | 2026-08-12 | Replace failed disk, HAYHV02 | Servers | Haywood Rd | S. Jordan | Completed |   |
| CHG-4476 | 2026-08-13 | Group policy SEC-HARDEN-07 (Remote Registry disabled, AutoPlay off, LLMNR off) linked to Servers-HAY, Servers-WHR, Plant-Shared | Directory | Both | S. Jordan | Completed | Baseline items 7.1-7.4 |
| CHG-4478 | 2026-08-14 | Presort software rate table, August | Plant systems | White Horse Rd | G. Fisher | Completed |   |
| CHG-4480 | 2026-08-15 | August security updates, workstations and servers | Endpoints | Both | J. Stevens | Partly completed | Workstations done. Servers: 9 of 36 Windows done, remainder to September |
| CHG-4482 | 2026-08-17 | SIEM tuning: raise threshold on R-1104, suppress known service accounts on R-1121 | Security | Both | F. Long | Completed | Expect about a quarter fewer alerts on these two rules |
| CHG-4485 | 2026-08-18 | Door controller firmware, both lobbies | Facilities | Both | G. Fisher | Completed |   |
| CHG-4488 | 2026-08-19 | Retire WHRWEC01 as event collector; White Horse domain controllers to forward to HAYWEC01 | Servers | White Horse Rd | S. Jordan | Completed | Window 22:30-23:59 UTC. Subscription recreated from default template. Both controllers show connected |
| CHG-4490 | 2026-08-20 | Laptop refresh, batch 4 | Endpoints | White Horse Rd | J. Stevens | Completed | 9 devices |
| CHG-4492 | 2026-08-21 | NAC profile for new handheld scanners | Network | White Horse Rd | S. Jordan | Completed |   |
| CHG-4494 | 2026-08-24 | ERP patch set 26.2, second attempt | Applications | Haywood Rd | S. Jordan | Completed |   |
| CHG-4496 | 2026-08-26 | Firewall rule: presort vendor remote support, time limited | Network | White Horse Rd | S. Jordan | Completed | Expires 30 Sep |
| CHG-4500 | 2026-08-28 | Add mailbox retention label, Claims | Messaging | Cloud | F. Long | Completed |   |
| CHG-4503 | 2026-09-01 | SQL Server cumulative update and service account change, WHRSQL01 | Databases | White Horse Rd | S. Jordan | Completed | Composition team confirmed jobs running 06:10 ET |
| CHG-4504 | 2026-09-02 | Client portal release 26.9 | Applications | Haywood Rd | S. Jordan | Completed | Approved at weekly CAB |
| CHG-4507 | 2026-09-03 | Print spool queue change, Press 7 | Plant systems | White Horse Rd | G. Fisher | Completed |   |
| CHG-4511 | 2026-09-08 | WHRMES01: move scheduling history module to ERP | Applications | White Horse Rd | G. Fisher | Completed | Lower transaction volume expected |
| CHG-4513 | 2026-09-09 | Replace access switch SW-14 | Network | White Horse Rd | S. Jordan | Completed | Out of hours |
| CHG-4515 | 2026-09-10 | SEC-HARDEN-07: unlink from Servers-HAY | Directory | Haywood Rd | S. Jordan | Completed | Asset inventory tool could not read servers. Plant links unchanged pending G. Fisher window |
| CHG-4518 | 2026-09-11 | Presort software rate table, September | Plant systems | White Horse Rd | G. Fisher | Completed |   |
| CHG-4519 | 2026-09-12 | September security updates, workstations | Endpoints | Both | J. Stevens | Completed |   |
| CHG-4522 | 2026-09-14 | Phone system hunt group change, Client Services | Network | Haywood Rd | S. Jordan | Completed |   |
| CHG-4525 | 2026-09-15 | Install inserter controllers INS-16 to INS-18 | Plant systems | White Horse Rd | G. Fisher | Completed | Vendor image, joined to domain |
| CHG-4526 | 2026-09-16 | Kyocera MFP firmware, plant office | Endpoints | White Horse Rd | J. Stevens | Deferred | Waiting for parts |
| CHG-4529 | 2026-09-17 | Onboard hospital statement feed, production | Applications | Haywood Rd | S. Jordan | Completed |   |
| CHG-4530 | 2026-09-19 | Server maintenance window, September security updates | Servers | Haywood Rd | S. Jordan | Partly completed | Overran. Remaining Haywood servers 17 Oct; White Horse after election mail peak |
| CHG-4533 | 2026-09-22 | Laptop refresh, batch 5 | Endpoints | Haywood Rd | J. Stevens | Completed | 10 devices |
| CHG-4536 | 2026-09-23 | Extend datastore WHR-DS02 by 8 TB | Servers | White Horse Rd | S. Jordan | Completed |   |
| CHG-4539 | 2026-09-25 | Composition template library, election mail | Applications | White Horse Rd | G. Fisher | Completed |   |
| CHG-4543 | 2026-09-28 | Generator load test, White Horse | Facilities | White Horse Rd | G. Fisher | Completed | No issues |
| CHG-4546 | 2026-09-30 | Presort software rate table, October | Plant systems | White Horse Rd | G. Fisher | Completed |   |

## 12\_Q3\_2026\_Security\_Controls\_Dashboard.pdf

[Open the file](inputs/12_Q3_2026_Security_Controls_Dashboard.pdf) · PDF, 147 KB

```
--- page 1 of 2 ---
Security Controls Dashboard, Third Quarter 2026
Brushy Creek Statement Services, Inc. | Prepared by F. Long, Security Operations, October 8, 2026 | Circulated to the Risk Committee October 9, 2026
Ref
Indicator
Q3 count
Q1 2026
Q2 2026
Q3 2026
Status
Comment
KPI-01
Endpoint agent coverage
411 / 414
98.4%
98.9%
99.3%
Green
Console figure. Highest since rollout.
KPI-02
Scan coverage
395 / 395
99.2%
100%
100%
Green
All hosts on the target list scanned in September.
KPI-03
Remediation within time limit
1,157 / 1,185
88.7%
91.4%
97.6%
Green
Best quarter to date. 309 Critical and High findings closed at the
August 16 scan after the August update push.
KPI-04
Time to acknowledge (mean,
min)
850 alerts
71
66
65
Green
Playbooks continue to absorb routine alerts.
KPI-05
Log source health
33 / 33
97.0%
100%
100%
Green
No source offline. September directory alerts 57% below the Q2
monthly average following August tuning.
KPI-06
Simulated phishing click rate
157 / 1,105
7.4%
6.0%
14.2%
Red
More than double Q2. August and September both above 18%.
Refresher training under discussion.
KPI-07
Leaver access removal
43 / 44
95.3%
97.5%
97.7%
Green
One ticket late (July to September).
KPI-08
Backup job completion
3,114 / 3,128
99.1%
99.4%
99.6%
Green
14 failed jobs, all re-run the next night.
KPI-09
Restore test success
7 / 7
100%
100%
100%
Green
Seven tests, seven passes.
Eight of nine indicators Green. Thresholds are those in ISP-014 version 3.2. Figures are taken from the tool consoles as they stood on October 1, 2026.

--- page 2 of 2 ---
Four-quarter trend
Dashed line: Green threshold. KPI-05 was introduced in January 2026.
```
