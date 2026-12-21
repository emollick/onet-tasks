# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Henry\_Green\_power\_and\_cameras.eml

[Open the file](inputs/Henry_Green_power_and_cameras.eml) · email, 2 KB

```
From: Henry Green <hgreen@ruralstreetbaking.com>
To: Lawrence Parker <lparker@poguesruntel.com>
Cc: Christina Zhou <czhou@ruralstreetbaking.com>
Date: Tue, 19 May 2026 14:26:11 -0400
Subject: power off on the 30th, plus the fall cameras

Lawrence,

Two things while I have you.

1) AES Indiana confirmed the transformer swap. Building is dark Saturday May 30, 6:00 in the morning to 2:00 in the afternoon, outlet store included (same service). Friday night's last bake is out by 1 am. I will be here from 4 am with my flashlight. First crew is back at 4 pm and the store opens Sunday. The battery boxes in the closets are good for about half an hour so nothing is going to ride through this. I am a boiler guy, not a computer guy, so if somebody could write me down what to shut off in what order and what to turn back on in what order, and how I know each one is happy before I go on to the next, I would appreciate it. One page I can hold in one hand. I will have keys to all three closets and the store. I do not have any logins and I do not want any.

2) Fall cameras. Eight more, budget is approved for September. They are the same ones we have over the dock doors now. I marked the spots P1 to P8 on your floor plan and wheeled off the cable runs, up and down the walls included, plus ten feet of slack, so use those numbers. P6 has an empty jack right next to it on the east wall already so that one should be easy.

Also see below from Kimberly at the insurance. I figured it comes out of the same paperwork.

Henry Green
Maintenance, Rural Street Baking Company


-----Original Message-----
From: Kimberly Santos <ksantos@crossroadsmillers.com>
Sent: Monday, May 18, 2026 9:12 AM
To: Henry Green <hgreen@ruralstreetbaking.com>
Subject: RE: renewal survey - refrigeration and access control

Good morning Henry,

Thanks for walking me around last week. For the renewal file I still need, by June 5:

  - a list of the network equipment in place, with model and serial number
  - the current network drawing
  - a line or two telling me which closet the freezer alarm and each of the electronic door locks depend on, so we know what is lost if a closet goes down

Whatever the contractor normally issues is fine.

Best,
Kimberly Santos
Senior Loss Control Representative
Crossroads Millers Mutual Insurance, Carmel, IN
```

## RSB-FW01\_config\_2026-05-17.txt

[Open the file](inputs/RSB-FW01_config_2026-05-17.txt) · text, 3 KB

```
#config-version=FGT60F-7.2.8-FW-build1639-240313:opmode=0:vdom=0:user=admin
#conf_file_ver=118240773314021
#backup 2026-05-17 08:58 local  (interfaces / routes / policy section only)
config system global
    set hostname "RSB-FW01"
    set timezone 12
end
config system interface
    edit "wan1"
        set ip 203.0.113.42 255.255.255.248
        set allowaccess ping
        set alias "ISP fiber CKT 81.KGXX.204417"
        set speed 1000full
    next
    edit "wan2"
        set status down
        set alias "not used (DSL disconnected 2024)"
    next
    edit "internal1"
        set ip 10.24.254.1 255.255.255.252
        set allowaccess ping https ssh
        set alias "to RSB-MDF-SW1 Gi1/0/47"
    next
end
config system admin
    edit "admin"
        set password ENC SH2lWmQ7tYcB0e5vUuPz8r4KXn9aFhJd1oGsTqLiEwVyRxMbCkN6=
    next
end
config router static
    edit 1
        set gateway 203.0.113.41
        set device "wan1"
    next
    edit 2
        set dst 10.24.0.0 255.255.0.0
        set gateway 10.24.254.2
        set device "internal1"
    next
end
config firewall address
    edit "NET-OFFICE"
        set subnet 10.24.10.0 255.255.255.0
    next
    edit "NET-VOICE"
        set subnet 10.24.20.0 255.255.255.0
    next
    edit "NET-PRODUCTION"
        set subnet 10.24.30.0 255.255.255.0
    next
    edit "NET-GUEST"
        set subnet 10.24.40.0 255.255.255.0
    next
    edit "NET-DOORS-ALARM"
        set subnet 10.24.50.0 255.255.255.0
    next
    edit "NET-CAMERAS"
        set subnet 10.24.60.0 255.255.255.0
    next
    edit "NET-MGMT"
        set subnet 10.24.99.0 255.255.255.0
    next
end
config firewall policy
    edit 1
        set name "office-out"
        set srcintf "internal1"
        set dstintf "wan1"
        set srcaddr "NET-OFFICE" "NET-VOICE" "NET-MGMT"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 2
        set name "guest-out"
        set srcintf "internal1"
        set dstintf "wan1"
        set srcaddr "NET-GUEST"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set nat enable
    next
    edit 3
        set name "doors-alarm-cloud"
        set srcintf "internal1"
        set dstintf "wan1"
        set srcaddr "NET-DOORS-ALARM"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "HTTPS" "DNS" "NTP"
        set nat enable
    next
    edit 4
        set name "prod-cameras-no-internet"
        set srcintf "internal1"
        set dstintf "wan1"
        set srcaddr "NET-PRODUCTION" "NET-CAMERAS"
        set dstaddr "all"
        set action deny
        set schedule "always"
        set service "ALL"
    next
end
```

## RSB\_Cutover\_Plan\_r4.docx

[Open the file](inputs/RSB_Cutover_Plan_r4.docx) · Word document, 43 KB

Rural Street Baking Company, 2340 N. Rural Street, Indianapolis, IN 46218  
Job 26-0417 Plan r4 6 May 2026 Prepared by Ruben Murphy, checked by Lawrence Parker  
Accepted for Rural Street: Christina Zhou, 7 May 2026

| Rev | Date        | By  | Change                                                                                  |
|-----|-------------|-----|-----------------------------------------------------------------------------------------|
| r1  | 9 Apr 2026  | RM  | First issue for pricing                                                                 |
| r2  | 17 Apr 2026 | RM  | Outlet switch kept, not replaced                                                        |
| r3  | 28 Apr 2026 | RM  | Copper tie A to B added; port tables filled in                                          |
| r4  | 6 May 2026  | RM  | Cameras moved off the office VLAN to their own VLAN 60; AP-10 added in freezer corridor |

#### 1. What is being done

Replace the 2012 switches in the server room (MDF), closet A (production mezzanine, 131) and closet B (dock office, 162). Keep the outlet store switch, rename it and re-home it from the server room onto closet B. New Category 6A copper to production and dock. New OM4 fiber from the server room to closets A and B. New phones, access points, cameras and door controllers. New address plan. Work window Saturday 16 May 2026, 4:30 pm, to Sunday morning. The firewall, internet circuit, office and outlet station cabling stay as they are.

#### 2. Switches

| Name        | Was     | Location                 | Model                       | Power supply | Mgmt address |
|-------------|---------|--------------------------|-----------------------------|--------------|--------------|
| RSB-MDF-SW1 | RSB-SW1 | Server room 104          | C9200L-48P-4X               | 1 x 1000 W   | 10.24.99.1   |
| RSB-A-SW1   | RSB-SW2 | Closet A, 131            | C9200L-48P-4X               | 1 x 1000 W   | 10.24.99.12  |
| RSB-B-SW1   | RSB-SW3 | Closet B, 162            | C9200L-24P-4X               | 1 x 600 W    | 10.24.99.13  |
| RSB-OUT-SW1 | RSB-SW4 | Outlet store back office | WS-C2960X-24PS-L (existing) | built in     | 10.24.99.14  |

#### 3. VLANs and addresses

| VLAN | Name        | Subnet        | Gateway    | DHCP range   | Use                                           |
|------|-------------|---------------|------------|--------------|-----------------------------------------------|
| 10   | OFFICE      | 10.24.10.0/24 | 10.24.10.1 | .100-.254    | PCs, server, printers, registers, time clocks |
| 20   | VOICE       | 10.24.20.0/24 | 10.24.20.1 | .100-.254    | Phones, PBX                                   |
| 30   | PRODUCTION  | 10.24.30.0/24 | 10.24.30.1 | .100-.254    | Scales, labelers, machine panels, handhelds   |
| 40   | GUEST       | 10.24.40.0/24 | 10.24.40.1 | .21-.254     | Guest wireless, internet only                 |
| 50   | DOORS_ALARM | 10.24.50.0/24 | 10.24.50.1 | none, static | Door controllers, freezer alarm panel         |
| 60   | CAMERAS     | 10.24.60.0/24 | 10.24.60.1 | none, static | Cameras, recorder                             |
| 99   | MGMT        | 10.24.99.0/24 | 10.24.99.1 | none, static | Switches, APs, iDRAC, UPS                     |

Routing between VLANs is on RSB-MDF-SW1, which is also the DHCP server. Link to the firewall is 10.24.254.0/30 (firewall .1, switch .2). VLAN 999 is for parked ports only. Wireless names: RSB-Office on 10, RSB-Floor on 30, RSB-Guest on 40.

#### 4. Backbone

| Link | From                         | To                         | Medium                      | Speed              |
|------|------------------------------|----------------------------|-----------------------------|--------------------|
| 1    | RSB-MDF-SW1 Te1/1/1, Te1/1/2 | RSB-A-SW1 Te1/1/1, Te1/1/2 | F-01, new 12-strand OM4     | 2 x 10G LACP (20G) |
| 2    | RSB-MDF-SW1 Te1/1/3, Te1/1/4 | RSB-B-SW1 Te1/1/1, Te1/1/2 | F-02, new 12-strand OM4     | 2 x 10G LACP (20G) |
| 3    | RSB-A-SW1 Gi1/0/48           | RSB-B-SW1 Gi1/0/24         | T-01, new Cat 6A            | 1G, standby path   |
| 4    | RSB-B-SW1 Te1/1/3            | RSB-OUT-SW1 Gi1/0/25       | FBR-3, existing single-mode | 1G                 |

RSB-MDF-SW1 is the spanning-tree root for every VLAN (priority 4096). In normal running the A to B tie carries nothing; it is there if a fiber is lost. The existing fibers FBR-1 (to A) and FBR-2 (to B) are retired at cutover.

#### 5. Standards for this job

- Panel port number = switch port number in every closet. Drop IDs are closet letter plus panel port: M (server room), A, B, O (outlet).

- Unused ports: description SPARE, VLAN 999, shut down.

- All new copper is Category 6A, terminated jack to panel and certified to TIA Category 6A. We register the job for the manufacturer 25-year warranty from the test export.

- Existing Cat 5e station cables keep their routes and get new labels. Old numbers are in the tables below.

- Cameras, door controllers, production devices, printers and APs use fixed addresses outside the DHCP ranges.

- As-built records are issued as Rev D of the 2023 record book. Drawings continue the same series: N-101 floor plan, N-201 physical, N-202 logical.

#### 6. Port assignments

##### RSB-MDF-SW1

| Port | Drop      | Old no. | Location                       | Device                    | VLAN             |
|------|-----------|---------|--------------------------------|---------------------------|------------------|
| 1    | M-01      | 37      | Reception                      | PH-101 + PC-01            | 10 / voice 20    |
| 2    | M-02      | 25      | Office mgr                     | PH-102 + PC-02            | 10 / voice 20    |
| 3    | M-03      | 4       | Accounts 1                     | PH-103 + PC-03            | 10 / voice 20    |
| 4    | M-04      | 17      | Accounts 2                     | PH-104 + PC-04            | 10 / voice 20    |
| 5    | M-05      | 13      | Ops mgr (C. Zhou)              | PH-105 + PC-05            | 10 / voice 20    |
| 6    | M-06      | 29      | Sales 1                        | PH-106 + PC-06            | 10 / voice 20    |
| 7    | M-07      | 16      | Sales 2                        | PH-107 + PC-07            | 10 / voice 20    |
| 8    | M-08      | 27      | Purchasing                     | PH-108 + PC-08            | 10 / voice 20    |
| 9    | M-09      | 32      | HR / payroll                   | PH-109 + PC-09            | 10 / voice 20    |
| 10   | M-10      | 31      | Owner office                   | PH-110 + PC-10            | 10 / voice 20    |
| 11   | M-11      | 14      | Route dispatch                 | PH-111 + PC-11            | 10 / voice 20    |
| 12   | M-12      | 30      | Customer service               | PH-112 + PC-12            | 10 / voice 20    |
| 13   | M-13      | 18      | Product dev                    | PH-113 + PC-13            | 10 / voice 20    |
| 14   | M-14      | 33      | Training room                  | PH-114 + PC-14            | 10 / voice 20    |
| 15   | M-15      | 26      | Office break room              | PH-115                    | 10 / voice 20    |
| 16   | M-16      | 21      | Front vestibule                | PH-116                    | 10 / voice 20    |
| 17   | M-17      | 12      | Office copier alcove           | PRN-01 (10.24.10.21)      | 10               |
| 18   | M-18      | 11      | Accounts check / laser printer | PRN-02 (10.24.10.22)      | 10               |
| 19   | M-19      | 20      | Accounts (second jack)         | spare jack                | 999              |
| 20   | M-20      | 8       | Sales (second jack)            | spare jack                | 999              |
| 21   | M-21      | 36      | Conference room                | PH-117 + PC-15            | 10 / voice 20    |
| 22   | M-22      | 5       | Conference room floor box      | spare jack                | 999              |
| 25   | M-25      | 35      | Office north                   | AP-01 (10.24.99.31)       | trunk, native 99 |
| 26   | M-26      | 22      | Office south / training        | AP-02 (10.24.99.32)       | trunk, native 99 |
| 29   | M-29      | 9       | Reception lobby                | CAM-01 (10.24.60.101)     | 60               |
| 30   | M-30      | 34      | Staff entrance                 | CAM-02 (10.24.60.102)     | 60               |
| 33   | M-33      | 6       | Front door                     | DC-01 (10.24.50.11)       | 50               |
| 34   | M-34      | 1       | Office time clock              | TC-01 (10.24.10.31)       | 10               |
| 37   | rack cord |         | MDF rack                       | SRV01 (10.24.10.10)       | 10               |
| 38   | rack cord |         | MDF rack                       | SRV01-iDRAC (10.24.99.20) | 99               |
| 39   | rack cord |         | MDF rack                       | NVR01 (10.24.60.10)       | 60               |
| 40   | rack cord |         | MDF rack                       | PBX01 (10.24.20.10)       | 20               |
| 41   | rack cord |         | MDF rack                       | UPS-MDF (10.24.99.21)     | 99               |
| 47   | rack cord |         | Server room                    | RSB-FW01 internal1        | routed           |

Spare, no jack: 23, 24, 27, 28, 31, 32, 35, 36, 42, 43, 44, 45, 46, 48

##### RSB-A-SW1

| Port | Drop | Old no. | Location                                   | Device                 | VLAN             |
|------|------|---------|--------------------------------------------|------------------------|------------------|
| 1    | A-01 |         | Mixing wall                                | PH-118                 | 10 / voice 20    |
| 2    | A-02 |         | Oven line wall                             | PH-119                 | 10 / voice 20    |
| 3    | A-03 |         | Packaging wall                             | PH-120                 | 10 / voice 20    |
| 4    | A-04 |         | QA lab                                     | PH-121 + PC-16         | 10 / voice 20    |
| 5    | A-05 |         | Production supervisor                      | PH-122 + PC-17         | 10 / voice 20    |
| 6    | A-06 |         | Maintenance shop                           | PH-123 + PC-18         | 10 / voice 20    |
| 7    | A-07 |         | Labeler, line 2                            | LBL-02 (10.24.30.22)   | 30               |
| 8    | A-08 |         | Labeler, line 1                            | LBL-01 (10.24.30.21)   | 30               |
| 9    | A-09 |         | Case labeler                               | LBL-03 (10.24.30.23)   | 30               |
| 10   | A-10 |         | Checkweigher, line 1                       | SCALE-03 (10.24.30.13) | 30               |
| 11   | A-11 |         | Checkweigher, line 2                       | SCALE-04 (10.24.30.14) | 30               |
| 12   | A-12 |         | Batch scale, mixer 1                       | SCALE-01 (10.24.30.11) | 30               |
| 13   | A-13 |         | Batch scale, mixer 2                       | SCALE-02 (10.24.30.12) | 30               |
| 14   | A-14 |         | Mixer panel                                | HMI-01 (10.24.30.31)   | 30               |
| 15   | A-15 |         | Tunnel oven panel                          | HMI-02 (10.24.30.32)   | 30               |
| 16   | A-16 |         | Oven burner gateway                        | OVN-GW (10.24.30.40)   | 30               |
| 17   | A-17 |         | Mixing                                     | AP-03 (10.24.99.33)    | trunk, native 99 |
| 18   | A-18 |         | Oven line west                             | AP-04 (10.24.99.34)    | trunk, native 99 |
| 19   | A-19 |         | Oven line east                             | AP-05 (10.24.99.35)    | trunk, native 99 |
| 20   | A-20 |         | Packaging                                  | AP-06 (10.24.99.36)    | trunk, native 99 |
| 21   | A-21 |         | Ingredient store                           | AP-07 (10.24.99.37)    | trunk, native 99 |
| 22   | A-22 |         | Proofer panel                              | HMI-03 (10.24.30.33)   | 30               |
| 23   | A-23 |         | Slicer panel                               | HMI-04 (10.24.30.34)   | 30               |
| 24   | A-24 |         | Bagger panel                               | HMI-05 (10.24.30.35)   | 30               |
| 25   | A-25 |         | Freezer / cooler alarm panel               | FRZ-01 (10.24.50.21)   | 50               |
| 26   | A-26 |         | Production entrance                        | DC-02 (10.24.50.12)    | 50               |
| 27   | A-27 |         | Ingredient store door                      | DC-03 (10.24.50.13)    | 50               |
| 28   | A-28 |         | Production time clock                      | TC-02 (10.24.10.32)    | 10               |
| 29   | A-29 |         | Production supervisor printer              | PRN-03 (10.24.10.23)   | 10               |
| 31   | A-31 |         | Mixing floor                               | CAM-03 (10.24.60.103)  | 60               |
| 32   | A-32 |         | Oven line                                  | CAM-04 (10.24.60.104)  | 60               |
| 33   | A-33 |         | Packaging line                             | CAM-05 (10.24.60.105)  | 60               |
| 34   | A-34 |         | Ingredient store door                      | CAM-06 (10.24.60.106)  | 60               |
| 35   | A-35 |         | Cooling tunnel                             | CAM-07 (10.24.60.107)  | 60               |
| 36   | A-36 |         | Sanitation room door                       | CAM-08 (10.24.60.108)  | 60               |
| 37   | A-37 |         | Production corridor                        | CAM-09 (10.24.60.109)  | 60               |
| 38   | A-38 |         | Production break room                      | PH-124                 | 10 / voice 20    |
| 39   | A-39 |         | QA bench                                   | PC-30                  | 10               |
| 40   | A-40 |         | Dock east wall (pulled from closet A side) | spare jack             | 999              |
| 48   | T-01 |         | Closet B                                   | RSB-B-SW1 Gi1/0/24     | trunk            |

Spare, no jack: 30, 41, 42, 43, 44, 45, 46, 47

##### RSB-B-SW1

| Port | Drop | Old no. | Location                       | Device                 | VLAN             |
|------|------|---------|--------------------------------|------------------------|------------------|
| 1    | B-01 |         | Dock office                    | PH-125 + PC-19         | 10 / voice 20    |
| 2    | B-02 |         | Shipping desk                  | PH-126 + PC-20         | 10 / voice 20    |
| 3    | B-03 |         | Receiving window               | PH-127                 | 10 / voice 20    |
| 4    | B-04 |         | Pallet label printer           | LBL-04 (10.24.30.24)   | 30               |
| 5    | B-05 |         | Shipping label printer         | LBL-05 (10.24.30.25)   | 30               |
| 6    | B-06 |         | Receiving window (second jack) | spare jack             | 999              |
| 7    | B-07 |         | Dock lead kiosk                | PC-31                  | 10               |
| 8    | B-08 |         | Dock man-door                  | DC-04 (10.24.50.14)    | 50               |
| 9    | B-09 |         | Freezer door                   | CAM-10 (10.24.60.110)  | 60               |
| 10   | B-10 |         | Dock doors 1-2                 | CAM-11 (10.24.60.111)  | 60               |
| 11   | B-11 |         | Dock doors 3-4                 | CAM-12 (10.24.60.112)  | 60               |
| 12   | B-12 |         | Dock doors 5-6                 | CAM-13 (10.24.60.113)  | 60               |
| 13   | B-13 |         | Dock doors 7-8                 | CAM-14 (10.24.60.114)  | 60               |
| 14   | B-14 |         | Shipping cage                  | CAM-15 (10.24.60.115)  | 60               |
| 15   | B-15 |         | Shipping cage (second jack)    | spare jack             | 999              |
| 16   | B-16 |         | Dock west                      | AP-08 (10.24.99.38)    | trunk, native 99 |
| 17   | B-17 |         | Freezer corridor               | AP-10 (10.24.99.40)    | trunk, native 99 |
| 18   | B-18 |         | Dock east                      | AP-09 (10.24.99.39)    | trunk, native 99 |
| 19   | B-19 |         | Dock floor scale               | SCALE-05 (10.24.30.15) | 30               |
| 20   | B-20 |         | Dock west wall                 | spare jack             | 999              |
| 24   | T-01 |         | Closet A                       | RSB-A-SW1 Gi1/0/48     | trunk            |

Spare, no jack: 21, 22, 23

##### RSB-OUT-SW1

| Port | Drop | Old no. | Location                  | Device                | VLAN             |
|------|------|---------|---------------------------|-----------------------|------------------|
| 1    | O-01 | 23      | Register 1                | POS-1 (10.24.10.41)   | 10               |
| 2    | O-02 | 10      | Register 2                | POS-2 (10.24.10.42)   | 10               |
| 3    | O-03 | 3       | Register 3                | POS-3 (10.24.10.43)   | 10               |
| 4    | O-04 | 19      | Register 4                | POS-4 (10.24.10.44)   | 10               |
| 5    | O-05 | 7       | Store counter             | PH-128                | 10 / voice 20    |
| 6    | O-06 | 2       | Store back office         | PH-129 + PC-21        | 10 / voice 20    |
| 7    | O-07 | 15      | Store back office printer | PRN-04 (10.24.10.24)  | 10               |
| 8    | O-08 | 28      | Outlet store              | AP-11 (10.24.99.41)   | trunk, native 99 |
| 9    | O-09 | 24      | Store registers           | CAM-16 (10.24.60.116) | 60               |
| 10   | O-10 | 38      | Store entrance            | CAM-17 (10.24.60.117) | 60               |
| 11   | O-11 | 39      | Outlet rear door          | DC-05 (10.24.50.15)   | 50               |
| 12   | O-12 | 40      | Store window              | spare jack            | 999              |

Spare, no jack: 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24

#### 7. Order of work

1.  Pre-pull and test copper and fiber, week of 11 May.

2.  Saturday 4:30 pm: server room switch, firewall link, internet check.

3.  Closet A, then closet B, then outlet store.

4.  Move VLANs and devices port by port, test each.

5.  Cameras to VLAN 60 last, closet by closet.

6.  Sunday morning: phones, doors, freezer alarm test call, register test sale.

## RSB\_Floor\_Plan\_N-101.pdf

[Open the file](inputs/RSB_Floor_Plan_N-101.pdf) · PDF, 62 KB

```
OFFICES
INGREDIENT STORE
MIXING / OVENS / COOLING
PACKAGING / LINES 1 AND 2
FREEZER + COOLERS
DOCK OFFICES + SHIPPING
DOCK
OUTLET STORE (separate building)
MDF
server rm 104
CLOSET A
mezzanine 131
CLOSET B
dock office 162
STORE
back office
M-01
Reception
M-02
Office mgr
M-03
Accounts 1
M-04
Accounts 2
M-05
Ops mgr (C.
Zhou)
M-06
Sales 1
M-07
Sales 2
M-08
Purchasing
M-09
HR / payroll
M-10
Owner office
M-11
Route dispatch
M-12
Customer service
M-13
Product dev
M-14
Training room
M-15
Office break
room
M-16
Front vestibule
M-17
Office copier
alcove
M-18
Accounts check /
laser printer
M-19
Accounts (second
jack)
M-20
Sales (second
jack)
M-21
Conference room
M-22
Conference room
floor box
M-25
Office north
M-26
Office south /
training
M-29
Reception lobby
M-30
Staff entrance
M-33
Front door
M-34
Office time
clock
A-21
Ingredient
store
A-34
Ingredient
store door
A-27
Ingredient
store door
A-03
Packaging wall
A-05
Production
supervisor
A-06
Maintenance shop
A-07
Labeler, line 2
A-08
Labeler, line 1
A-09
Case labeler
A-10
Checkweigher,
line 1
A-11
Checkweigher,
line 2
A-20
Packaging
A-23
Slicer panel
A-24
Bagger panel
A-28
Production time
clock
A-29
Production
supervisor
printer
A-33
Packaging line
A-38
Production break
room
A-04
QA lab
A-39
QA bench
A-36
Sanitation room
door
A-37
Production
corridor
A-26
Production
entrance
A-01
Mixing wall
A-02
Oven line wall
A-12
Batch scale,
mixer 1
A-13
Batch scale,
mixer 2
A-14
Mixer panel
A-15
Tunnel oven panel
A-16
Oven burner
gateway
A-17
Mixing
A-18
Oven line west
A-19
Oven line east
A-22
Proofer panel
A-31
Mixing floor
A-32
Oven line
A-35
Cooling tunnel
A-25
Freezer /
cooler alarm
panel
B-01
Dock office
B-02
Shipping desk
B-03
Receiving
window
B-04
Pallet label
printer
B-05
Shipping label
printer
B-06
Receiving
window (second
jack)
B-07
Dock lead
kiosk
B-08
Dock man-door
B-14
Shipping cage
B-15
Shipping cage
(second jack)
B-09
Freezer door
B-17
Freezer
corridor
B-10
Dock doors
1-2
B-11
Dock doors
3-4
B-12
Dock doors
5-6
B-13
Dock doors
7-8
B-19
Dock floor
scale
B-20
Dock west
wall
B-16
Dock west
A-40
Dock east
wall
(pulled
B-18
Dock east
O-01
Register 1
O-02
Register 2
O-03
Register 3
O-04
Register 4
O-05
Store
counter
O-06
Store back
office
O-07
Store back
office
printer
O-08
Outlet store
O-09
Store
registers
O-10
Store
entrance
O-11
Outlet rear
door
O-12
Store window
jack plate, east wall
1
2
3
4
5
6
7
8
DOCK
DOORS
TRAILER YARD
FALL 2026 CAMERAS - H. Green mark-up, 5/18/26.  Cable run in feet, patch panel to camera, walls and 10 ft slack included
Spot
Where
from MDF
from closet A
from closet B
from store
P1
Outside, over door 1
455
372
128
390
P2
Outside, over door 4
431
341
96
352
P3
Outside, over door 7
448
318
142
331
P4
Light pole, trailer yard gate
497
352
210
308
P5
Outlet store, back wall, facing yard
566
505
288
62
P6
Dock, east wall inside, by jack plate
498
244
326
471
P7
Freezer corridor, cooler end
402
187
290
436
P8
Flour silo, north wall outside
338
156
402
604
LEGEND
Existing Cat 5e jack (M = server room, O = outlet store)
New Cat 6A jack from closet A
New Cat 6A jack from closet B
Camera spot marked by customer
NOTES
1. Symbols show the area served, not the exact wall height.
2. Runs follow the tray around the freezer, not a straight line.
3. Freezer walls are 2-hour fire rated. MDF to closet B tray passes through them.
4. Cable between buildings is in the buried conduit at closet B.
POGUE'S RUN TELEPHONE & DATA, INC.
1127 E. Washington Street, Indianapolis, IN 46202
RURAL STREET BAKING COMPANY
2340 N. Rural Street, Indianapolis
FLOOR PLAN - JACKS AND CLOSETS
Dwg N-101   Rev 2
Job 26-0417   6 May 2026
Drawn P. Mills    Not to scale
P1
P2
P3
P4
P5
P6
P7
P8
```

## RSB\_Network\_Records\_RevC\_2023-08.xlsx

[Open the file](inputs/RSB_Network_Records_RevC_2023-08.xlsx) · Excel workbook, 22 KB

**Sheet: Cover**

| Rural Street Baking Company |   |   |   |
|---|---|---|---|
| Network record book |   |   |   |
| 2340 N. Rural Street, Indianapolis, IN 46218 |   |   |   |
| Rev | Date | By | What changed |
| A | 4 Mar 2019 | Pogue's Run (R. Murphy) | First issue |
| B | 11 Nov 2021 | Pogue's Run (R. Murphy) | Zone APs added, DSL backup noted |
| C | 22 Aug 2023 | Pogue's Run (R. Murphy) / J. Fields | Firewall replaced, outlet cameras added |
| Tabs |   |   |   |
| Equipment | Everything with a power cord that the network needs |   |   |
| VLANs &amp; IPs | Networks and fixed addresses |   |   |
| Switch Ports | One line per switch port, used or not |   |   |
| Copper | Every station cable |   |   |
| Fiber | Every strand pair between closets |   |   |
| Carrier | Internet and phone service |   |   |
| Binder copy lives in the server room. Joe Fields (office) keeps the master. |   |   |   |

**Sheet: Equipment**

| Equipment |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rev C   22 Aug 2023 |   |   |   |   |   |   |   |   |
| Name | Type | Model | Serial | Location | IP address | Installed | Login | Notes |
| RSB-FW01 | Firewall | FortiGate 60F | FGT60FTK23014482 | Server room 104 | 192.168.1.1 | 2023 | admin / Flour4Days! |   |
| RSB-SW1 | Switch | WS-C3560X-48P-L | FDO1628R0JM | Server room 104 | 192.168.1.2 | 2012 | admin / Flour4Days! | routes between networks |
| RSB-SW2 | Switch | WS-C2960S-48LPS-L | FOC1631W2GA | Closet A, mezzanine 131 | 192.168.1.3 | 2012 | admin / Flour4Days! |   |
| RSB-SW3 | Switch | WS-C2960S-24PS-L | FOC1631X0TT | Closet B, dock office 162 | 192.168.1.4 | 2012 | admin / Flour4Days! | fan noisy |
| RSB-SW4 | Switch | WS-C2960X-24PS-L | FOC2013W0LT | Outlet store back office | 192.168.1.5 | 2016 | admin / Flour4Days! |   |
| SRV01 | Server | Dell PowerEdge T350 | 9YS532EL3E | Server room 104 | 192.168.1.10 | 2022 | see Joe | route accounting + files |
| PBX01 | Phone system | Yeastar P560 | 74JKBY82AP | Server room 104 | 192.168.20.10 | 2021 | admin / Flour4Days! |   |
| DVR | Video recorder | Lorex D871 | ND0218812206 | Server room 104 | 192.168.1.60 | 2018 | admin / Flour4Days! | 10 cameras |
| UPS1 | UPS | APC SMT1500RM2U | AS1219143302 | Server room 104 |   | 2012 |   | batteries 2021 |
| UPS2 | UPS | APC SMT1000RM2U | AS1219220871 | Closet A |   | 2012 |   | batteries 2021 |
| UPS3 | UPS | APC SMT1000RM2U | AS1219220874 | Closet B |   | 2012 |   | batteries 2021 |
| UPS4 | UPS | APC BE650G1 | 4B1611P20931 | Outlet store |   | 2016 |   |   |
| ZONE-AP1 | Wireless AP | UniFi AC Pro | 1356B980C1DC | Office | DHCP | 2021 | Pogue's Run controller |   |
| ZONE-AP2 | Wireless AP | UniFi AC Pro | 55C9A8AF3331 | Training room | DHCP | 2021 | Pogue's Run controller |   |
| ZONE-AP3 | Wireless AP | UniFi AC Pro | 4DC1E7DC2308 | Mixing | DHCP | 2021 | Pogue's Run controller |   |
| ZONE-AP4 | Wireless AP | UniFi AC Pro | 6A5AA8FB4FA4 | Ovens | DHCP | 2021 | Pogue's Run controller |   |
| ZONE-AP5 | Wireless AP | UniFi AC Pro | 5718670D2889 | Packaging | DHCP | 2021 | Pogue's Run controller |   |
| ZONE-AP6 | Wireless AP | UniFi AC Pro | 713EDDB28CF2 | Dock | DHCP | 2021 | Pogue's Run controller |   |
| ZONE-AP7 | Wireless AP | UniFi AC Pro | 338A4648ED51 | Outlet store | DHCP | 2021 | Pogue's Run controller |   |

**Sheet: VLANs &amp; IPs**

| VLANs and fixed addresses |   |   |   |   |   |
|---|---|---|---|---|---|
| Rev C   22 Aug 2023 |   |   |   |   |   |
| VLAN / address | Name | Subnet | Gateway | DHCP range | Notes |
| 1 | default | 192.168.1.0/24 | 192.168.1.2 | .100-.220 | office, production, cameras, everything not a phone |
| 20 | VOICE | 192.168.20.0/24 | 192.168.20.2 | .50-.200 | phones |
| 30 | GUEST | 192.168.30.0/24 | 192.168.30.2 | .10-.250 | guest wifi, pw Crust&amp;Crumb88 |
| Fixed addresses |   |   |   |   |   |
| 192.168.1.1 | RSB-FW01 |   |   |   |   |
| 192.168.1.2 | RSB-SW1 |   |   |   |   |
| 192.168.1.10 | SRV01 |   |   |   |   |
| 192.168.1.21 | Copier |   |   |   |   |
| 192.168.1.22 | Accounts laser |   |   |   |   |
| 192.168.1.31 | Office time clock |   |   |   |   |
| 192.168.1.32 | Production time clock |   |   |   |   |
| 192.168.1.60 | DVR |   |   |   |   |
| 192.168.1.75 | Freezer alarm panel |   |   |   |   |
| 192.168.20.10 | PBX01 |   |   |   |   |

**Sheet: Switch Ports**

| Switch ports |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev C   22 Aug 2023 |   |   |   |   |   |   |
| Switch | Port | Cable no. | Location | What is on it | VLAN | Notes |
| RSB-SW1 | Gi0/1 |   |   |   |   |   |
| RSB-SW1 | Gi0/2 | 18 | Product dev | phone | 1/20 |   |
| RSB-SW1 | Gi0/3 | 32 | HR / payroll | phone | 1/20 |   |
| RSB-SW1 | Gi0/4 |   |   |   |   |   |
| RSB-SW1 | Gi0/5 | 36 | Conference room | phone | 1/20 |   |
| RSB-SW1 | Gi0/6 | cord | MDF rack | UPS | 1 |   |
| RSB-SW1 | Gi0/7 | cord | MDF rack | PBX | 20 |   |
| RSB-SW1 | Gi0/8 |   |   |   |   |   |
| RSB-SW1 | Gi0/9 | 1 | Office time clock | Office time clock | 1 |   |
| RSB-SW1 | Gi0/10 | 35 | Office north | zone AP | 1 |   |
| RSB-SW1 | Gi0/11 |   |   |   |   |   |
| RSB-SW1 | Gi0/12 | 25 | Office mgr | phone | 1/20 |   |
| RSB-SW1 | Gi0/13 |   |   |   |   |   |
| RSB-SW1 | Gi0/14 | 22 | Office south / training | zone AP | 1 |   |
| RSB-SW1 | Gi0/15 | 9 | Reception lobby | CAM | 1 |   |
| RSB-SW1 | Gi0/16 | 27 | Purchasing | phone | 1/20 |   |
| RSB-SW1 | Gi0/17 |   |   |   |   |   |
| RSB-SW1 | Gi0/18 | 30 | Customer service | phone | 1/20 |   |
| RSB-SW1 | Gi0/19 | cord | MDF rack | NVR | 1 |   |
| RSB-SW1 | Gi0/20 |   |   |   |   |   |
| RSB-SW1 | Gi0/21 |   |   |   |   | not patched |
| RSB-SW1 | Gi0/22 | cord | MDF rack | SRV | 1 |   |
| RSB-SW1 | Gi0/23 | 29 | Sales 1 | phone | 1/20 |   |
| RSB-SW1 | Gi0/24 | 26 | Office break room | phone | 1/20 |   |
| RSB-SW1 | Gi0/25 |   |   |   |   | not patched |
| RSB-SW1 | Gi0/26 | 33 | Training room | phone | 1/20 |   |
| RSB-SW1 | Gi0/27 | 37 | Reception | phone | 1/20 |   |
| RSB-SW1 | Gi0/28 |   |   |   |   |   |
| RSB-SW1 | Gi0/29 | cord | MDF rack | SRV | 1 |   |
| RSB-SW1 | Gi0/30 | 31 | Owner office | phone | 1/20 |   |
| RSB-SW1 | Gi0/31 | 21 | Front vestibule | phone | 1/20 |   |
| RSB-SW1 | Gi0/32 | 14 | Route dispatch | phone | 1/20 |   |
| RSB-SW1 | Gi0/33 | 4 | Accounts 1 | phone | 1/20 |   |
| RSB-SW1 | Gi0/34 | 34 | Staff entrance | CAM | 1 |   |
| RSB-SW1 | Gi0/35 |   |   |   |   | not patched |
| RSB-SW1 | Gi0/36 | 17 | Accounts 2 | phone | 1/20 |   |
| RSB-SW1 | Gi0/37 | 13 | Ops mgr (C. Zhou) | phone | 1/20 |   |
| RSB-SW1 | Gi0/38 | 11 | Accounts check / laser printer | Accounts check / laser printer | 1 |   |
| RSB-SW1 | Gi0/39 | 12 | Office copier alcove | Office copier alcove | 1 |   |
| RSB-SW1 | Gi0/40 | 16 | Sales 2 | phone | 1/20 |   |
| RSB-SW1 | Gi0/41 |   |   |   |   |   |
| RSB-SW1 | Gi0/42 |   |   |   |   |   |
| RSB-SW1 | Gi0/43 |   |   |   |   |   |
| RSB-SW1 | Gi0/44 |   |   |   |   |   |
| RSB-SW1 | Gi0/45 |   |   |   |   | not patched |
| RSB-SW1 | Gi0/46 |   |   |   |   |   |
| RSB-SW1 | Gi0/47 |   |   |   |   |   |
| RSB-SW1 | Gi0/48 |   |   |   |   | not patched |
| RSB-SW1 | Gi0/49 | fiber |   | to RSB-SW2, FBR-1 | trunk |   |
| RSB-SW1 | Gi0/50 | fiber |   | to RSB-SW3, FBR-2 | trunk |   |
| RSB-SW1 | Gi0/51 | fiber |   | to RSB-SW4, FBR-3 | trunk |   |
| RSB-SW1 | Gi0/52 |   |   |   |   |   |
| RSB-SW2 | Gi1/0/1 | 77 | Production time clock | Production time clock | 1 |   |
| RSB-SW2 | Gi1/0/2 | 74 | Slicer panel | Slicer panel | 1 |   |
| RSB-SW2 | Gi1/0/3 |   |   |   |   | not patched |
| RSB-SW2 | Gi1/0/4 | 64 | Batch scale, mixer 2 | Batch scale, mixer 2 | 1 |   |
| RSB-SW2 | Gi1/0/5 | 80 | QA bench | PC | 1 |   |

… (94 more rows in the original file)

**Sheet: Copper**

| Copper station cables |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev C   22 Aug 2023 |   |   |   |   |   |   |
| Cable no. | Type | From | To | Length (ft) | Installed | Notes |
| 1 | Cat 5e | Server room 104 | Office time clock | 68 | 2004 |   |
| 2 | Cat 5e | Outlet store back office | Store back office | 77 | 2016 |   |
| 3 | Cat 5e | Outlet store back office | Register 3 | 210 | 2016 | label worn |
| 4 | Cat 5e | Server room 104 | Accounts 1 | 101 | 2004 |   |
| 5 | Cat 5e | Server room 104 | Conference room floor box | 81 | 2004 |   |
| 6 | Cat 5e | Server room 104 | Front door | 166 | 2004 |   |
| 7 | Cat 5e | Outlet store back office | Store counter | 141 | 2016 | label worn |
| 8 | Cat 5e | Server room 104 | Sales (second jack) | 98 | 2004 |   |
| 9 | Cat 5e | Server room 104 | Reception lobby | 150 | 2004 |   |
| 10 | Cat 5e | Outlet store back office | Register 2 | 126 | 2016 | label worn |
| 11 | Cat 5e | Server room 104 | Accounts check / laser printer | 149 | 2004 |   |
| 12 | Cat 5e | Server room 104 | Office copier alcove | 99 | 2004 |   |
| 13 | Cat 5e | Server room 104 | Ops mgr (C. Zhou) | 154 | 2004 |   |
| 14 | Cat 5e | Server room 104 | Route dispatch | 191 | 2004 | label worn |
| 15 | Cat 5e | Outlet store back office | Store back office printer | 77 | 2016 |   |
| 16 | Cat 5e | Server room 104 | Sales 2 | 103 | 2004 |   |
| 17 | Cat 5e | Server room 104 | Accounts 2 | 69 | 2004 | label worn |
| 18 | Cat 5e | Server room 104 | Product dev | 162 | 2004 |   |
| 19 | Cat 5e | Outlet store back office | Register 4 | 193 | 2016 |   |
| 20 | Cat 5e | Server room 104 | Accounts (second jack) | 124 | 2004 |   |
| 21 | Cat 5e | Server room 104 | Front vestibule | 99 | 2004 | label worn |
| 22 | Cat 5e | Server room 104 | Office south / training | 101 | 2004 | label worn |
| 23 | Cat 5e | Outlet store back office | Register 1 | 173 | 2016 |   |
| 24 | Cat 5e | Outlet store back office | Store registers | 61 | 2016 |   |
| 25 | Cat 5e | Server room 104 | Office mgr | 125 | 2004 |   |
| 26 | Cat 5e | Server room 104 | Office break room | 172 | 2004 |   |
| 27 | Cat 5e | Server room 104 | Purchasing | 141 | 2004 |   |
| 28 | Cat 5e | Outlet store back office | Outlet store | 168 | 2016 |   |
| 29 | Cat 5e | Server room 104 | Sales 1 | 171 | 2004 | label worn |
| 30 | Cat 5e | Server room 104 | Customer service | 89 | 2004 |   |
| 31 | Cat 5e | Server room 104 | Owner office | 71 | 2004 |   |
| 32 | Cat 5e | Server room 104 | HR / payroll | 118 | 2004 |   |
| 33 | Cat 5e | Server room 104 | Training room | 85 | 2004 |   |
| 34 | Cat 5e | Server room 104 | Staff entrance | 154 | 2004 |   |
| 35 | Cat 5e | Server room 104 | Office north | 172 | 2004 |   |
| 36 | Cat 5e | Server room 104 | Conference room | 149 | 2004 |   |
| 37 | Cat 5e | Server room 104 | Reception | 53 | 2004 | label worn |
| 38 | Cat 5e | Outlet store back office | Store entrance | 189 | 2016 |   |
| 39 | Cat 5e | Outlet store back office | Outlet rear door | 202 | 2016 |   |
| 40 | Cat 5e | Outlet store back office | Store window | 115 | 2016 | label worn |
| 52 | Cat 5 | Closet A | Mixing wall | 220 | 1999 |   |
| 53 | Cat 5 | Closet A | Oven line wall | 163 | 1999 |   |
| 54 | Cat 5 | Closet A | Packaging wall | 144 | 1999 | splice? |
| 55 | Cat 5 | Closet A | QA lab | 267 | 1999 |   |
| 56 | Cat 5 | Closet A | Production supervisor | 285 | 1999 |   |
| 57 | Cat 5 | Closet A | Maintenance shop | 78 | 1999 |   |
| 58 | Cat 5 | Closet A | Labeler, line 2 | 75 | 1999 |   |
| 59 | Cat 5 | Closet A | Labeler, line 1 | 256 | 1999 |   |
| 60 | Cat 5 | Closet A | Case labeler | 220 | 1999 |   |
| 61 | Cat 5 | Closet A | Checkweigher, line 1 | 77 | 1999 | splice? |
| 62 | Cat 5 | Closet A | Checkweigher, line 2 | 226 | 1999 |   |
| 63 | Cat 5 | Closet A | Batch scale, mixer 1 | 209 | 1999 | splice? |
| 64 | Cat 5 | Closet A | Batch scale, mixer 2 | 133 | 1999 |   |
| 65 | Cat 5 | Closet A | Mixer panel | 171 | 1999 |   |
| 66 | Cat 5 | Closet A | Tunnel oven panel | 191 | 1999 |   |
| 67 | Cat 5 | Closet A | Oven burner gateway | 84 | 1999 | splice? |
| 68 | Cat 5 | Closet A | Mixing | 206 | 1999 |   |

… (22 more rows in the original file)

**Sheet: Fiber**

| Fiber between closets |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rev C   22 Aug 2023 |   |   |   |   |   |   |   |   |
| Cable | Strands | From | To | Type | Length (ft) | Connector | Installed | In use for |
| FBR-1 | 1-2 | Server room 104 | Closet A | 62.5/125 multimode, orange OFNR | 172 | ST | 1999 | RSB-SW1 to RSB-SW2 |
| FBR-1 | 3-4 | Server room 104 | Closet A | 62.5/125 multimode, orange OFNR | 172 | ST | 1999 | dark |
| FBR-1 | 5-6 | Server room 104 | Closet A | 62.5/125 multimode, orange OFNR | 172 | ST | 1999 | dark |
| FBR-2 | 1-2 | Server room 104 | Closet B | 62.5/125 multimode, orange OFNR | 276 | ST | 1999 | broken at server room end 2021 |
| FBR-2 | 3-4 | Server room 104 | Closet B | 62.5/125 multimode, orange OFNR | 276 | ST | 1999 | RSB-SW1 to RSB-SW3 |
| FBR-2 | 5-6 | Server room 104 | Closet B | 62.5/125 multimode, orange OFNR | 276 | ST | 1999 | dark |
| FBR-3 | 1-2 | Server room 104 via splice case in closet B | Outlet store | 9/125 single-mode, yellow OSP | 616 | LC | 2016 | RSB-SW1 to RSB-SW4 |
| FBR-3 | 3-4 | Server room 104 via splice case in closet B | Outlet store | 9/125 single-mode, yellow OSP | 616 | LC | 2016 | dark |
| FBR-3 | 5-6 | Server room 104 via splice case in closet B | Outlet store | 9/125 single-mode, yellow OSP | 616 | LC | 2016 | dark |

**Sheet: Carrier**

| Carrier services |   |   |   |   |   |
|---|---|---|---|---|---|
| Rev C   22 Aug 2023 |   |   |   |   |   |
| Service | Provider | Circuit / account | Handoff | Details | Status |
| Internet | Circle City Fiber | 81.KGXX.204417 | 1 Gb copper from ONT, server room east wall | Static block 203.0.113.40/29, gateway .41, firewall .42 | in service |
| DSL backup | Heartland Tel | 317-555-0148 | modem, server room shelf | 6 Mb, on firewall wan2 | in service |
| Phone trunks | Circle City Fiber | SIP-2217-RSB | over internet | 12 call paths, main 317-555-0110 | in service |

## RSB\_cable\_tests\_2026-05.csv

[Open the file](inputs/RSB_cable_tests_2026-05.csv) · CSV table, 9 KB

| Cable ID | Summary | Test Limit | Cable Type | Length (ft) | NEXT Headroom (dB) | Return Loss Headroom (dB) | Loss @850 (dB) | Date / Time | Operator | Model | Software |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B-01 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 57 | 8.1 | 4.7 |   | 05/12/2026 08:20:20 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-02 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 251 | 7.8 | 6.0 |   | 05/12/2026 08:27:05 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-03 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 275 | 7.0 | 2.1 |   | 05/12/2026 08:35:37 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-04 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 69 | 5.1 | 4.8 |   | 05/12/2026 08:44:21 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-05 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 187 | 7.6 | 4.7 |   | 05/12/2026 08:48:00 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-06 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 178 | 2.3 | 5.9 |   | 05/12/2026 08:52:41 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-08 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 130 | 8.0 | 4.8 |   | 05/12/2026 08:58:48 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-09 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 82 | 3.4 | 3.6 |   | 05/12/2026 09:06:39 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-10 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 251 | 5.9 | 4.7 |   | 05/12/2026 09:11:18 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-11 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 227 | 5.3 | 4.5 |   | 05/12/2026 09:16:20 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-12 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 219 | 7.1 | 1.9 |   | 05/12/2026 09:19:58 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-13 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 211 | 6.4 | 5.7 |   | 05/12/2026 09:26:06 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-14 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 162 | 3.0 | 5.2 |   | 05/12/2026 09:32:52 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-15 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 86 | 4.9 | 4.5 |   | 05/12/2026 09:39:23 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-16 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 225 | 3.3 | 3.7 |   | 05/12/2026 09:46:49 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-17 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 208 | 6.9 | 4.6 |   | 05/12/2026 09:49:54 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-19 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 259 | 5.1 | 2.6 |   | 05/12/2026 09:53:15 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-20 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 244 | 2.6 | 4.0 |   | 05/12/2026 10:00:50 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-01 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 89 | 3.4 | 3.9 |   | 05/12/2026 10:07:10 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-02 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 69 | 2.4 | 5.3 |   | 05/12/2026 10:14:40 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-03 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 267 | 5.2 | 2.3 |   | 05/12/2026 10:20:13 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-04 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 127 | 4.2 | 4.8 |   | 05/12/2026 10:24:57 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-05 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 232 | 3.0 | 3.1 |   | 05/12/2026 10:33:19 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-06 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 91 | 7.7 | 2.7 |   | 05/12/2026 10:39:41 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-07 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 115 | 8.0 | 5.6 |   | 05/12/2026 10:44:55 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-08 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 150 | 5.8 | 4.4 |   | 05/12/2026 10:50:17 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-09 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 201 | 7.6 | 5.1 |   | 05/12/2026 10:54:26 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-10 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 191 | 6.1 | 5.4 |   | 05/12/2026 10:59:43 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-11 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 233 | 2.8 | 4.8 |   | 05/12/2026 11:07:52 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-12 | FAIL | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 69 | -1.8 | 0.4 |   | 05/12/2026 11:13:22 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-12 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 72 | 8.4 | 2.1 |   | 05/12/2026 11:35:22 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-13 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 238 | 3.8 | 5.6 |   | 05/12/2026 11:42:50 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-14 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 207 | 5.8 | 4.1 |   | 05/12/2026 11:50:17 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-15 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 186 | 8.1 | 5.0 |   | 05/12/2026 11:59:15 AM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-16 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 186 | 3.2 | 4.9 |   | 05/12/2026 12:07:34 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-17 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 180 | 6.5 | 5.3 |   | 05/12/2026 12:13:23 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-18 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 221 | 7.4 | 2.0 |   | 05/12/2026 12:17:19 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-19 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 59 | 4.6 | 4.5 |   | 05/12/2026 12:25:13 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-20 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 243 | 4.8 | 5.7 |   | 05/12/2026 12:32:49 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-21 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 247 | 7.5 | 3.0 |   | 05/12/2026 12:40:03 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-22 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 238 | 3.6 | 4.5 |   | 05/12/2026 12:48:28 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-23 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 148 | 7.4 | 2.1 |   | 05/12/2026 12:55:51 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-24 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 100 | 8.1 | 2.2 |   | 05/12/2026 01:02:19 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-25 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 266 | 3.7 | 5.4 |   | 05/12/2026 01:07:09 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-26 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 174 | 6.0 | 3.9 |   | 05/12/2026 01:11:48 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-27 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 128 | 6.9 | 6.2 |   | 05/12/2026 01:16:09 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-28 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 151 | 5.2 | 5.2 |   | 05/12/2026 01:21:14 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-29 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 246 | 4.9 | 5.3 |   | 05/12/2026 01:27:35 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-34 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 246 | 4.3 | 5.0 |   | 05/12/2026 01:31:16 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-35 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 254 | 6.9 | 6.0 |   | 05/12/2026 01:39:35 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-36 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 117 | 2.7 | 4.7 |   | 05/12/2026 01:47:09 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-37 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 61 | 2.4 | 4.6 |   | 05/12/2026 01:53:04 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-38 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 220 | 3.5 | 2.8 |   | 05/12/2026 01:56:20 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-39 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 218 | 3.5 | 3.5 |   | 05/12/2026 02:04:25 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| T-01 | PASS | TIA Cat 6A Perm. Link | Cat 6A U/UTP | 262 | 3.2 | 3.3 |   | 05/12/2026 02:08:51 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-07 | PASS | TIA Cat 6A Channel | Cat 6A U/UTP | 211 | 6.4 | 1.8 |   | 05/12/2026 02:13:57 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| B-18 | PASS | TIA Cat 6A Channel | Cat 6A U/UTP | 326 | 1.1 | 0.9 |   | 05/12/2026 02:22:56 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-31 | PASS | TIA Cat 6 Perm. Link | Cat 6A U/UTP | 142 | 8.5 | 5.7 |   | 05/12/2026 02:27:17 PM | P. Mills | DSX-8000 | V6.9 Build 3 |
| A-32 | PASS | TIA Cat 6 Perm. Link | Cat 6A U/UTP | 188 | 9.9 | 4.2 |   | 05/12/2026 02:31:49 PM | P. Mills | DSX-8000 | V6.9 Build 3 |

… (15 more rows in the original file)

## RSB\_cutover\_notes\_Ruben.txt

[Open the file](inputs/RSB_cutover_notes_Ruben.txt) · text, 3 KB

```
RSB cutover - my notes
Ruben M.   job 26-0417   all times eastern, off my watch

FRI 5/15
Priya finished testing Thurs, 59 for 59 passed, export is in the folder. She's out today so I pulled
the extra one to the dock east wall myself (A-40), punched both ends and labeled it.
Pulled the fire putty out of the sleeve in the freezer wall to get the new 12 strand over to B.
Went about 8 ft and hung up on something. Tried twice. Left the pull string in the sleeve for another try.
Bundle of F-02 is coiled up above the ceiling on the MDF side, tagged.

SAT 5/16
4:30p   last bread truck out, Henry gave the ok. phones + registers down
5:20    MDF rack: old 3560 out, new 48 in. root + dhcp set per plan. fw01 to port 47, internet back 5:48
6:30    closet A: new 48 racked, fiber F-01 landed, LAG to MDF lit both sides
6:55    B has no new fiber so I used the old orange 6-strand, pair 3/4 (1/2 is broken at the MDF end).
        Had ST-LC jumpers on the truck. Shot it with the light source, good loss. 10 gig came right up, green.
        only one pair so no LAG to B (5/6 will not pass light), second optic is
        just sitting in there
7:25    closet B switch racked + up
7:50    moving production over. port 22 on A is dead, nothing links on it, tried 3 cords + laptop. proofer panel
        to 30 instead. tape over 22. need to open a warranty case w/ the distributor
8:10    labeler 2 and line 2 checkweigher are crossed at the panel in A. both working, same vlan, left it
8:30    cam 8 - box was cracked, going back. port is set up, jack is ready
8:45    accounts laser jet wouldn't link on M-18 (bad pair?) moved the cord to the second jack, M-19. prints fine
9:18    B looks good, wr mem
9:35    outlet store. moved their fiber to the new switch in B, te1/1/4 (plan had 1/1/3, that cage was
        stiff), trunked it. registers up. register 4 is out at the repair shop per Emma at the store
10:20   cut the cameras in B over to 60, ports 9-14. recorder sees them
10:30   renamed the outlet switch, cams there on 60, saved it
11:40   copper tie A-B up, 24 on B to 48 on A. no loop, quiet
11:52   cleaned up the port names in B. done in there, grabbed the show output on my way out

SUN 5/17
12:20a  one of the dock APs kept dropping off and coming back. Swapped it to the other jack on that same
        wall, been solid since
12:35   saved A, grabbed A
12:50   home
8:30a   back. phones all registered 29 of 29, all doors badge ok, freezer panel test call went thru (Henry
        watched it), POS test sale ok. Recorder shows 16 of 16 cams
8:55    saved MDF, grabbed MDF + fw01 backup
        guest wifi is same name and pw as before (RSB-Guest / Crust&Crumb88), office wifi pw Pumpernickel#2026

Out on the Lafayette job from Monday then off till after the holiday.
Old switches (3560, both 2960S) are on the bottom shelf in 104, Henry wants them gone
```

## RSB\_receiving\_list.csv

[Open the file](inputs/RSB_receiving_list.csv) · CSV table, 13 KB

| Line | Item | Model | Serial | MAC | Assigned to | Location | Received | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | Access/core switch | C9200L-48P-4X | FJC27341A0K | 70:35:09:56:1C:00 | RSB-MDF-SW1 | Server room 104 | 05/05/2026 | new |
| 2 | Access switch | C9200L-48P-4X | FJC27341A2M | 6C:5E:3B:22:8A:00 | RSB-A-SW1 | Closet A | 05/05/2026 | new |
| 3 | Access switch | C9200L-24P-4X | FJC27280C7P | 4C:71:0D:1A:2E:00 | RSB-B-SW1 | Closet B | 05/05/2026 | new |
| 4 | Access switch | WS-C2960X-24PS-L | FOC2013W0LT | 00:F2:8B:41:7A:00 | RSB-OUT-SW1 | Outlet store | existing (was RSB-SW4) | existing, keep in place |
| 5 | IP phone | Yealink SIP-T43U | BX774L1V35 | 80:5E:C0:EF:C0:FD | PH-101 | Reception | 05/05/2026 | new |
| 6 | IP phone | Yealink SIP-T43U | YH5A8CG2ZJ | 80:5E:C0:DD:27:F3 | PH-102 | Office mgr | 05/11/2026 | new |
| 7 | IP phone | Yealink SIP-T43U | Z11BXM74MG | 80:5E:C0:D3:31:EE | PH-103 | Accounts 1 | 05/06/2026 | new |
| 8 | IP phone | Yealink SIP-T43U | UAVSCMD85K | 80:5E:C0:F3:57:03 | PH-104 | Accounts 2 | 05/05/2026 | new |
| 9 | IP phone | Yealink SIP-T43U | W8HSTPHRCS | 80:5E:C0:75:00:77 | PH-105 | Ops mgr (C. Zhou) | 05/11/2026 | new |
| 10 | IP phone | Yealink SIP-T43U | RA36T71HX9 | 80:5E:C0:64:10:EC | PH-106 | Sales 1 | 05/06/2026 | new |
| 11 | IP phone | Yealink SIP-T43U | 9GWCWVTKSB | 80:5E:C0:E9:E8:FF | PH-107 | Sales 2 | 05/11/2026 | new |
| 12 | IP phone | Yealink SIP-T43U | DLGNF1SBFK | 80:5E:C0:4E:71:1A | PH-108 | Purchasing | 05/05/2026 | new |
| 13 | IP phone | Yealink SIP-T43U | 3DVUK5KC8T | 80:5E:C0:62:BC:12 | PH-109 | HR / payroll | 05/06/2026 | new |
| 14 | IP phone | Yealink SIP-T43U | WGM6U4BT76 | 80:5E:C0:63:B7:D6 | PH-110 | Owner office | 05/06/2026 | new |
| 15 | IP phone | Yealink SIP-T43U | 6SN87B7ALA | 80:5E:C0:DF:E8:38 | PH-111 | Route dispatch | 05/06/2026 | new |
| 16 | IP phone | Yealink SIP-T43U | PFBHJ0PUK2 | 80:5E:C0:4E:40:FA | PH-112 | Customer service | 05/06/2026 | new |
| 17 | IP phone | Yealink SIP-T43U | MJW7CU87SF | 80:5E:C0:AD:D8:FB | PH-113 | Product dev | 05/11/2026 | new |
| 18 | IP phone | Yealink SIP-T43U | UTBT4VGYG9 | 80:5E:C0:42:0E:BA | PH-114 | Training room | 05/11/2026 | new |
| 19 | IP phone | Yealink SIP-T43U | KVN2K6TMKG | 80:5E:C0:B6:11:47 | PH-115 | Office break room | 05/05/2026 | new |
| 20 | IP phone | Yealink SIP-T43U | WRM9FEGXXG | 80:5E:C0:88:02:13 | PH-116 | Front vestibule | 05/05/2026 | new |
| 21 | IP phone | Yealink SIP-T43U | K67M14PABY | 80:5E:C0:62:F5:F1 | PH-117 | Conference room | 05/11/2026 | new |
| 22 | IP phone | Yealink SIP-T43U | 2YE032DG3G | 80:5E:C0:77:9B:A9 | PH-118 | Mixing wall | 05/06/2026 | new |
| 23 | IP phone | Yealink SIP-T43U | JBWV4U7YTW | 80:5E:C0:F2:C4:94 | PH-119 | Oven line wall | 05/11/2026 | new |
| 24 | IP phone | Yealink SIP-T43U | J0VN9LA38J | 80:5E:C0:D8:32:20 | PH-120 | Packaging wall | 05/11/2026 | new |
| 25 | IP phone | Yealink SIP-T43U | 5AK938X210 | 80:5E:C0:8C:3E:29 | PH-121 | QA lab | 05/11/2026 | new |
| 26 | IP phone | Yealink SIP-T43U | 8GBG1RMHBN | 80:5E:C0:C5:9B:16 | PH-122 | Production supervisor | 05/05/2026 | new |
| 27 | IP phone | Yealink SIP-T43U | BTV9CZ3X0J | 80:5E:C0:BC:15:D4 | PH-123 | Maintenance shop | 05/05/2026 | new |
| 28 | IP phone | Yealink SIP-T43U | XBKR4ZPB4B | 80:5E:C0:EC:9C:14 | PH-124 | Production break room | 05/05/2026 | new |
| 29 | IP phone | Yealink SIP-T43U | DS3C0D53SW | 80:5E:C0:AC:4D:C2 | PH-125 | Dock office | 05/05/2026 | new |
| 30 | IP phone | Yealink SIP-T43U | 0J4PAK064H | 80:5E:C0:28:68:BC | PH-126 | Shipping desk | 05/05/2026 | new |
| 31 | IP phone | Yealink SIP-T43U | RNATE3ZCMF | 80:5E:C0:FA:19:08 | PH-127 | Receiving window | 05/05/2026 | new |
| 32 | IP phone | Yealink SIP-T43U | 96L8VY9CY6 | 80:5E:C0:27:48:2F | PH-128 | Store counter | 05/06/2026 | new |
| 33 | IP phone | Yealink SIP-T43U | 1ELANR6EBY | 80:5E:C0:25:18:40 | PH-129 | Store back office | 05/11/2026 | new |
| 34 | Wireless AP | Aruba AP-505 (R2H28A) | L8BMJLFN3R | 20:4C:03:3B:C2:85 | AP-01 | Office north | 05/11/2026 | new |
| 35 | Wireless AP | Aruba AP-505 (R2H28A) | 5K4ABMXE71 | 20:4C:03:FC:04:C7 | AP-02 | Office south / training | 05/05/2026 | new |
| 36 | Wireless AP | Aruba AP-505 (R2H28A) | 9PXSW3BRL1 | 20:4C:03:D8:E2:F7 | AP-03 | Mixing | 05/11/2026 | new |
| 37 | Wireless AP | Aruba AP-505 (R2H28A) | JGHF0HB40G | 20:4C:03:76:AE:FF | AP-04 | Oven line west | 05/06/2026 | new |
| 38 | Wireless AP | Aruba AP-505 (R2H28A) | XX0RD0DR9R | 20:4C:03:0E:1B:CD | AP-05 | Oven line east | 05/05/2026 | new |
| 39 | Wireless AP | Aruba AP-505 (R2H28A) | 20A5VRU2U6 | 20:4C:03:80:75:81 | AP-06 | Packaging | 05/05/2026 | new |
| 40 | Wireless AP | Aruba AP-505 (R2H28A) | 3B5AKF8XMH | 20:4C:03:8E:71:FA | AP-07 | Ingredient store | 05/05/2026 | new |
| 41 | Wireless AP | Aruba AP-505 (R2H28A) | 38U8K9T0TV | 20:4C:03:5D:AA:29 | AP-08 | Dock west | 05/05/2026 | new |
| 42 | Wireless AP | Aruba AP-505 (R2H28A) | MEVT6GA68C | 20:4C:03:86:BB:B5 | AP-09 | Dock east | 05/05/2026 | new |
| 43 | Wireless AP | Aruba AP-505 (R2H28A) | X19TMG4ENK | 20:4C:03:66:29:AD | AP-10 | Freezer corridor | 05/06/2026 | new |
| 44 | Wireless AP | Aruba AP-505 (R2H28A) | V4838KLA25 | 20:4C:03:0F:74:0F | AP-11 | Outlet store | 05/06/2026 | new |
| 45 | IP camera | AXIS P3245-LV | CFHZF2HC9H | B8:A4:4F:B9:3E:25 | CAM-01 | Reception lobby | 05/06/2026 | new |
| 46 | IP camera | AXIS P3245-LV | JRUPMEST9T | B8:A4:4F:91:5A:9F | CAM-02 | Staff entrance | 05/05/2026 | new |
| 47 | IP camera | AXIS P3245-LV | 13T95TYJH9 | B8:A4:4F:4B:BC:3E | CAM-03 | Mixing floor | 05/05/2026 | new |
| 48 | IP camera | AXIS P3245-LV | ES2C6X8T53 | B8:A4:4F:7F:22:D8 | CAM-04 | Oven line | 05/11/2026 | new |
| 49 | IP camera | AXIS P3245-LV | 115BS9J081 | B8:A4:4F:67:54:70 | CAM-05 | Packaging line | 05/11/2026 | new |
| 50 | IP camera | AXIS P3245-LV | 7E7PFPGM68 | B8:A4:4F:8B:95:2D | CAM-06 | Ingredient store door | 05/11/2026 | new |
| 51 | IP camera | AXIS P3245-LV | D70UDCHNWN | B8:A4:4F:9B:A0:E8 | CAM-07 | Cooling tunnel | 05/06/2026 | new |
| 52 | IP camera | AXIS P3245-LV | 4WTN803CMV | B8:A4:4F:B3:77:6C | CAM-08 | Sanitation room door | 05/06/2026 | lens cracked in box, RMA 4471902 opened 5/14, replacement due wk of 6/1 |
| 53 | IP camera | AXIS P3245-LV | 2GB49J4PMZ | B8:A4:4F:BB:B8:22 | CAM-09 | Production corridor | 05/11/2026 | new |
| 54 | IP camera | AXIS P3245-LV | 641VH6U2PH | B8:A4:4F:AD:5B:74 | CAM-10 | Freezer door | 05/11/2026 | new |
| 55 | IP camera | AXIS Q3538-LVE | NX1U1NA7PD | B8:A4:4F:BE:DE:F8 | CAM-11 | Dock doors 1-2 | 05/05/2026 | new |
| 56 | IP camera | AXIS Q3538-LVE | E5PM564L60 | B8:A4:4F:75:3E:FD | CAM-12 | Dock doors 3-4 | 05/11/2026 | new |
| 57 | IP camera | AXIS Q3538-LVE | H95VL8LTYC | B8:A4:4F:91:25:29 | CAM-13 | Dock doors 5-6 | 05/06/2026 | new |
| 58 | IP camera | AXIS Q3538-LVE | 3PGZ3SAXN1 | B8:A4:4F:67:23:DC | CAM-14 | Dock doors 7-8 | 05/05/2026 | new |
| 59 | IP camera | AXIS P3245-LV | HW8B6GR4BT | B8:A4:4F:66:95:91 | CAM-15 | Shipping cage | 05/05/2026 | new |

… (70 more rows in the original file)

## capture\_RSB-A-SW1.txt

[Open the file](inputs/capture_RSB-A-SW1.txt) · text, 40 KB

```
RSB-A-SW1#terminal length 0
RSB-A-SW1#show clock
00:41:26.733 EDT Sun May 17 2026

RSB-A-SW1#show version | include Software|uptime|image|Base
Cisco IOS XE Software, Version 17.09.05
RSB-A-SW1 uptime is 6 hours, 2 minutes
System image file is "flash:packages.conf"
Base Ethernet MAC Address          : 70:35:09:56:1c:00

RSB-A-SW1#show inventory
NAME: "c92xx Stack", DESCR: "c92xx Stack"
PID: C9200L-48P-4X     , VID: V02  , SN: FJC27341A0K

NAME: "Switch 1", DESCR: "C9200L-48P-4X"
PID: C9200L-48P-4X     , VID: V02  , SN: FJC27341A0K

NAME: "Switch 1 - Power Supply A", DESCR: "Switch 1 - Power Supply A"
PID: PWR-C5-1KWAC      , VID: V01  , SN: ART2719F1TA

NAME: "Te1/1/1", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V03  , SN: AVD27090L9

NAME: "Te1/1/2", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V03  , SN: AVD27090LD


RSB-A-SW1#show running-config
Building configuration...

Current configuration : 9710 bytes
!
! Last configuration change at 00:31:08 EDT Sun May 17 2026 by rmurphy
! NVRAM config last updated at 00:36:49 EDT Sun May 17 2026 by rmurphy
!
version 17.9
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
!
hostname RSB-A-SW1
!
boot-start-marker
boot-end-marker
!
enable secret 9 $9$nhEmQVczB7dqsO$X.HsgL6x1il0RxkOSSvyQYwucySCt7qFm4v7pqCxkKM
!
username rmurphy privilege 15 secret 9 $9$oNguEA9um9vRx.$MsDk0DOy1rzBjKAcySWdNjoKcA7GetqxOL7kOONqf5E
no aaa new-model
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9200l-48p-4x
!
no ip domain lookup
ip domain name ruralstreetbaking.com
!
vtp mode transparent
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
lldp run
!
vlan 10
 name OFFICE
!
vlan 20
 name VOICE
!
vlan 30
 name PRODUCTION
!
vlan 40
 name GUEST
!
vlan 50
 name DOORS_ALARM
!
vlan 60
 name CAMERAS
!
vlan 99
 name MGMT
!
vlan 999
 name PARKED
!
interface Port-channel1
 description LAG MDF-SW1
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface GigabitEthernet1/0/1
 description PH-118 Mixing wall
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description PH-119 Oven line wall
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description PH-120 Packaging wall
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description PH-121 QA lab
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description PH-122 Production supervisor
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description PH-123 Maintenance shop
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description LBL-02
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description LBL-01
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description LBL-03
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description SCALE-03
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description SCALE-04
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description SCALE-01
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description SCALE-02
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description HMI-01
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description HMI-02
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description OVN-GW
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/17
 description AP-03
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/18
 description AP-04
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/19
 description AP-05
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/20
 description AP-06
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/21
 description AP-07
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/22
 description HMI-03
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/23
 description HMI-04
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/24
 description HMI-05
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/25
 description FRZ-01
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/26
 description DC-02
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/27
 description DC-03
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/28
 description TC-02
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/29
 description PRN-03
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/30
 description HMI-03 proofer
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/31
 description CAM-03
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/32
 description CAM-04
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/33
 description CAM-05
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/34
 description CAM-06
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/35
 description CAM-07
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/36
 description CAM-08
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/37
 description CAM-09
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/38
 description PH-124 Production break room
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/39
 description PC-30
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/40
 description SPARE
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/41
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/42
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/43
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/44
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/45
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/46
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/47
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/48
 description TIE B-SW1 port 24
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface TenGigabitEthernet1/1/1
 description UPLINK MDF-SW1 LAG
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
 channel-group 1 mode active
!
interface TenGigabitEthernet1/1/2
 description UPLINK MDF-SW1 LAG
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface TenGigabitEthernet1/1/3
 shutdown
!
interface TenGigabitEthernet1/1/4
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan99
 ip address 10.24.99.12 255.255.255.0
!
ip default-gateway 10.24.99.1
!
no ip http server
no ip http secure-server
snmp-server community Rsb-ro-2144 RO
snmp-server location Closet A, mezzanine 131
!
line con 0
 logging synchronous
line vty 0 4
 login local
 transport input ssh
line vty 5 15
 login local
 transport input ssh
!
ntp server 10.24.99.1
!
end

RSB-A-SW1#show interfaces status
Port         Name               Status       Vlan       Duplex  Speed  Type
Gi1/0/1      PH-118 Mixing wall connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/2      PH-119 Oven line w connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/3      PH-120 Packaging w connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/4      PH-121 QA lab      connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/5      PH-122 Production  connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/6      PH-123 Maintenance connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/7      LBL-02             connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/8      LBL-01             connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/9      LBL-03             connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/10     SCALE-03           connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/11     SCALE-04           connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/12     SCALE-01           connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/13     SCALE-02           connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/14     HMI-01             connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/15     HMI-02             connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/16     OVN-GW             connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/17     AP-03              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/18     AP-04              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/19     AP-05              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/20     AP-06              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/21     AP-07              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/22     HMI-03             notconnect   30           auto   auto  10/100/1000BaseTX
Gi1/0/23     HMI-04             connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/24     HMI-05             connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/25     FRZ-01             connected    50         a-full  a-100  10/100/1000BaseTX
Gi1/0/26     DC-02              connected    50         a-full  a-100  10/100/1000BaseTX
Gi1/0/27     DC-03              connected    50         a-full  a-100  10/100/1000BaseTX
Gi1/0/28     TC-02              connected    10         a-full  a-100  10/100/1000BaseTX
Gi1/0/29     PRN-03             connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/30     HMI-03 proofer     connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/31     CAM-03             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/32     CAM-04             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/33     CAM-05             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/34     CAM-06             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/35     CAM-07             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/36     CAM-08             notconnect   60           auto   auto  10/100/1000BaseTX
Gi1/0/37     CAM-09             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/38     PH-124 Production  connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/39     PC-30              connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/40     SPARE              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/41     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/42     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/43     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/44     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/45     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/46     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/47     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/48     TIE B-SW1 port 24  connected    trunk      a-full a-1000  10/100/1000BaseTX
Te1/1/1      UPLINK MDF-SW1 LAG connected    trunk        full    10G  SFP-10GBase-SR
Te1/1/2      UPLINK MDF-SW1 LAG connected    trunk        full    10G  SFP-10GBase-SR
Te1/1/3                         disabled     1            full   auto  Not Present
Te1/1/4                         disabled     1            full   auto  Not Present
Po1          LAG MDF-SW1        connected    trunk      a-full  a-10G  

RSB-A-SW1#show etherchannel summary
Flags:  D - down        P - bundled in port-channel
        I - stand-alone s - suspended
        H - Hot-standby (LACP only)
        R - Layer3      S - Layer2
        U - in use      f - failed to allocate aggregator

        M - not in use, minimum links not met
        u - unsuitable for bundling
        w - waiting to be aggregated
        d - default port

        A - formed by Auto LAG


Number of channel-groups in use: 1
Number of aggregators:           1

Group  Port-channel  Protocol    Ports
------+-------------+-----------+-----------------------------------------------
1      Po1(SU)         LACP      Te1/1/1(P)

RSB-A-SW1#show interfaces trunk
Port         Mode             Encapsulation  Status        Native vlan
Gi1/0/17     on               802.1q         trunking      99
Gi1/0/18     on               802.1q         trunking      99
Gi1/0/19     on               802.1q         trunking      99
Gi1/0/20     on               802.1q         trunking      99
Gi1/0/21     on               802.1q         trunking      99
Gi1/0/40     on               802.1q         trunking      99
Gi1/0/48     on               802.1q         trunking      1
Te1/1/2      on               802.1q         trunking      1
Po1          on               802.1q         trunking      1

Port         Vlans allowed on trunk
Gi1/0/17     10,30,40,99
Gi1/0/18     10,30,40,99
Gi1/0/19     10,30,40,99
Gi1/0/20     10,30,40,99
Gi1/0/21     10,30,40,99
Gi1/0/40     10,30,40,99
Gi1/0/48     10,20,30,40,50,60,99
Te1/1/2      10,20,30,40,50,60,99
Po1          10,20,30,40,50,60,99

Port         Vlans allowed and active in management domain
Gi1/0/17     10,30,40,99
Gi1/0/18     10,30,40,99
Gi1/0/19     10,30,40,99
Gi1/0/20     10,30,40,99
Gi1/0/21     10,30,40,99
Gi1/0/40     10,30,40,99
Gi1/0/48     10,20,30,40,50,60,99
Te1/1/2      10,20,30,40,50,60,99
Po1          10,20,30,40,50,60,99

Port         Vlans in spanning tree forwarding state and not pruned
Gi1/0/17     10,30,40,99
Gi1/0/18     10,30,40,99
Gi1/0/19     10,30,40,99
Gi1/0/20     10,30,40,99
Gi1/0/21     10,30,40,99
Gi1/0/40     10,30,40,99
Gi1/0/48     60
Te1/1/2      10,20,30,40,50,60,99
Po1          10,20,30,40,50,99

RSB-A-SW1#show spanning-tree

VLAN0010
  Spanning tree enabled protocol rstp
  Root ID    Priority    4106
             Address     6c5e.3b22.8a00
             Cost        2
             Port        2089 (Port-channel1)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32778  (priority 32768 sys-id-ext 10)
             Address     7035.0956.1c00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/1             Desg FWD 4         128.1    P2p Edge
Gi1/0/2             Desg FWD 4         128.2    P2p Edge
Gi1/0/3             Desg FWD 4         128.3    P2p Edge
Gi1/0/4             Desg FWD 4         128.4    P2p Edge
Gi1/0/5             Desg FWD 4         128.5    P2p Edge
Gi1/0/6             Desg FWD 4         128.6    P2p Edge
Gi1/0/17            Desg FWD 4         128.17   P2p Edge
Gi1/0/18            Desg FWD 4         128.18   P2p Edge
Gi1/0/19            Desg FWD 4         128.19   P2p Edge
Gi1/0/20            Desg FWD 4         128.20   P2p Edge
Gi1/0/21            Desg FWD 4         128.21   P2p Edge
Gi1/0/28            Desg FWD 19        128.28   P2p Edge
Gi1/0/29            Desg FWD 4         128.29   P2p Edge
Gi1/0/38            Desg FWD 4         128.38   P2p Edge
Gi1/0/39            Desg FWD 4         128.39   P2p Edge
Gi1/0/40            Desg FWD 4         128.40   P2p Edge
Gi1/0/48            Altn BLK 4         128.48   P2p
Te1/1/2             Desg FWD 2         128.50   P2p

… (the rest is in the original file)
```

## capture\_RSB-B-SW1.txt

[Open the file](inputs/capture_RSB-B-SW1.txt) · text, 29 KB

```
RSB-B-SW1#terminal length 0
RSB-B-SW1#show clock
04:05:17.204 UTC Sun May 17 2026

RSB-B-SW1#show version | include Software|uptime|image|Base
Cisco IOS XE Software, Version 17.09.05
RSB-B-SW1 uptime is 4 hours, 41 minutes
System image file is "flash:packages.conf"
Base Ethernet MAC Address          : 4c:71:0d:1a:2e:00

RSB-B-SW1#show inventory
NAME: "c92xx Stack", DESCR: "c92xx Stack"
PID: C9200L-24P-4X     , VID: V02  , SN: FJC27280C7P

NAME: "Switch 1", DESCR: "C9200L-24P-4X"
PID: C9200L-24P-4X     , VID: V02  , SN: FJC27280C7P

NAME: "Switch 1 - Power Supply A", DESCR: "Switch 1 - Power Supply A"
PID: PWR-C5-600WAC     , VID: V01  , SN: ART2722F0M8

NAME: "Te1/1/1", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V03  , SN: AVD27090LF

NAME: "Te1/1/2", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V03  , SN: AVD27090M0

NAME: "Te1/1/4", DESCR: "1000BaseLX SFP"
PID: GLC-LH-SMD        , VID: V01  , SN: AGJ2715R1XA


RSB-B-SW1#show running-config
Building configuration...

Current configuration : 5520 bytes
!
! Last configuration change at 03:52:10 UTC Sun May 17 2026 by rmurphy
! NVRAM config last updated at 01:18:44 UTC Sun May 17 2026 by rmurphy
!
version 17.9
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
!
hostname RSB-B-SW1
!
boot-start-marker
boot-end-marker
!
enable secret 9 $9$nhEmQVczB7dqsO$X.HsgL6x1il0RxkOSSvyQYwucySCt7qFm4v7pqCxkKM
!
username rmurphy privilege 15 secret 9 $9$oNguEA9um9vRx.$MsDk0DOy1rzBjKAcySWdNjoKcA7GetqxOL7kOONqf5E
no aaa new-model
switch 1 provision c9200l-24p-4x
!
no ip domain lookup
ip domain name ruralstreetbaking.com
!
vtp mode transparent
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
lldp run
!
vlan 10
 name OFFICE
!
vlan 20
 name VOICE
!
vlan 30
 name PRODUCTION
!
vlan 40
 name GUEST
!
vlan 50
 name DOORS_ALARM
!
vlan 60
 name CAMERAS
!
vlan 99
 name MGMT
!
vlan 999
 name PARKED
!
interface GigabitEthernet1/0/1
 description PH-125 Dock office
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description PH-126 Shipping desk
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description PH-127 Receiving window
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description LBL-04
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description LBL-05
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/7
 description PC-31
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description DC-04
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description CAM-10
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description CAM-11
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description CAM-12
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description CAM-13
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description CAM-14
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description CAM-15
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/16
 description AP-08
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/17
 description AP-10
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/18
 description AP-09
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/19
 description SCALE-05
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/20
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/21
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/22
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/23
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/24
 description TIE A-SW1 port 48
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface TenGigabitEthernet1/1/1
 description UPLINK MDF-SW1
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface TenGigabitEthernet1/1/2
 description UPLINK MDF-SW1
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface TenGigabitEthernet1/1/3
 shutdown
!
interface TenGigabitEthernet1/1/4
 description OUTLET STORE
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan99
 ip address 10.24.99.13 255.255.255.0
!
ip default-gateway 10.24.99.1
!
no ip http server
no ip http secure-server
snmp-server community Rsb-ro-2144 RO
snmp-server location Closet B, dock office 162
!
line con 0
 logging synchronous
line vty 0 4
 login local
 transport input ssh
line vty 5 15
 login local
 transport input ssh
!
ntp server 10.24.99.1
!
end

RSB-B-SW1#show interfaces status
Port         Name               Status       Vlan       Duplex  Speed  Type
Gi1/0/1      PH-125 Dock office connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/2      PH-126 Shipping de connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/3      PH-127 Receiving w connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/4      LBL-04             connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/5      LBL-05             connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/6      SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/7      PC-31              connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/8      DC-04              connected    50         a-full  a-100  10/100/1000BaseTX
Gi1/0/9      CAM-10             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/10     CAM-11             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/11     CAM-12             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/12     CAM-13             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/13     CAM-14             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/14     CAM-15             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/15     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/16     AP-08              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/17     AP-10              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/18     AP-09              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/19     SCALE-05           connected    30         a-full  a-100  10/100/1000BaseTX
Gi1/0/20     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/21     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/22     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/23     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/24     TIE A-SW1 port 48  connected    trunk      a-full a-1000  10/100/1000BaseTX
Te1/1/1      UPLINK MDF-SW1     connected    trunk        full    10G  SFP-10GBase-SR
Te1/1/2      UPLINK MDF-SW1     notconnect   1            full    10G  SFP-10GBase-SR
Te1/1/3                         disabled     1            full   auto  Not Present
Te1/1/4      OUTLET STORE       connected    trunk      a-full a-1000  1000BaseLX SFP

RSB-B-SW1#show interfaces trunk
Port         Mode             Encapsulation  Status        Native vlan
Gi1/0/16     on               802.1q         trunking      99
Gi1/0/17     on               802.1q         trunking      99
Gi1/0/18     on               802.1q         trunking      99
Gi1/0/24     on               802.1q         trunking      1
Te1/1/1      on               802.1q         trunking      1
Te1/1/4      on               802.1q         trunking      1

Port         Vlans allowed on trunk
Gi1/0/16     10,30,40,99
Gi1/0/17     10,30,40,99
Gi1/0/18     10,30,40,99
Gi1/0/24     10,20,30,40,50,60,99
Te1/1/1      10,20,30,40,50,60,99
Te1/1/4      10,20,30,40,50,60,99

Port         Vlans allowed and active in management domain
Gi1/0/16     10,30,40,99
Gi1/0/17     10,30,40,99
Gi1/0/18     10,30,40,99
Gi1/0/24     10,20,30,40,50,60,99
Te1/1/1      10,20,30,40,50,60,99
Te1/1/4      10,20,30,40,50,60,99

Port         Vlans in spanning tree forwarding state and not pruned
Gi1/0/16     10,30,40,99
Gi1/0/17     10,30,40,99
Gi1/0/18     10,30,40,99
Gi1/0/24     10,20,30,40,50,60,99
Te1/1/1      10,20,30,40,50,60,99
Te1/1/4      10,20,30,40,50,60,99

RSB-B-SW1#show spanning-tree

VLAN0010
  Spanning tree enabled protocol rstp
  Root ID    Priority    4106
             Address     6c5e.3b22.8a00
             Cost        2
             Port        25 (TenGigabitEthernet1/1/1)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32778  (priority 32768 sys-id-ext 10)
             Address     4c71.0d1a.2e00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/1             Desg FWD 4         128.1    P2p Edge
Gi1/0/2             Desg FWD 4         128.2    P2p Edge
Gi1/0/3             Desg FWD 4         128.3    P2p Edge
Gi1/0/7             Desg FWD 4         128.7    P2p Edge
Gi1/0/16            Desg FWD 4         128.16   P2p Edge
Gi1/0/17            Desg FWD 4         128.17   P2p Edge
Gi1/0/18            Desg FWD 4         128.18   P2p Edge
Gi1/0/24            Desg FWD 4         128.24   P2p
Te1/1/1             Root FWD 2         128.25   P2p
Te1/1/4             Desg FWD 4         128.28   P2p


VLAN0020
  Spanning tree enabled protocol rstp
  Root ID    Priority    4116
             Address     6c5e.3b22.8a00
             Cost        2
             Port        25 (TenGigabitEthernet1/1/1)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32788  (priority 32768 sys-id-ext 20)
             Address     4c71.0d1a.2e00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/1             Desg FWD 4         128.1    P2p Edge
Gi1/0/2             Desg FWD 4         128.2    P2p Edge
Gi1/0/3             Desg FWD 4         128.3    P2p Edge
Gi1/0/24            Desg FWD 4         128.24   P2p
Te1/1/1             Root FWD 2         128.25   P2p
Te1/1/4             Desg FWD 4         128.28   P2p


VLAN0030
  Spanning tree enabled protocol rstp
  Root ID    Priority    4126
             Address     6c5e.3b22.8a00
             Cost        2
             Port        25 (TenGigabitEthernet1/1/1)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32798  (priority 32768 sys-id-ext 30)
             Address     4c71.0d1a.2e00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/4             Desg FWD 19        128.4    P2p Edge
Gi1/0/5             Desg FWD 19        128.5    P2p Edge
Gi1/0/16            Desg FWD 4         128.16   P2p Edge
Gi1/0/17            Desg FWD 4         128.17   P2p Edge
Gi1/0/18            Desg FWD 4         128.18   P2p Edge
Gi1/0/19            Desg FWD 19        128.19   P2p Edge
Gi1/0/24            Desg FWD 4         128.24   P2p
Te1/1/1             Root FWD 2         128.25   P2p
Te1/1/4             Desg FWD 4         128.28   P2p


VLAN0040
  Spanning tree enabled protocol rstp
  Root ID    Priority    4136
             Address     6c5e.3b22.8a00
             Cost        2
             Port        25 (TenGigabitEthernet1/1/1)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32808  (priority 32768 sys-id-ext 40)
             Address     4c71.0d1a.2e00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/16            Desg FWD 4         128.16   P2p Edge
Gi1/0/17            Desg FWD 4         128.17   P2p Edge
Gi1/0/18            Desg FWD 4         128.18   P2p Edge
Gi1/0/24            Desg FWD 4         128.24   P2p
Te1/1/1             Root FWD 2         128.25   P2p
Te1/1/4             Desg FWD 4         128.28   P2p


VLAN0050
  Spanning tree enabled protocol rstp
  Root ID    Priority    4146
             Address     6c5e.3b22.8a00
             Cost        2
             Port        25 (TenGigabitEthernet1/1/1)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32818  (priority 32768 sys-id-ext 50)
             Address     4c71.0d1a.2e00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/8             Desg FWD 19        128.8    P2p Edge
Gi1/0/24            Desg FWD 4         128.24   P2p
Te1/1/1             Root FWD 2         128.25   P2p
Te1/1/4             Desg FWD 4         128.28   P2p


VLAN0060
  Spanning tree enabled protocol rstp
  Root ID    Priority    32828
             Address     00f2.8b41.7a00
             Cost        4
             Port        28 (TenGigabitEthernet1/1/4)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32828  (priority 32768 sys-id-ext 60)
             Address     4c71.0d1a.2e00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/9             Desg FWD 4         128.9    P2p Edge
Gi1/0/10            Desg FWD 4         128.10   P2p Edge
Gi1/0/11            Desg FWD 4         128.11   P2p Edge
Gi1/0/12            Desg FWD 4         128.12   P2p Edge
Gi1/0/13            Desg FWD 4         128.13   P2p Edge
Gi1/0/14            Desg FWD 4         128.14   P2p Edge
Gi1/0/24            Desg FWD 4         128.24   P2p
Te1/1/1             Desg FWD 2         128.25   P2p
Te1/1/4             Root FWD 4         128.28   P2p


VLAN0099
  Spanning tree enabled protocol rstp
  Root ID    Priority    4195
             Address     6c5e.3b22.8a00
             Cost        2
             Port        25 (TenGigabitEthernet1/1/1)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32867  (priority 32768 sys-id-ext 99)
             Address     4c71.0d1a.2e00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/16            Desg FWD 4         128.16   P2p Edge
Gi1/0/17            Desg FWD 4         128.17   P2p Edge
Gi1/0/18            Desg FWD 4         128.18   P2p Edge
Gi1/0/24            Desg FWD 4         128.24   P2p
Te1/1/1             Root FWD 2         128.25   P2p
Te1/1/4             Desg FWD 4         128.28   P2p


RSB-B-SW1#show lldp neighbors
Capability codes:
    (R) Router, (B) Bridge, (T) Telephone, (C) DOCSIS Cable Device
    (W) WLAN Access Point, (P) Repeater, (S) Station, (O) Other

Device ID           Local Intf     Hold-time  Capability      Port ID
SIP-T43U            Gi1/0/1        120        B,T             805e.c0ac.4dc2
SIP-T43U            Gi1/0/2        120        B,T             805e.c028.68bc
SIP-T43U            Gi1/0/3        120        B,T             805e.c0fa.1908
axis-b8a44fad5b74   Gi1/0/9        120        S               b8a4.4fad.5b74
axis-b8a44fbedef8   Gi1/0/10       120        S               b8a4.4fbe.def8
axis-b8a44f753efd   Gi1/0/11       120        S               b8a4.4f75.3efd
axis-b8a44f912529   Gi1/0/12       120        S               b8a4.4f91.2529
axis-b8a44f6723dc   Gi1/0/13       120        S               b8a4.4f67.23dc
axis-b8a44f669591   Gi1/0/14       120        S               b8a4.4f66.9591
AP-08               Gi1/0/16       120        B,W             204c.035d.aa29
AP-10               Gi1/0/17       120        B,W             204c.0366.29ad
AP-09               Gi1/0/18       120        B,W             204c.0386.bbb5
RSB-MDF-SW1.ruralstrTe1/1/1        120        B,R             Te1/1/3
RSB-A-SW1.ruralstreeGi1/0/24       120        B               Gi1/0/48
RSB-OUT-SW1.ruralstrTe1/1/4        120        B               Gi1/0/25

Total entries displayed: 15

RSB-B-SW1#show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
  10    0030.4f6b.edf7    DYNAMIC     Te1/1/4
  10    0030.4f90.6dc6    DYNAMIC     Te1/1/4
  10    0030.4f92.1645    DYNAMIC     Te1/1/4
  10    0041.9d01.9a66    DYNAMIC     Te1/1/1
  10    0041.9d4e.ceed    DYNAMIC     Te1/1/1
  10    30cd.a75a.c2bd    DYNAMIC     Te1/1/4
  10    30cd.a787.bff3    DYNAMIC     Te1/1/1
  10    30cd.a791.a5cb    DYNAMIC     Te1/1/1
  10    30cd.a7e6.489c    DYNAMIC     Te1/1/1

… (the rest is in the original file)
```

## capture\_RSB-MDF-SW1.txt

[Open the file](inputs/capture_RSB-MDF-SW1.txt) · text, 55 KB

```
RSB-MDF-SW1#terminal length 0
RSB-MDF-SW1#show clock
09:12:40.118 EDT Sun May 17 2026

RSB-MDF-SW1#show version | include Software|uptime|image|Base
Cisco IOS XE Software, Version 17.09.05
RSB-MDF-SW1 uptime is 15 hours, 46 minutes
System image file is "flash:packages.conf"
Base Ethernet MAC Address          : 6c:5e:3b:22:8a:00

RSB-MDF-SW1#show inventory
NAME: "c92xx Stack", DESCR: "c92xx Stack"
PID: C9200L-48P-4X     , VID: V02  , SN: FJC27341A2M

NAME: "Switch 1", DESCR: "C9200L-48P-4X"
PID: C9200L-48P-4X     , VID: V02  , SN: FJC27341A2M

NAME: "Switch 1 - Power Supply A", DESCR: "Switch 1 - Power Supply A"
PID: PWR-C5-1KWAC      , VID: V01  , SN: ART2719F1SV

NAME: "Te1/1/1", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V03  , SN: AVD27090K7

NAME: "Te1/1/2", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V03  , SN: AVD27090KC

NAME: "Te1/1/3", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V03  , SN: AVD27090L1

NAME: "Te1/1/4", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V03  , SN: AVD27090L4


RSB-MDF-SW1#show running-config
Building configuration...

Current configuration : 11185 bytes
!
! Last configuration change at 08:52:31 EDT Sun May 17 2026 by rmurphy
! NVRAM config last updated at 08:55:02 EDT Sun May 17 2026 by rmurphy
!
version 17.9
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
!
hostname RSB-MDF-SW1
!
boot-start-marker
boot-end-marker
!
enable secret 9 $9$nhEmQVczB7dqsO$X.HsgL6x1il0RxkOSSvyQYwucySCt7qFm4v7pqCxkKM
!
username rmurphy privilege 15 secret 9 $9$oNguEA9um9vRx.$MsDk0DOy1rzBjKAcySWdNjoKcA7GetqxOL7kOONqf5E
no aaa new-model
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9200l-48p-4x
!
ip routing
no ip domain lookup
ip domain name ruralstreetbaking.com
!
ip dhcp excluded-address 10.24.10.1 10.24.10.99
ip dhcp excluded-address 10.24.20.1 10.24.20.99
ip dhcp excluded-address 10.24.30.1 10.24.30.99
ip dhcp excluded-address 10.24.40.1 10.24.40.20
!
ip dhcp pool OFFICE
 network 10.24.10.0 255.255.255.0
 default-router 10.24.10.1
 dns-server 10.24.10.10 9.9.9.9
 lease 8
!
ip dhcp pool VOICE
 network 10.24.20.0 255.255.255.0
 default-router 10.24.20.1
 dns-server 10.24.10.10 9.9.9.9
 option 66 ascii 10.24.20.10
 lease 8
!
ip dhcp pool PRODUCTION
 network 10.24.30.0 255.255.255.0
 default-router 10.24.30.1
 dns-server 10.24.10.10 9.9.9.9
 lease 8
!
ip dhcp pool GUEST
 network 10.24.40.0 255.255.255.0
 default-router 10.24.40.1
 dns-server 1.1.1.1 9.9.9.9
 lease 0 4
!
vtp mode transparent
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 10,20,30,40,50,99 priority 4096
lldp run
!
vlan 10
 name OFFICE
!
vlan 20
 name VOICE
!
vlan 30
 name PRODUCTION
!
vlan 40
 name GUEST
!
vlan 50
 name DOORS_ALARM
!
vlan 60
 name CAMERAS
!
vlan 99
 name MGMT
!
vlan 999
 name PARKED
!
interface Port-channel1
 description LAG A-SW1
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface GigabitEthernet1/0/1
 description PH-101 Reception
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description PH-102 Office mgr
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description PH-103 Accounts 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description PH-104 Accounts 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description PH-105 Ops mgr (C. Zhou)
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description PH-106 Sales 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description PH-107 Sales 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description PH-108 Purchasing
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description PH-109 HR / payroll
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description PH-110 Owner office
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description PH-111 Route dispatch
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description PH-112 Customer service
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description PH-113 Product dev
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description PH-114 Training room
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description PH-115 Office break room
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description PH-116 Front vestibule
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/17
 description PRN-01
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/18
 description PRN-02
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/19
 description SPARE
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/20
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/21
 description PH-117 Conference room
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/22
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/23
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/24
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/25
 description AP-01
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/26
 description AP-02
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/27
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/28
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/29
 description CAM-01
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/30
 description CAM-02
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/31
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/32
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/33
 description DC-01
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/34
 description TC-01
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/35
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/36
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/37
 description SRV01
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/38
 description SRV01-iDRAC
 switchport access vlan 99
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/39
 description NVR01
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/40
 description PBX01
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/41
 description UPS-MDF
 switchport access vlan 99
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/42
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/43
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/44
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/45
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/46
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/47
 description FW01 internal1
 no switchport
 ip address 10.24.254.2 255.255.255.252
!
interface GigabitEthernet1/0/48
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/1/1
 description UPLINK A-SW1 LAG
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
 channel-group 1 mode active
!
interface TenGigabitEthernet1/1/2
 description UPLINK A-SW1 LAG
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
 channel-group 1 mode active
!
interface TenGigabitEthernet1/1/3
 description UPLINK B-SW1
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface TenGigabitEthernet1/1/4
 description UPLINK B-SW1
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description OFFICE
 ip address 10.24.10.1 255.255.255.0
!
interface Vlan20
 description VOICE
 ip address 10.24.20.1 255.255.255.0
!
interface Vlan30
 description PRODUCTION
 ip address 10.24.30.1 255.255.255.0
!
interface Vlan40
 description GUEST
 ip address 10.24.40.1 255.255.255.0
 ip access-group GUEST-IN in
!
interface Vlan50
 description DOORS_ALARM
 ip address 10.24.50.1 255.255.255.0
!
interface Vlan60
 description CAMERAS
 ip address 10.24.60.1 255.255.255.0
!
interface Vlan99
 description MGMT
 ip address 10.24.99.1 255.255.255.0
!
ip route 0.0.0.0 0.0.0.0 10.24.254.1
!
ip access-list extended GUEST-IN
 10 permit udp any eq bootpc any eq bootps
 20 deny ip any 10.24.0.0 0.0.255.255
 30 permit ip any any
!
no ip http server
no ip http secure-server
snmp-server community Rsb-ro-2144 RO
snmp-server location Server room 104
!
line con 0
 logging synchronous
line vty 0 4
 login local
 transport input ssh
line vty 5 15
 login local
 transport input ssh
!
ntp server 129.6.15.28
!
end

RSB-MDF-SW1#show interfaces status
Port         Name               Status       Vlan       Duplex  Speed  Type
Gi1/0/1      PH-101 Reception   connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/2      PH-102 Office mgr  connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/3      PH-103 Accounts 1  connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/4      PH-104 Accounts 2  connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/5      PH-105 Ops mgr (C. connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/6      PH-106 Sales 1     connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/7      PH-107 Sales 2     connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/8      PH-108 Purchasing  connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/9      PH-109 HR / payrol connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/10     PH-110 Owner offic connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/11     PH-111 Route dispa connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/12     PH-112 Customer se connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/13     PH-113 Product dev connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/14     PH-114 Training ro connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/15     PH-115 Office brea connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/16     PH-116 Front vesti connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/17     PRN-01             connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/18     PRN-02             notconnect   10           auto   auto  10/100/1000BaseTX
Gi1/0/19     SPARE              connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/20     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/21     PH-117 Conference  connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/22     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/23     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/24     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/25     AP-01              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/26     AP-02              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/27     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/28     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/29     CAM-01             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/30     CAM-02             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/31     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/32     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/33     DC-01              connected    50         a-full  a-100  10/100/1000BaseTX
Gi1/0/34     TC-01              connected    10         a-full  a-100  10/100/1000BaseTX
Gi1/0/35     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/36     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/37     SRV01              connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/38     SRV01-iDRAC        connected    99         a-full a-1000  10/100/1000BaseTX
Gi1/0/39     NVR01              connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/40     PBX01              connected    20         a-full a-1000  10/100/1000BaseTX
Gi1/0/41     UPS-MDF            connected    99         a-full a-1000  10/100/1000BaseTX
Gi1/0/42     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/43     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/44     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/45     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/46     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/47     FW01 internal1     connected    routed     a-full a-1000  10/100/1000BaseTX
Gi1/0/48     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Te1/1/1      UPLINK A-SW1 LAG   connected    trunk        full    10G  SFP-10GBase-SR
Te1/1/2      UPLINK A-SW1 LAG   suspended    trunk        full    10G  SFP-10GBase-SR
Te1/1/3      UPLINK B-SW1       connected    trunk        full    10G  SFP-10GBase-SR
Te1/1/4      UPLINK B-SW1       notconnect   1            full    10G  SFP-10GBase-SR
Po1          LAG A-SW1          connected    trunk      a-full  a-10G  

RSB-MDF-SW1#show etherchannel summary
Flags:  D - down        P - bundled in port-channel
        I - stand-alone s - suspended
        H - Hot-standby (LACP only)
        R - Layer3      S - Layer2
        U - in use      f - failed to allocate aggregator

        M - not in use, minimum links not met
        u - unsuitable for bundling
        w - waiting to be aggregated
        d - default port

        A - formed by Auto LAG


Number of channel-groups in use: 1
Number of aggregators:           1

Group  Port-channel  Protocol    Ports
------+-------------+-----------+-----------------------------------------------
1      Po1(SU)         LACP      Te1/1/1(P)      Te1/1/2(s)

RSB-MDF-SW1#show interfaces trunk
Port         Mode             Encapsulation  Status        Native vlan
Gi1/0/25     on               802.1q         trunking      99
Gi1/0/26     on               802.1q         trunking      99
Te1/1/3      on               802.1q         trunking      1
Po1          on               802.1q         trunking      1

Port         Vlans allowed on trunk
Gi1/0/25     10,30,40,99
Gi1/0/26     10,30,40,99
Te1/1/3      10,20,30,40,50,60,99
Po1          10,20,30,40,50,60,99

Port         Vlans allowed and active in management domain
Gi1/0/25     10,30,40,99
Gi1/0/26     10,30,40,99
Te1/1/3      10,20,30,40,50,60,99
Po1          10,20,30,40,50,60,99

Port         Vlans in spanning tree forwarding state and not pruned
Gi1/0/25     10,30,40,99
Gi1/0/26     10,30,40,99
Te1/1/3      10,20,30,40,50,60,99
Po1          10,20,30,40,50,60,99

RSB-MDF-SW1#show spanning-tree

VLAN0010
  Spanning tree enabled protocol rstp
  Root ID    Priority    4106
             Address     6c5e.3b22.8a00
             This bridge is the root
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    4106  (priority 4096 sys-id-ext 10)
             Address     6c5e.3b22.8a00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------

… (the rest is in the original file)
```

## capture\_RSB-OUT-SW1.txt

[Open the file](inputs/capture_RSB-OUT-SW1.txt) · text, 24 KB

```
RSB-OUT-SW1#terminal length 0
RSB-OUT-SW1#show clock
22:58:03.561 EDT Sat May 16 2026

RSB-OUT-SW1#show version | include Software|uptime|image|Base
Cisco IOS Software, C2960X Software (C2960X-UNIVERSALK9-M), Version 15.2(7)E9, RELEASE SOFTWARE (fc4)
RSB-OUT-SW1 uptime is 1 year, 31 weeks, 4 days, 2 hours, 10 minutes
System image file is "flash:c2960x-universalk9-mz.152-7.E9.bin"
Base Ethernet MAC Address          : 00:f2:8b:41:7a:00

RSB-OUT-SW1#show inventory
NAME: "1", DESCR: "WS-C2960X-24PS-L"
PID: WS-C2960X-24PS-L  , VID: V05  , SN: FOC2013W0LT

NAME: "GigabitEthernet1/0/25", DESCR: "1000BaseLX SFP"
PID: GLC-LH-SMD          , VID: V01  , SN: AGJ1937R0QK


RSB-OUT-SW1#show running-config
Building configuration...

Current configuration : 5001 bytes
!
! Last configuration change at 22:31:47 EDT Sat May 16 2026 by rmurphy
! NVRAM config last updated at 22:33:15 EDT Sat May 16 2026 by rmurphy
!
version 15.2
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
!
hostname RSB-OUT-SW1
!
boot-start-marker
boot-end-marker
!
enable secret 9 $9$nhEmQVczB7dqsO$X.HsgL6x1il0RxkOSSvyQYwucySCt7qFm4v7pqCxkKM
!
username rmurphy privilege 15 secret 9 $9$oNguEA9um9vRx.$MsDk0DOy1rzBjKAcySWdNjoKcA7GetqxOL7kOONqf5E
no aaa new-model
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision ws-c2960x-24ps-l
!
no ip domain lookup
ip domain name ruralstreetbaking.com
!
vtp mode transparent
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
lldp run
!
vlan 10
 name OFFICE
!
vlan 20
 name VOICE
!
vlan 30
 name PRODUCTION
!
vlan 40
 name GUEST
!
vlan 50
 name DOORS_ALARM
!
vlan 60
 name CAMERAS
!
vlan 99
 name MGMT
!
vlan 999
 name PARKED
!
interface GigabitEthernet1/0/1
 description POS-1
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description POS-2
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description POS-3
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description POS-4
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description PH-128 Store counter
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description PH-129 Store back office
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description PRN-04
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description AP-11
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,30,40,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/9
 description CAM-16
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description CAM-17
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description DC-05
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/13
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/14
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/15
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/16
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/17
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/18
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/19
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/20
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/21
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/22
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/23
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/24
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/25
 description UPLINK B-SW1
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface GigabitEthernet1/0/26
 shutdown
!
interface GigabitEthernet1/0/27
 shutdown
!
interface GigabitEthernet1/0/28
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan99
 ip address 10.24.99.14 255.255.255.0
!
ip default-gateway 10.24.99.1
!
no ip http server
no ip http secure-server
snmp-server community Rsb-ro-2144 RO
snmp-server location Outlet store back office
!
line con 0
 logging synchronous
line vty 0 4
 login local
 transport input ssh
line vty 5 15
 login local
 transport input ssh
!
ntp server 10.24.99.1
!
end

RSB-OUT-SW1#show interfaces status
Port         Name               Status       Vlan       Duplex  Speed  Type
Gi1/0/1      POS-1              connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/2      POS-2              connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/3      POS-3              connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/4      POS-4              notconnect   10           auto   auto  10/100/1000BaseTX
Gi1/0/5      PH-128 Store count connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/6      PH-129 Store back  connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/7      PRN-04             connected    10         a-full a-1000  10/100/1000BaseTX
Gi1/0/8      AP-11              connected    trunk      a-full a-1000  10/100/1000BaseTX
Gi1/0/9      CAM-16             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/10     CAM-17             connected    60         a-full a-1000  10/100/1000BaseTX
Gi1/0/11     DC-05              connected    50         a-full  a-100  10/100/1000BaseTX
Gi1/0/12     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/13     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/14     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/15     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/16     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/17     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/18     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/19     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/20     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/21     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/22     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/23     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/24     SPARE              disabled     999          auto   auto  10/100/1000BaseTX
Gi1/0/25     UPLINK B-SW1       connected    trunk      a-full a-1000  1000BaseLX SFP
Gi1/0/26                        disabled     1            auto   auto  Not Present
Gi1/0/27                        disabled     1            auto   auto  Not Present
Gi1/0/28                        disabled     1            auto   auto  Not Present

RSB-OUT-SW1#show interfaces trunk
Port         Mode             Encapsulation  Status        Native vlan
Gi1/0/8      on               802.1q         trunking      99
Gi1/0/25     on               802.1q         trunking      1

Port         Vlans allowed on trunk
Gi1/0/8      10,30,40,99
Gi1/0/25     10,20,30,40,50,60,99

Port         Vlans allowed and active in management domain
Gi1/0/8      10,30,40,99
Gi1/0/25     10,20,30,40,50,60,99

Port         Vlans in spanning tree forwarding state and not pruned
Gi1/0/8      10,30,40,99
Gi1/0/25     10,20,30,40,50,60,99

RSB-OUT-SW1#show spanning-tree

VLAN0010
  Spanning tree enabled protocol rstp
  Root ID    Priority    4106
             Address     6c5e.3b22.8a00
             Cost        6
             Port        25 (GigabitEthernet1/0/25)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32778  (priority 32768 sys-id-ext 10)
             Address     00f2.8b41.7a00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/1             Desg FWD 4         128.1    P2p Edge
Gi1/0/2             Desg FWD 4         128.2    P2p Edge
Gi1/0/3             Desg FWD 4         128.3    P2p Edge
Gi1/0/5             Desg FWD 4         128.5    P2p Edge
Gi1/0/6             Desg FWD 4         128.6    P2p Edge
Gi1/0/7             Desg FWD 4         128.7    P2p Edge
Gi1/0/8             Desg FWD 4         128.8    P2p Edge
Gi1/0/25            Root FWD 4         128.25   P2p


VLAN0020
  Spanning tree enabled protocol rstp
  Root ID    Priority    4116
             Address     6c5e.3b22.8a00
             Cost        6
             Port        25 (GigabitEthernet1/0/25)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32788  (priority 32768 sys-id-ext 20)
             Address     00f2.8b41.7a00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/5             Desg FWD 4         128.5    P2p Edge
Gi1/0/6             Desg FWD 4         128.6    P2p Edge
Gi1/0/25            Root FWD 4         128.25   P2p


VLAN0030
  Spanning tree enabled protocol rstp
  Root ID    Priority    4126
             Address     6c5e.3b22.8a00
             Cost        6
             Port        25 (GigabitEthernet1/0/25)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32798  (priority 32768 sys-id-ext 30)
             Address     00f2.8b41.7a00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/8             Desg FWD 4         128.8    P2p Edge
Gi1/0/25            Root FWD 4         128.25   P2p


VLAN0040
  Spanning tree enabled protocol rstp
  Root ID    Priority    4136
             Address     6c5e.3b22.8a00
             Cost        6
             Port        25 (GigabitEthernet1/0/25)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32808  (priority 32768 sys-id-ext 40)
             Address     00f2.8b41.7a00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/8             Desg FWD 4         128.8    P2p Edge
Gi1/0/25            Root FWD 4         128.25   P2p


VLAN0050
  Spanning tree enabled protocol rstp
  Root ID    Priority    4146
             Address     6c5e.3b22.8a00
             Cost        6
             Port        25 (GigabitEthernet1/0/25)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32818  (priority 32768 sys-id-ext 50)
             Address     00f2.8b41.7a00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/11            Desg FWD 19        128.11   P2p Edge
Gi1/0/25            Root FWD 4         128.25   P2p


VLAN0060
  Spanning tree enabled protocol rstp
  Root ID    Priority    32828
             Address     00f2.8b41.7a00
             This bridge is the root
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32828  (priority 32768 sys-id-ext 60)
             Address     00f2.8b41.7a00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/9             Desg FWD 4         128.9    P2p Edge
Gi1/0/10            Desg FWD 4         128.10   P2p Edge
Gi1/0/25            Desg FWD 4         128.25   P2p


VLAN0099
  Spanning tree enabled protocol rstp
  Root ID    Priority    4195
             Address     6c5e.3b22.8a00
             Cost        6
             Port        25 (GigabitEthernet1/0/25)
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec

  Bridge ID  Priority    32867  (priority 32768 sys-id-ext 99)
             Address     00f2.8b41.7a00
             Hello Time   2 sec  Max Age 20 sec  Forward Delay 15 sec
             Aging Time  300 sec

Interface           Role Sts Cost      Prio.Nbr Type
------------------- ---- --- --------- -------- --------------------------------
Gi1/0/8             Desg FWD 4         128.8    P2p Edge
Gi1/0/25            Root FWD 4         128.25   P2p


RSB-OUT-SW1#show lldp neighbors
Capability codes:
    (R) Router, (B) Bridge, (T) Telephone, (C) DOCSIS Cable Device
    (W) WLAN Access Point, (P) Repeater, (S) Station, (O) Other

Device ID           Local Intf     Hold-time  Capability      Port ID
SIP-T43U            Gi1/0/5        120        B,T             805e.c027.482f
SIP-T43U            Gi1/0/6        120        B,T             805e.c025.1840
AP-11               Gi1/0/8        120        B,W             204c.030f.740f
axis-b8a44fd4ee02   Gi1/0/9        120        S               b8a4.4fd4.ee02
axis-b8a44ffbf2cb   Gi1/0/10       120        S               b8a4.4ffb.f2cb
RSB-B-SW1.ruralstreeGi1/0/25       120        B               Te1/1/4

Total entries displayed: 6

RSB-OUT-SW1#show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
  10    0030.4f6b.edf7    DYNAMIC     Gi1/0/3
  10    0030.4f90.6dc6    DYNAMIC     Gi1/0/1
  10    0030.4f92.1645    DYNAMIC     Gi1/0/2
  10    0041.9d01.9a66    DYNAMIC     Gi1/0/25
  10    0041.9d4e.ceed    DYNAMIC     Gi1/0/25
  10    30cd.a75a.c2bd    DYNAMIC     Gi1/0/7
  10    30cd.a787.bff3    DYNAMIC     Gi1/0/25
  10    30cd.a791.a5cb    DYNAMIC     Gi1/0/25
  10    30cd.a7e6.489c    DYNAMIC     Gi1/0/25
  10    3c52.8208.af70    DYNAMIC     Gi1/0/25
  10    3c52.821e.65be    DYNAMIC     Gi1/0/25
  10    3c52.822e.6ab8    DYNAMIC     Gi1/0/25
  10    3c52.8242.a985    DYNAMIC     Gi1/0/25
  10    3c52.8250.47e9    DYNAMIC     Gi1/0/25
  10    3c52.8258.e5c4    DYNAMIC     Gi1/0/25
  10    3c52.826b.62f8    DYNAMIC     Gi1/0/25
  10    3c52.8279.f4f6    DYNAMIC     Gi1/0/25
  10    3c52.827b.7112    DYNAMIC     Gi1/0/25
  10    3c52.8284.a15d    DYNAMIC     Gi1/0/25
  10    3c52.8291.359b    DYNAMIC     Gi1/0/25
  10    3c52.8296.5542    DYNAMIC     Gi1/0/25
  10    3c52.82a7.7d2c    DYNAMIC     Gi1/0/25
  10    3c52.82a8.3330    DYNAMIC     Gi1/0/25
  10    3c52.82b0.8de9    DYNAMIC     Gi1/0/25
  10    3c52.82bd.4e00    DYNAMIC     Gi1/0/25
  10    3c52.82c5.f3ad    DYNAMIC     Gi1/0/25
  10    3c52.82d2.d320    DYNAMIC     Gi1/0/25
  10    3c52.82d3.f265    DYNAMIC     Gi1/0/25
  10    3c52.82d4.a709    DYNAMIC     Gi1/0/25
  10    3c52.82d8.57c2    DYNAMIC     Gi1/0/6
  10    3c52.82eb.f99e    DYNAMIC     Gi1/0/25
  10    3c52.82ee.39f3    DYNAMIC     Gi1/0/25
  10    6c5e.3b22.8a41    DYNAMIC     Gi1/0/25
  10    d094.668b.4714    DYNAMIC     Gi1/0/25
  20    0015.655a.c924    DYNAMIC     Gi1/0/25
  20    6c5e.3b22.8a42    DYNAMIC     Gi1/0/25
  20    805e.c025.1840    DYNAMIC     Gi1/0/6
  20    805e.c027.482f    DYNAMIC     Gi1/0/5
  20    805e.c028.68bc    DYNAMIC     Gi1/0/25
  20    805e.c042.0eba    DYNAMIC     Gi1/0/25
  20    805e.c04e.40fa    DYNAMIC     Gi1/0/25
  20    805e.c04e.711a    DYNAMIC     Gi1/0/25
  20    805e.c062.bc12    DYNAMIC     Gi1/0/25
  20    805e.c062.f5f1    DYNAMIC     Gi1/0/25
  20    805e.c063.b7d6    DYNAMIC     Gi1/0/25
  20    805e.c064.10ec    DYNAMIC     Gi1/0/25
  20    805e.c075.0077    DYNAMIC     Gi1/0/25
  20    805e.c077.9ba9    DYNAMIC     Gi1/0/25
  20    805e.c088.0213    DYNAMIC     Gi1/0/25
  20    805e.c08c.3e29    DYNAMIC     Gi1/0/25
  20    805e.c0ac.4dc2    DYNAMIC     Gi1/0/25
  20    805e.c0ad.d8fb    DYNAMIC     Gi1/0/25
  20    805e.c0b6.1147    DYNAMIC     Gi1/0/25
  20    805e.c0bc.15d4    DYNAMIC     Gi1/0/25
  20    805e.c0c5.9b16    DYNAMIC     Gi1/0/25
  20    805e.c0d3.31ee    DYNAMIC     Gi1/0/25
  20    805e.c0d8.3220    DYNAMIC     Gi1/0/25
  20    805e.c0dd.27f3    DYNAMIC     Gi1/0/25
  20    805e.c0df.e838    DYNAMIC     Gi1/0/25
  20    805e.c0e9.e8ff    DYNAMIC     Gi1/0/25
  20    805e.c0ec.9c14    DYNAMIC     Gi1/0/25
  20    805e.c0ef.c0fd    DYNAMIC     Gi1/0/25
  20    805e.c0f2.c494    DYNAMIC     Gi1/0/25
  20    805e.c0f3.5703    DYNAMIC     Gi1/0/25
  20    805e.c0fa.1908    DYNAMIC     Gi1/0/25
  30    0090.e805.03f7    DYNAMIC     Gi1/0/25
  30    0090.e86f.7912    DYNAMIC     Gi1/0/25
  30    0090.e8eb.c0f5    DYNAMIC     Gi1/0/25
  30    0090.e8ee.99d3    DYNAMIC     Gi1/0/25
  30    0090.e8f6.d4aa    DYNAMIC     Gi1/0/25
  30    4083.de3d.a2d0    DYNAMIC     Gi1/0/25
  30    4083.de42.412e    DYNAMIC     Gi1/0/25
  30    4083.de92.5145    DYNAMIC     Gi1/0/25
  30    4083.dea1.888a    DYNAMIC     Gi1/0/25
  30    4083.dea9.aa9d    DYNAMIC     Gi1/0/25
  30    4083.dec8.60c6    DYNAMIC     Gi1/0/25
  30    4083.dec9.828d    DYNAMIC     Gi1/0/25
  30    4083.dee3.2ed7    DYNAMIC     Gi1/0/25
  30    5c88.1635.6e20    DYNAMIC     Gi1/0/25
  30    5c88.1646.796c    DYNAMIC     Gi1/0/25
  30    5c88.1677.a7bc    DYNAMIC     Gi1/0/25
  30    5c88.167d.b0f4    DYNAMIC     Gi1/0/25
  30    5c88.169f.afdc    DYNAMIC     Gi1/0/25
  30    5c88.16fd.935d    DYNAMIC     Gi1/0/25
  30    6c5e.3b22.8a43    DYNAMIC     Gi1/0/25
  30    ac3f.a436.28eb    DYNAMIC     Gi1/0/25
  30    ac3f.a45a.337d    DYNAMIC     Gi1/0/25

… (the rest is in the original file)
```
