# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Nawiliwili\_cutover\_procedure.docx

[Open the file](output/1_Nawiliwili_cutover_procedure.docx) · Word document, 388 KB

New router, new main switch and new Kaiwi line. Issue 1, 12 November 2026. Māmala Radio & Data LLC.

#### 1. The job on two pages

| **The night**   | **Saturday 21 November 2026, start 2130. Planned finish 2325.** Everything must be proved, or put back and proved, by **0045 Sunday**.                               |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Who**         | **Selam**: hands on site. **Vincent**: at the hub in Honolulu. **Lori Pena**: on the local console from 2115 until released. **Dispatch**: test calls from Honolulu. |
| **Who decides** | **Vincent** says go, stop or put back. If Vincent wants to leave this plan he rings Janet. If Selam loses Vincent, go no further than the next Stop point.           |
| **Times**       | All times here are Hawaii time. Kaiwi’s paperwork is in UTC (Hawaii time plus 10 hours).                                                                             |

**How it works.** We do not take the old boxes out first. The new boxes go into two empty slots and run beside the old ones. On the night the leads move across a few at a time. The local console keeps both radios throughout, except for one break of about two minutes. Any step can be undone by putting a lead back where it was.

There are three **Stop points**. At each one the whole site works and it is safe to finish for the night.

| **Stop point** | **What is in use**                               | **Can it stay like that?**                                                                   |
|----------------|--------------------------------------------------|----------------------------------------------------------------------------------------------|
| **Stop 1**     | Old router, old line, old switch. Same as today. | Only until **midnight at the end of Sunday 29 November**, when Kaiwi turns the old line off. |
| **Stop 2**     | New router, new line, **old switch**.            | Yes, for as long as we like. This is why the router goes first.                              |
| **Stop 3**     | New router, new line, new switch.                | Yes. This is the finish.                                                                     |

(picture)

(picture)

##### The evening

[TABLE]

##### Phone numbers

| **Who**                          | **Number**                               | **Note**                                                                                                                                 |
|----------------------------------|------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| **Selam, in the equipment room** | **808-555-0163**                         | Huleia dock office cordless handset. **Not x4401 or x4402: both go dead when the router or switch moves.** No mobile signal at the rack. |
| Selam, mobile                    | 808-555-0106                             | Works only at the gate, which locks behind you after 1900. Code on the key tag.                                                          |
| **Vincent**                      | **808-555-0104**                         | Hub. Selam tests at 2045, rings again at 2120, and the line stays open.                                                                  |
| Dispatch (Andrea Butler)         | 808-555-0100                             | All hours                                                                                                                                |
| Lori Pena, local console         | 808-555-0165                             |                                                                                                                                          |
| William Willis, port captain     | 808-555-0161                             | Asked to be rung on the day                                                                                                              |
| Janet Hart / Donna Rivera        | 808-555-0101 / 0102                      | Only these two can ask Kaiwi for a port clear                                                                                            |
| Kaiwi NOC                        | 808-555-0144                             | Faults at all hours. Account 20-1187, new line **KIF-ED-41183**                                                                          |
| Aliomanu Agency, duty phone      | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Donna to supply by Wed 18 Nov                                                                                                            |
| Interisland Barge, duty phone    | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Donna to supply by Wed 18 Nov                                                                                                            |

#### 2. Rules for the job

##### Limits we signed up to

| **What**                                | **Limit**                                                                                                                                                    | **Where we plan to be** |
|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| Honolulu cut off from the site’s radios | 60 minutes in total for the night, including any putting back                                                                                                | About 10 minutes        |
| Local console cut off from the radios   | 5 minutes at a time, 10 minutes in total for the night                                                                                                       | About 2 minutes, once   |
| Operator                                | Lori must be at the local console whenever Honolulu is cut off                                                                                               | On watch 2115 to finish |
| Ship movements                          | No work from 2 hours before until 1 hour after a **Class A** movement in Nāwiliwili: any ship with a pilot, or any tank barge without a gas free certificate | 2130 to 0045 is clear   |
| Test calls                              | Ch 10 or Ch 14, on the channel being tested. **Never Ch 16.** Say “**WRMR 814**” at the start and end of each set of tests                                   |                         |

##### Things that will hurt us

1.  **White Kaiwi box, port UNI-1: nothing goes in it except the new router’s first port, Gi0/0/0.** No laptop, no tester, not the old router. The port remembers the first thing plugged into it and silently ignores everything else. Only Kaiwi can clear it, on weekdays, with a full business day’s notice.

2.  **The new switch must not touch the old switch or the hut fibre until file 01 has been run and checked.** As bagged on 5 November it carries a newer VLAN list left over from Hilo. It would wipe AIS and cameras off the hut switch within seconds.

3.  **The loose end of lead N1 goes nowhere before step C16.** It puts a second router on the site’s addresses.

4.  **The old router and old switch stay powered on until step C43.** They are the way back.

5.  **On the hub, never type** **clear ip nhrp** **without the address after it.** It would drop all six sites.

6.  **Look at the prompt before every paste.** If it is not the one in the step, stop.

7.  **One lead at a time.** Wait for what you should see before you touch the next one.

8.  **Nobody goes into the RF hut.** This job has no work in there.

#### 3. Files, logging in and pasting

The files are in the folder **2_command_files**. The first digit of the name is the stage. Files starting 9 are only for putting things back. The top of each file repeats the box, the person, the time and the prompt.

| **File (all end in .txt)**                             | **Goes into** | **Who**             | **Step** |
|--------------------------------------------------------|---------------|---------------------|----------|
| **01_SHOP_NEW-SWITCH_fix-vlans-temporary-name**        | New switch    | Vincent, shop       | A3       |
| **02_SHOP_NEW-ROUTER_test-identity**                   | New router    | Vincent, shop       | A5       |
| **03_FRIDAY-ONLY-IF-TOLD_NEW-ROUTER_borrowed-address** | New router    | Selam, only if told | B9       |
| **11_STAGE-1_HUT-SWITCH_protect-vlans**                | Hut switch    | Vincent, remote     | C11      |
| **12_STAGE-1_OLD-SWITCH_ready-for-tie**                | Old switch    | Vincent, remote     | C12      |
| **21_STAGE-2_HUB_forget-old-router**                   | Hub router    | Vincent             | C17      |
| **22_STAGE-2_NEW-ROUTER_go-live**                      | New router    | Selam, console      | C18      |
| **51_STAGE-5_NEW-SWITCH_final-name**                   | New switch    | Selam, console      | C39      |
| **52_STAGE-5_NEW-ROUTER_final-save**                   | New router    | Selam, console      | C41, E2  |
| **91_BACK-OUT_HUB_forget-new-router**                  | Hub router    | Vincent             | R3       |
| **92_BACK-OUT_NEW-ROUTER_back-to-test-identity**       | New router    | Selam, console      | R7       |
| **93_BACK-OUT_NEW-SWITCH_temporary-name**              | New switch    | Selam, console      | F2       |
| **94_BACK-OUT_OLD-SWITCH_link-port-off**               | Old switch    | Vincent, remote     | E1, S6   |

##### Logging in on a console lead

- Serial program at 9600, 8 data bits, no parity, 1 stop bit. Press Enter. Wait for **Username:**

- Username **fieldtech**. The password is in the envelope with the site key.

- The prompt must end in **\#**. **If it ends in** **\>** **type** **enable** **and give the enable password**, also in the envelope. The switches do this. The routers should not.

##### Pasting a file

- Open the file in Notepad. Check the FILE line at the top against the step.

- Press Enter on the console and read the prompt.

- Select all, copy, and paste into the serial window. Let it finish. Lines starting with **!** are notes and do nothing.

- A line marked **% Invalid input** means something was refused. Read it to Vincent before going on. Other messages scrolling past are normal.

#### 4. Part A. In the shop, before Selam flies

Vincent, Friday 13 to Wednesday 18 November. The three earlier bench runs tested a straight swap. This is a different method, so these files and the side-by-side arrangement must be run through once on the bench. **The boxes do not fly until every line here is initialled.**

[TABLE]

##### Packing

| **In the cabin with Selam**                                             | **✓** | **Checked baggage**                                                                                  | **✓** |
|-------------------------------------------------------------------------|-------|------------------------------------------------------------------------------------------------------|-------|
| New router C8200L (the one item the job cannot do without)              |       | New switch C9200L, padded, spare bag for the return                                                  |       |
| 2 multimode SFPs (one is fitted in the new switch)                      |       | 2 C13 power leads, rack screws                                                                       |       |
| Laptop, charger, 2 console leads, 1 USB stick (Vincent keeps the other) |       | 6 blue 3 ft leads, 1 lead 15 ft                                                                      |       |
| Envelope, site key, rack key 2, gate code                               |       | Label tape, velcro, torch, wrist strap                                                               |       |
| This procedure on paper, 2 copies. Kaiwi’s reply                        |       | Fibre cleaner and dust caps                                                                          |       |
| Handheld VHF with Ch 10 and Ch 14                                       |       | **Folding stool or small table for the laptop.** The space on top of the CCTV recorder will be taken |       |

#### 5. Part B. On Kauaʻi, Friday 20 November, 1300 to 1530

After the Port Allen antenna. Nothing here touches anything in service, so no permission or ship check is needed. **Be at step B8 by 1400.** If Kaiwi’s port is not right, Kaiwi’s desk shuts at 1600 and stays shut until Monday.

[TABLE]

#### 6. Part C. The night, Saturday 21 November

##### Before the start

[TABLE]

| **Movement on the printed list**         | **Printed** | **Class A?**            | **What it means**                     | **Time now** |
|------------------------------------------|-------------|-------------------------|---------------------------------------|--------------|
| PACIFIC LEHUA leaves (pilot)             | 2030        | Yes                     | Start no earlier than one hour after  |              |
| LAWAI 20 to drydock slip (gas free)      | 2230        | No, if certificate held | If **not** held: no work 2030 to 2330 |              |
| KOOLAU 340 leaves (deck barge, no pilot) | 2310        | No                      |                                       |              |
| MANA 55 arrives (loaded tank barge)      | 0245 Sun    | Yes                     | Finish two hours before               |              |
| Anything new:                            |             |                         |                                       |              |

[TABLE]

##### Stage 1. Get the two live switches ready (planned 2130, 10 minutes)

| **Step** | **Who** | **Do this**                                                                                                | **You should see**                                                 | **Time** | **Initials** |
|----------|---------|------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|----------|--------------|
| C10      | Vincent | Work starts. Tell dispatch. Write the time.                                                                | Start time                                                         |          |              |
| C11      | Vincent | Log in to the **hut switch**, 10.14.10.4. Paste file **11**. If the list is right, type **write memory**.  | Transparent, 11 VLANs, 10 20 30 40 50 999 all listed               |          |              |
| C12      | Vincent | Log in to the **old switch**, 10.14.10.2. Paste file **12**. Then **show ip igmp snooping querier detail** | VLAN 30 admin Enabled, operational **Non-Querier** (right for now) |          |              |
| C13      | Lori    | Both radios still good on Console 1?                                                                       | Yes                                                                |          |              |

##### Stage 2. Router and line (planned 2140, 25 minutes)

| **Turn-back rule.** If step C19 is not good **10 minutes after the grey lead comes out**, stop and do **Back-out R** (section 7). That gives Honolulu its radios back in about 5 more minutes. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

[TABLE]

##### Stage 3. Switch (planned 2205, 45 minutes)

| **Fibre rule (step C28).** If Lori cannot hear both radios **3 minutes after the fibre comes out of the old switch**, put it straight back in old port 25. That keeps the break under 5 minutes. One more try is allowed, with the fibre ends cleaned and the spare SFP, if the local total so far is under 5 minutes. If that fails too, put it back and do **Back-out S**. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

[TABLE]

##### Stage 4. Check list (planned 2250, 20 minutes)

[TABLE]

##### Stage 5. Final name, save, old boxes off (planned 2310, 15 minutes)

[TABLE]

##### If the night ends at Stop 2

| **Step** | **Who** | **Do this**                                                                                                                          | **You should see**         | **Time** | **Initials** |
|----------|---------|--------------------------------------------------------------------------------------------------------------------------------------|----------------------------|----------|--------------|
| E1       | Vincent | Check the LINK lead is out. Paste file **94** on the **old switch**.                                                                 | Port 24 disabled           |          |              |
| E2       | Selam   | Paste file **52** on **A**.                                                                                                          | **\[OK\]**                 |          |              |
| E3       | All     | Check list, section 10. Then a last radio check as C42.                                                                              | Proved at \_\_\_\_\_\_\_\_ |          |              |
| E4       | Selam   | Old **router**: power off, leave in the rack. **Old switch stays on and in use.** New switch stays on, with nothing plugged into it. |                            |          |              |
| E5       | Vincent | Do C44. Tell Janet the switch is still to do. There is no carrier deadline on it.                                                    |                            |          |              |

##### Log of breaks

| **Break**                                                      | **Out (time)** | **Back (time)** | **Honolulu cut off, min** | **Local console cut off, min** |
|----------------------------------------------------------------|----------------|-----------------|---------------------------|--------------------------------|
| Grey lead out to radio check good (C15 to C21)                 |                |                 |                           | none expected                  |
| Fibre move (C28 to C29)                                        |                |                 |                           |                                |
| Fibre, second try if used                                      |                |                 |                           |                                |
| N1 to new switch (C32)                                         |                |                 |                           | none                           |
| Back-out, if used                                              |                |                 |                           |                                |
| Other                                                          |                |                 |                           |                                |
| **Total. Limits: Honolulu 60, local console 10 (5 at a time)** |                |                 |                           |                                |
| Voice logger gap (C23). Over 30 minutes: tell Donna            |                |                 |                           |                                |

#### 7. If something looks wrong, and going back

##### 7.1 First aid

[TABLE]

##### 7.2 Which way back


… (the rest is in the original file)

## 2\_command\_files/01\_SHOP\_NEW-SWITCH\_fix-vlans-temporary-name.txt

[Open the file](output/2_command_files/01_SHOP_NEW-SWITCH_fix-vlans-temporary-name.txt) · text, 2 KB

```
! ==================================================================
! FILE    01_SHOP_NEW-SWITCH_fix-vlans-temporary-name.txt
! BOX     New main switch, C9200L, s/n JAE26410XTB
! WHO     Vincent
! WHEN    Shop, step A3
! HOW     Console, paste whole file
! PROMPT  Must read  NWW-SW1#  before you paste. If not, STOP.
! ==================================================================
configure terminal
! stop this switch sharing its old Hilo VLAN list with the hut switch
vtp mode transparent
vlan 10
 name MGMT
vlan 20
 name OFFICE-VOICE
vlan 30
 name RADIO
! VLANs 40 and 50 are missing from this switch as bagged on 5 Nov
vlan 40
 name AIS
vlan 50
 name CCTV
vlan 999
 name UNUSED
exit
! temporary name and address, so it can run beside the old switch
hostname NWW-SW1-NEW
interface Vlan10
 ip address 10.14.10.3 255.255.255.0
exit
! keeps the local console hearing both radios if the router is away (stays for good)
ip igmp snooping vlan 30 querier address 10.14.30.2
ip igmp snooping vlan 30 querier timer expiry 90
ip igmp snooping vlan 30 querier
! port 24 is the temporary link to the old switch
interface GigabitEthernet1/0/24
 description TEMPORARY link to old switch port 24
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50
 switchport mode trunk
 switchport nonegotiate
 no shutdown
exit
line con 0
 exec-timeout 240 0
exit
! login key for remote access. If asked to replace an existing key, answer no
crypto key generate rsa general-keys label MRD-SSH modulus 2048
ip ssh rsa keypair-name MRD-SSH
end
write memory
! ------------------------------------------------------------------
! AFTER   Prompt changes to NWW-SW1-NEW#
!         show vtp status  : Transparent, revision 0, 11 VLANs
!         show vlan brief  : 10 20 30 40 50 999 all active
!         show ip ssh      : SSH Enabled
! END OF FILE
```

## 2\_command\_files/02\_SHOP\_NEW-ROUTER\_test-identity.txt

[Open the file](output/2_command_files/02_SHOP_NEW-ROUTER_test-identity.txt) · text, 1 KB

```
! ==================================================================
! FILE    02_SHOP_NEW-ROUTER_test-identity.txt
! BOX     New router, C8200L, s/n FGL2716L0KD
! WHO     Vincent
! WHEN    Shop, step A5
! HOW     Console, paste whole file. No network leads in the router
! PROMPT  Must read  NWW-R1#  before you paste. If not, STOP.
! ==================================================================
configure terminal
hostname NWW-R1-NEW
! LAN side stays off until the night
interface GigabitEthernet0/0/1
 shutdown
interface Tunnel0
 shutdown
interface Loopback0
 ip address 10.255.255.240 255.255.255.255
router ospf 1
 router-id 10.255.255.240
interface Tunnel0
 ip address 10.250.0.240 255.255.255.0
exit
line con 0
 exec-timeout 240 0
exit
! login key for remote access. If asked to replace an existing key, answer no
crypto key generate rsa general-keys label MRD-SSH modulus 2048
ip ssh rsa keypair-name MRD-SSH
end
clear ip ospf 1 process
yes
configure terminal
interface Tunnel0
 no shutdown
end
write memory
! ------------------------------------------------------------------
! AFTER   Prompt changes to NWW-R1-NEW#
!         show ip ospf | include ID        : 10.255.255.240
!         show ip interface brief          : Tunnel0 10.250.0.240,
!                                            Gi0/0/1 administratively down
!         show ip ssh                      : SSH Enabled
! END OF FILE
```

## 2\_command\_files/03\_FRIDAY-ONLY-IF-TOLD\_NEW-ROUTER\_borrowed-address.txt

[Open the file](output/2_command_files/03_FRIDAY-ONLY-IF-TOLD_NEW-ROUTER_borrowed-address.txt) · text, 1 KB

```
! ==================================================================
! FILE    03_FRIDAY-ONLY-IF-TOLD_NEW-ROUTER_borrowed-address.txt
! BOX     New router, C8200L, s/n FGL2716L0KD
! WHO     Selam, ONLY if Vincent says so and Janet has agreed
! WHEN    Friday 20 Nov, step B9
! HOW     Console, paste whole file
! PROMPT  Must read  NWW-R1-NEW#  before you paste. If not, STOP.
! ==================================================================
! Stop-gap if Kaiwi has not cleared the port. The new router shows Kaiwi the
! address of our own loan unit MRD-0093, which is the one the port is holding.
! Take it out again only after Kaiwi has confirmed a Port Security Clear.
configure terminal
interface GigabitEthernet0/0/0
 mac-address 7c21.0e4a.19b0
end
write memory
! ------------------------------------------------------------------
! AFTER   ping 172.20.114.5   : !!!!!
!         Vincent: log it, and ask Kaiwi to clear the port properly.
! END OF FILE
```

## 2\_command\_files/11\_STAGE-1\_HUT-SWITCH\_protect-vlans.txt

[Open the file](output/2_command_files/11_STAGE-1_HUT-SWITCH_protect-vlans.txt) · text, 1 KB

```
! ==================================================================
! FILE    11_STAGE-1_HUT-SWITCH_protect-vlans.txt
! BOX     Hut switch NWW-SW2, 10.14.10.4
! WHO     Vincent, from Honolulu by SSH
! WHEN    The night, Stage 1
! HOW     Paste whole file
! PROMPT  Must read  NWW-SW2#  before you paste. If not, STOP.
! ==================================================================
! Freezes the VLAN list the hut switch has now. Nothing stops working.
configure terminal
vtp mode transparent
end
show vtp status
show vlan brief
! ------------------------------------------------------------------
! AFTER   show vtp status  : Transparent, 11 VLANs
!         show vlan brief  : 10 20 30 40 50 999 all listed
!         If both are right, type:  write memory
!         If a VLAN is missing: do not save, do not go on. Go to section 7.
! END OF FILE
```

## 2\_command\_files/12\_STAGE-1\_OLD-SWITCH\_ready-for-tie.txt

[Open the file](output/2_command_files/12_STAGE-1_OLD-SWITCH_ready-for-tie.txt) · text, 1 KB

```
! ==================================================================
! FILE    12_STAGE-1_OLD-SWITCH_ready-for-tie.txt
! BOX     Old main switch NWW-SW1, WS-C3560X, 10.14.10.2
! WHO     Vincent, from Honolulu by SSH
! WHEN    The night, Stage 1
! HOW     Paste whole file
! PROMPT  Must read  NWW-SW1#   (old switch)  before you paste. If not, STOP.
! ==================================================================
configure terminal
! keeps the local console hearing both radios while the router is away
ip igmp snooping vlan 30 querier address 10.14.30.3
ip igmp snooping vlan 30 querier timer expiry 90
ip igmp snooping vlan 30 querier
! port 24 is the temporary link to the new switch
interface GigabitEthernet0/24
 description TEMPORARY link to new switch port 24
 switchport access vlan 999
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50
 switchport mode trunk
 switchport nonegotiate
 no shutdown
end
write memory
! ------------------------------------------------------------------
! AFTER   show ip igmp snooping querier detail
!            VLAN 30: admin state Enabled, operational state Non-Querier
!            (Non-Querier is right while the old router is still there)
!         show interfaces Gi0/24 status : notconnect until the link lead goes in
! END OF FILE
```

## 2\_command\_files/21\_STAGE-2\_HUB\_forget-old-router.txt

[Open the file](output/2_command_files/21_STAGE-2_HUB_forget-old-router.txt) · text, 1 KB

```
! ==================================================================
! FILE    21_STAGE-2_HUB_forget-old-router.txt
! BOX     Hub router HNL-R1, Honolulu
! WHO     Vincent
! WHEN    The night, Stage 2, only after Selam says "grey lead out"
! HOW     Paste whole file
! PROMPT  Must read  HNL-R1#  before you paste. If not, STOP.
! ==================================================================
! The hub holds 10.250.0.14 against the old line for up to 2 hours and will
! refuse the new line until this is cleared.
! NEVER type "clear ip nhrp" without the address. That drops every site.
clear ip nhrp 10.250.0.14
show ip nhrp 10.250.0.14
! ------------------------------------------------------------------
! AFTER   No entry, or once the new router is up:
!         NBMA address: 172.20.114.6
!         If it still shows 172.20.14.2 the old router is still connected.
! END OF FILE
```

## 2\_command\_files/22\_STAGE-2\_NEW-ROUTER\_go-live.txt

[Open the file](output/2_command_files/22_STAGE-2_NEW-ROUTER_go-live.txt) · text, 1 KB

```
! ==================================================================
! FILE    22_STAGE-2_NEW-ROUTER_go-live.txt
! BOX     New router, C8200L, s/n FGL2716L0KD
! WHO     Selam
! WHEN    The night, Stage 2, only when Vincent says "hub clear"
! HOW     Console, paste whole file
! PROMPT  Must read  NWW-R1-NEW#  before you paste. If not, STOP.
! ==================================================================
configure terminal
hostname NWW-R1
interface Tunnel0
 shutdown
interface Loopback0
 ip address 10.255.255.14 255.255.255.255
router ospf 1
 router-id 10.255.255.14
interface Tunnel0
 ip address 10.250.0.14 255.255.255.0
interface GigabitEthernet0/0/1
 no shutdown
end
clear ip ospf 1 process
yes
configure terminal
interface Tunnel0
 no shutdown
end
! ------------------------------------------------------------------
! AFTER   Prompt changes to NWW-R1#
!         show ip ospf | include ID        : 10.255.255.14
!         show ip ospf neighbor            : 10.255.255.1  FULL  (within 2 min)
!         NOT SAVED YET. The procedure says when to type  write memory
! END OF FILE
```

## 2\_command\_files/51\_STAGE-5\_NEW-SWITCH\_final-name.txt

[Open the file](output/2_command_files/51_STAGE-5_NEW-SWITCH_final-name.txt) · text, 1 KB

```
! ==================================================================
! FILE    51_STAGE-5_NEW-SWITCH_final-name.txt
! BOX     New main switch, C9200L, s/n JAE26410XTB
! WHO     Selam
! WHEN    The night, Stage 5, only after the link lead is out
! HOW     Console, paste whole file
! PROMPT  Must read  NWW-SW1-NEW#  before you paste. If not, STOP.
! ==================================================================
configure terminal
! port 24 goes back to unused
default interface GigabitEthernet1/0/24
interface GigabitEthernet1/0/24
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
! the address the old switch had
interface Vlan10
 ip address 10.14.10.2 255.255.255.0
exit
hostname NWW-SW1
line con 0
 exec-timeout 10 0
end
write memory
! ------------------------------------------------------------------
! AFTER   Prompt changes to NWW-SW1#
!         Vincent can ping 10.14.10.2 from Honolulu
! END OF FILE
```

## 2\_command\_files/52\_STAGE-5\_NEW-ROUTER\_final-save.txt

[Open the file](output/2_command_files/52_STAGE-5_NEW-ROUTER_final-save.txt) · text, 1 KB

```
! ==================================================================
! FILE    52_STAGE-5_NEW-ROUTER_final-save.txt
! BOX     New router, C8200L, s/n FGL2716L0KD
! WHO     Selam
! WHEN    The night, Stage 5
! HOW     Console, paste whole file
! PROMPT  Must read  NWW-R1#   (new router)  before you paste. If not, STOP.
! ==================================================================
configure terminal
line con 0
 exec-timeout 10 0
end
write memory
! ------------------------------------------------------------------
! AFTER   [OK]
! END OF FILE
```

## 2\_command\_files/91\_BACK-OUT\_HUB\_forget-new-router.txt

[Open the file](output/2_command_files/91_BACK-OUT_HUB_forget-new-router.txt) · text, 1 KB

```
! ==================================================================
! FILE    91_BACK-OUT_HUB_forget-new-router.txt
! BOX     Hub router HNL-R1, Honolulu
! WHO     Vincent
! WHEN    Back-out R, only after Selam says "white lead out"
! HOW     Paste whole file
! PROMPT  Must read  HNL-R1#  before you paste. If not, STOP.
! ==================================================================
! Same trap in reverse: the hub now holds 10.250.0.14 against the new line.
! NEVER type "clear ip nhrp" without the address. That drops every site.
clear ip nhrp 10.250.0.14
show ip nhrp 10.250.0.14
! ------------------------------------------------------------------
! AFTER   No entry, or once the old router is up:
!         NBMA address: 172.20.14.2
! END OF FILE
```

## 2\_command\_files/92\_BACK-OUT\_NEW-ROUTER\_back-to-test-identity.txt

[Open the file](output/2_command_files/92_BACK-OUT_NEW-ROUTER_back-to-test-identity.txt) · text, 1 KB

```
! ==================================================================
! FILE    92_BACK-OUT_NEW-ROUTER_back-to-test-identity.txt
! BOX     New router, C8200L, s/n FGL2716L0KD
! WHO     Selam
! WHEN    Back-out R, after the old router is carrying the site
! HOW     Console, paste whole file. White lead and lead N1 both OUT
! PROMPT  Must read  NWW-R1#   (new router)  before you paste. If not, STOP.
! ==================================================================
configure terminal
hostname NWW-R1-NEW
! LAN side stays off until the night
interface GigabitEthernet0/0/1
 shutdown
interface Tunnel0
 shutdown
interface Loopback0
 ip address 10.255.255.240 255.255.255.255
router ospf 1
 router-id 10.255.255.240
interface Tunnel0
 ip address 10.250.0.240 255.255.255.0
exit
line con 0
 exec-timeout 240 0
exit
end
clear ip ospf 1 process
yes
configure terminal
interface Tunnel0
 no shutdown
end
write memory
! ------------------------------------------------------------------
! AFTER   Prompt changes to NWW-R1-NEW#
!         show ip ospf | include ID        : 10.255.255.240
!         show ip interface brief          : Tunnel0 10.250.0.240,
!                                            Gi0/0/1 administratively down
!         Only now may the white lead go back in.
! END OF FILE
```

## 2\_command\_files/93\_BACK-OUT\_NEW-SWITCH\_temporary-name.txt

[Open the file](output/2_command_files/93_BACK-OUT_NEW-SWITCH_temporary-name.txt) · text, 1 KB

```
! ==================================================================
! FILE    93_BACK-OUT_NEW-SWITCH_temporary-name.txt
! BOX     New main switch, C9200L, s/n JAE26410XTB
! WHO     Selam
! WHEN    Back-out after Stage 5 only, before the link lead goes back in
! HOW     Console, paste whole file
! PROMPT  Must read  NWW-SW1#   (new switch)  before you paste. If not, STOP.
! ==================================================================
configure terminal
hostname NWW-SW1-NEW
interface Vlan10
 ip address 10.14.10.3 255.255.255.0
interface GigabitEthernet1/0/24
 description TEMPORARY link to old switch port 24
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50
 switchport mode trunk
 switchport nonegotiate
 no shutdown
exit
line con 0
 exec-timeout 240 0
end
write memory
! ------------------------------------------------------------------
! AFTER   Prompt changes to NWW-SW1-NEW#
! END OF FILE
```

## 2\_command\_files/94\_BACK-OUT\_OLD-SWITCH\_link-port-off.txt

[Open the file](output/2_command_files/94_BACK-OUT_OLD-SWITCH_link-port-off.txt) · text, 1 KB

```
! ==================================================================
! FILE    94_BACK-OUT_OLD-SWITCH_link-port-off.txt
! BOX     Old main switch NWW-SW1, WS-C3560X, 10.14.10.2
! WHO     Vincent, from Honolulu by SSH
! WHEN    Whenever the night ends with the old switch still in use, link lead OUT
! HOW     Paste whole file
! PROMPT  Must read  NWW-SW1#   (old switch)  before you paste. If not, STOP.
! ==================================================================
configure terminal
default interface GigabitEthernet0/24
interface GigabitEthernet0/24
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
end
write memory
! ------------------------------------------------------------------
! AFTER   show interfaces Gi0/24 status : disabled
!         The VLAN 30 querier lines stay. They do no harm and help the local console.
! END OF FILE
```

## 3\_Note\_to\_Janet.docx

[Open the file](output/3_Note_to_Janet.docx) · Word document, 38 KB

**To:** Janet Hart **Date:** Thursday 12 November 2026 **Subject:** Nāwiliwili: the night, and what I need

**The night is Saturday 21 November, start 2130.** Planned finish is 2325. The limit is 0045 Sunday. It cannot be Thursday the 19th.

| **Night**  | **Why**                                                                                                                                                                            |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Thu 19     | Five full business days’ notice was needed, so it had to go out on the 10th. Veterans Day does not count. The longest gap between ships is 75 minutes, and Selam is at Port Allen. |
| Fri 20     | Three short gaps between pilot ships and fuel barges, the longest 45 minutes.                                                                                                      |
| **Sat 21** | **Clear from 2130 to 0045**: one hour after the cruise ship leaves until two hours before the 0245 fuel barge. Lori can sit. Notice fits if it goes by Friday the 13th.            |
| Sun 22     | Clear 2300 to 0430, but Lori is not available and Diane is away. I have named it as the reserve.                                                                                   |

**What I need**

[TABLE]

**What I am not happy about**

- **There is one good night.** Kaiwi turns the old line off at midnight on Sunday 29 November and will not extend it. If Saturday is lost, Sunday needs an operator: either someone checked out and added to Annex B, or all three subscribers agreeing in writing to go without. If both nights go, someone must fly back before the 29th. Please decide now who that would be.

- **I have not used Vincent’s straight swap.** It keeps Honolulu off the radios for about 50 minutes, or 65 with checks, against our 60-minute limit, and putting it back takes another 54. The local console would be dead far beyond its 5 minutes. Breaking those limits costs a month’s credit to each subscriber. The new boxes go in beside the old ones instead and the leads move across. Expected breaks: about 10 minutes for Honolulu, 2 for the console.

- **The command files have not been run on real boxes.** I wrote them from Vincent’s captures. The bench run in Part A is the test, and it has to pass. It also fixes a fault in the new switch, which as bagged would have knocked out AIS and cameras.

- **The router goes first, then the switch.** If time runs short we stop with the new router and line working. The switch has no deadline.

- **Cover is thin afterwards.** Selam is away from the 24th to 7 December, William has no operators Thanksgiving week, and the fault page leans on Vincent alone.

- **One stop-gap needs your yes if it comes to it.** If Kaiwi misses the clear, our router can show the loan unit’s address. It should work, but tell Kaiwi.

**Old router and switch: yes, bring them home**, Monday, if Sunday’s checks are clean. After that there is no spare on the island, but the old router is no use there once the old line is off. The router travels in the cabin because it holds the keys for every site. If we stop at the router on Saturday, the old switch stays.

## 4\_Messages\_ready\_to\_send.docx

[Open the file](output/4_Messages_ready_to_send.docx) · Word document, 37 KB

#### Messages ready to send

Copy, check and send. Nothing here has been sent.

##### 1. Donna to Kaiwi. Send Thursday 12 November

**To:** noc@kaiwifiber.com **Cc:** cwoods@kaiwifiber.com

**Subject:** Request type B4, Port Security Clear, KIF-ED-41183, account 20-1187

Please carry out a Port Security Clear on port UNI-1, circuit KIF-ED-41183, Nāwiliwili (your ref MIG-2026-0447).

The port is holding 7c21.0e4a.19b0. That was our loan unit, used for your turn-up test on 29 October. Our permanent router has a different address, 3c13.cc9a.5e10.

Nothing is plugged into UNI-1, so the work may be done at any time from now. Please complete it no later than 2026-11-18 02:00Z (Tuesday 17 November, 1600 Hawaii time).

Please reply to this email when it is done, and confirm that the port is holding no address. Our technician connects the new router on Friday 20 November.

##### 2. Donna to Huleia Towing, Interisland Barge and Aliomanu Agency. Send Thursday 12 November, no later than Friday 13

**Subject:** Notice of planned work, Nāwiliwili, Saturday 21 November 2026

This is notice of planned work under section 4 of the Shared Radio Service Schedule.

**Where:** Nāwiliwili, Ch 10 and Ch 14, WRMR 814.

**When:** Saturday 21 November 2026, 2130, to 0045 Sunday 22 November. If ship movements change we may use 0345 to 0500 the same morning.

**Reserve night:** Sunday 22 November, 2300, to 0430 Monday 23 November. We will write to you again before using it.

**What:** we are replacing the network equipment and moving to a new carrier line.

**What you will notice:** our Honolulu dispatch will be cut off from the site radios for short periods, no more than 60 minutes in total. A qualified operator will work both channels from the console at Nāwiliwili during those periods. Both channels may go quiet for a few minutes, no more than 5 at a time and 10 in total. AIS, cameras and office phones at the site will drop out briefly.

No work will be done from two hours before until one hour after a Class A movement. We will ring you that evening to confirm movements. **Please reply with the number to ring at 2100 on Saturday 21 November.**

Questions or faults: dispatch, 808-555-0100, at any hour.

##### 3. Janet to William Willis. Send by Friday 13 November

**Subject:** Nāwiliwili: Saturday 21 November

William,

Saturday the 21st is the night, please. Work starts at 2130 and should finish before midnight. It must be finished by 0045. Could Lori be at the console from 2115? If the barges move on us we may have to use 0345 to 0500 instead, so please ask whether she could stay for that.

We will use your dock office cordless phone from about 2000 until we finish. Selam will try it on Friday afternoon. Please could it be left on charge until then, and the door left unlocked as you offered?

Vincent will ring you that morning, and again at 2100, to check barge times. He will also ask whether LAWAI 20 still holds her gas free certificate. If she does not, we have to wait.

If Saturday falls through, our only other chance that week is Sunday 2300 to 0430. I know Lori cannot do it. Is there anyone else who could be shown the console on Friday afternoon?

Janet
