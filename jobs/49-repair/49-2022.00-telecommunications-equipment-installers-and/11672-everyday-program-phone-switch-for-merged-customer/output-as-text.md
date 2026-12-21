# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WO-26-0187\_backout.txt

[Open the file](output/WO-26-0187_backout.txt) · text, 9 KB

```
! ======================================================================
! ORDER:     WO-26-0187
! FILE:      WO-26-0187_backout.txt
! DEVICE:    KPC-HNL-VG01 (ISR 4351, Unified CME 12.6)
! BASELINE:  KPC-HNL-VG01_running-config_2026-02-11.txt
! PREPARED:  02/12/2026
! STANDARD:  VS-04 Rev 7
! PURPOSE:   Put every item changed by WO-26-0187_change.txt back to the
!            02/11/2026 baseline, starting from the fully changed switch.
!
! BEFORE:    Unplug the Care 8 phone and the swapped sets on phones 14, 15
!            and 19 (assets T0417, T0412, T0413, T0391).
! LOAD:      Paste the whole file at the enable prompt. No editing.
! AFTER:     Plug the original sets for 14, 15 and 19 back in and take the
!            sidecar off phone 34. Nothing is saved to startup; startup
!            still holds the baseline.
! NOTE:      The date on the "create cnf-files version-stamp" line will be
!            the time of the paste. The switch writes that date itself.
! ======================================================================
!
configure terminal
!
! ======================================================================
! STEP 1 OF 8 - TAKE THE NEW KEYS OFF, PUT SOFTKEYS AND PAGING ZONES BACK
! ======================================================================
ephone 1
 no button 1:201 2m461 3m462 4m463 5m464 7m202 8m205 9m207 10m208 11m209 12m219 13m350 14m366 15m363 16m260 17m265 18m271 19m373
 no speed-dial 1
!
ephone 5
 no button 1:205 2:412
 no speed-dial 2
!
ephone 6
 no button 1:206 2s205 3:413
 no speed-dial 2
!
ephone 11
 no button 1:211 2m471 3m472 4m473
 no speed-dial 1
 no speed-dial 2
 ephone-template 1
!
ephone 12
 no button 1:212 2m471 3m472 4m473
 no speed-dial 1
 no speed-dial 2
 ephone-template 1
!
ephone 13
 no button 1:213 2m471 3m472 4m473
 no speed-dial 1
 no speed-dial 2
 ephone-template 1
!
ephone 14
 no button 1:214 2m471 3m472 4m473
 no speed-dial 2
 ephone-template 1
!
ephone 15
 no button 1:215 2m471 3m472 4m473
 no speed-dial 2
 ephone-template 1
!
ephone 19
 no button 1:219 2m471 3m472 4m473 7m211 8m212 9m213 10m214 11m215 12m216 13m217 14m218
 no speed-dial 1
 no speed-dial 2
 ephone-template 1
!
ephone 31
 no button 1:216 2m471 3m472 4m473
 no speed-dial 1
 no speed-dial 2
 ephone-template 1
!
ephone 32
 no button 1:217 2m471 3m472 4m473
 no speed-dial 1
 no speed-dial 2
 ephone-template 1
!
ephone 33
 no button 1:353 2f350 3m471 4m472 5m473
 no speed-dial 1
 paging-dn 481
!
ephone 34
 no button 1:234 2m471 3m472 4m473 7m211 8m212 9m213 10m214 11m215 12m216 13m217 14m218
 no speed-dial 1
 no speed-dial 2
 ephone-template 1
!
ephone 37
 ephone-template 1
!
ephone 38
 ephone-template 1
!
ephone 39
 ephone-template 1
!
ephone 40
 no button 1:351 2f350 3m471 4m472 5m473
 no speed-dial 1
 paging-dn 482
!
ephone 41
 no button 1:352 2f350 3m471 4m472 5m473
 no speed-dial 1
 paging-dn 482
!
ephone 42
 no button 1:355 2f350 3m471 4m472 5m473
 no speed-dial 1
 paging-dn 482
!
ephone 43
 paging-dn 482
!
ephone 44
 paging-dn 482
 exit
!
! ======================================================================
! STEP 2 OF 8 - TAKE THE NEW GROUPS OFF
! ======================================================================
no ephone-hunt 1
no ephone-hunt 3
ephone-dn 480
 paging group 481,482
 exit
!
! ======================================================================
! STEP 3 OF 8 - REMOVE THE ADDED PHONE, ENTRIES AND SOFTKEY TEMPLATE
!   205 and 350 come back in step 5 as they were.
! ======================================================================
no ephone 57
no ephone-dn 205
no ephone-dn 216
no ephone-dn 217
no ephone-dn 218
no ephone-dn 350
no ephone-dn 353
no ephone-dn 412
no ephone-dn 413
no ephone-dn 433
no ephone-dn 434
no ephone-dn 435
no ephone-dn 436
no ephone-dn 471
no ephone-dn 472
no ephone-dn 473
no ephone-dn 483
no ephone-template 2
!
! ======================================================================
! STEP 4 OF 8 - GROUP LOG-OUT BACK TO DND
! ======================================================================
telephony-service
 hunt-group logout DND
 exit
!
! ======================================================================
! STEP 5 OF 8 - LINES, LANDING NUMBER AND MAILBOX ENTRY
! ======================================================================
ephone-dn 211
 label 4211 Order Desk 1
 name Order Desk 1
 corlist incoming user-local
!
ephone-dn 212
 label 4212 Order Desk 2
 name Order Desk 2
 corlist incoming user-local
!
ephone-dn 213
 label 4213 Order Desk 3
 name Order Desk 3
 corlist incoming user-local
!
ephone-dn 214
 label 4214 Order Desk 4
 name Order Desk 4
 corlist incoming user-local
!
ephone-dn 215
 label 4215 Order Desk 5
 name Order Desk 5
 corlist incoming user-local
!
ephone-dn 219
 corlist incoming user-neighbor
 no huntstop channel
!
ephone-dn 234
 pickup-group 23
 no huntstop channel
!
ephone-dn 351
 corlist incoming user-local
!
ephone-dn 352
 corlist incoming user-local
!
ephone-dn 355
 corlist incoming user-neighbor
!
ephone-dn 205
 number 4205
 description 808-555-4205
 name Charlotte Lucas
 pickup-group 20
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
ephone-dn 230 dual-line
 number 4230
 label 4230 Cust Svc
 description 808-555-4230
 name Customer Service
 pickup-group 23
 call-forward busy 4600
 call-forward noan 4600 timeout 24
 corlist incoming user-neighbor
 call-forward night-service 4690
 night-service bell
!
ephone-dn 231 dual-line
 number 4231
 label 4231 Cust Svc 1
 description 808-555-4231
 name Cust Svc 1
 pickup-group 23
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
ephone-dn 232 dual-line
 number 4232
 label 4232 Cust Svc 2
 description 808-555-4232
 name Cust Svc 2
 pickup-group 23
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
ephone-dn 233 dual-line
 number 4233
 label 4233 Cust Svc 3
 description 808-555-4233
 name Cust Svc 3
 pickup-group 23
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
ephone-dn 350 dual-line
 number 4350
 label 4350 Dispatch
 description 808-555-4350
 name Dispatch
 pickup-group 35
 call-forward busy 4351
 call-forward noan 4351 timeout 24
 corlist incoming user-local
!
ephone-dn 430
 description LANDING - ORDER DESK
 name Order Desk
!
ephone-dn 450
 description GDM - ORDER DESK
 name Order Desk VM
 exit
!
! ======================================================================
! STEP 6 OF 8 - ORDER DESK GROUP
! ======================================================================
ephone-hunt 1 sequential
 pilot 4590
 list 4211, 4212, 4213, 4214, 4215
 final 4690
 timeout 12
 description Order Desk
 exit
!
! ======================================================================
! STEP 7 OF 8 - PHONES
! ======================================================================
ephone 1
 speed-dial 1 4210 label "Order Desk"
 button 1:201 2m461 3m462 4m463 5m464 7m202 8m205 9m207 10m208 11m209 12m230 13m350 14m366 15m363 16m260 17m265 18m271 19m373
!
ephone 5
 button 1:205
!
ephone 6
 button 1:206
!
ephone 11
 description Order Desk 1 1F-031
 speed-dial 1 4230 label "Cust Svc"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 button 1:211 2m461 3m462
!
ephone 12
 description Order Desk 2 1F-032
 speed-dial 1 4230 label "Cust Svc"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 button 1:212 2m461 3m462
!
ephone 13
 description Order Desk 3 1F-033
 speed-dial 1 4230 label "Cust Svc"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 button 1:213 2m461 3m462
!
ephone 14
 description Order Desk 4 1F-034
 mac-address 0C85.25BA.7615
 type 7942
 button 1:214
!
ephone 15
 description Order Desk 5 1F-035
 mac-address 0024.9792.115D
 type 7942
 button 1:215
!
ephone 19
 description Mei Bryant 1F-030
 mac-address 0024.97D9.964E
 speed-dial 1 4234 label "F Howell"
 speed-dial 2 4350 label "Dispatch"
 type 7962
 button 1:219 2m461 3m462
!
ephone 31
 description Cust Svc 1 1F-041
 speed-dial 1 4210 label "Order Desk"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 button 1:231 2:230
!
ephone 32
 description Cust Svc 2 1F-042
 speed-dial 1 4210 label "Order Desk"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 button 1:232 2:230
!
ephone 33
 description Cust Svc 3 1F-043
 speed-dial 1 4210 label "Order Desk"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 button 1:233 2:230
!
ephone 34
 description Frank Howell 1F-040
 speed-dial 1 4219 label "M Bryant"
 type 7965
 button 1:234 2s230
!
ephone 40
 speed-dial 1 4210 label "Order Desk"
 speed-dial 2 4363 label "Receiving"
 button 1:351 2:350
!
ephone 41
 speed-dial 1 4350 label "Dispatch Main"
 speed-dial 2 4210 label "Order Desk"
 button 1:352
!
ephone 42
 speed-dial 1 4366 label "Whse Office"
 button 1:355
 exit
!
! ======================================================================
! STEP 8 OF 8 - PHONE FILES, THEN RESET THESE PHONES ONLY
! ======================================================================
telephony-service
 create cnf-files
 exit
ephone 11
 reset
ephone 12
 reset
ephone 13
 reset
ephone 14
 reset
ephone 15
 reset
ephone 19
 reset
ephone 31
 reset
ephone 32
 reset
ephone 34
 reset
ephone 37
 reset
ephone 38
 reset
ephone 39
 reset
ephone 1
 restart
ephone 5
 restart
ephone 6
 restart
ephone 33
 restart
ephone 40
 restart
ephone 41
 restart
ephone 42
 restart
ephone 43
 restart
ephone 44
 restart
 exit
end
!
! END OF WO-26-0187_backout.txt - NOTHING SAVED TO STARTUP.
```

## WO-26-0187\_change.txt

[Open the file](output/WO-26-0187_change.txt) · text, 12 KB

```
! ======================================================================
! ORDER:     WO-26-0187
! FILE:      WO-26-0187_change.txt
! DEVICE:    KPC-HNL-VG01 (ISR 4351, Unified CME 12.6)
! BASELINE:  KPC-HNL-VG01_running-config_2026-02-11.txt
! PREPARED:  02/12/2026
! STANDARD:  VS-04 Rev 7
! PURPOSE:   Merge Order Desk and Customer Service into Customer Care,
!            add Care Leads overflow group, turn 4230-4233 into landing
!            numbers, give Dispatch a shared line, park slots and a paging
!            zone, pair Lucas and Perkins, swap and add phones.
!
! BEFORE:    Work test sheet section A first. The old sets for phones 14, 15
!            and 19 must be unplugged before this is pasted.
! LOAD:      Paste the whole file at the enable prompt. No editing.
! AFTER:     This file does NOT save to startup. Work the test sheet, then
!            save by hand only when it passes.
! UNDO:      WO-26-0187_backout.txt
! ======================================================================
!
configure terminal
!
! ======================================================================
! STEP 1 OF 9 - TAKE KEYS AND SPEED DIALS OFF THE PHONES BEING RE-KEYED
!   Every key on these phones is put back or replaced in step 8.
! ======================================================================
ephone 1
 no button 1:201 2m461 3m462 4m463 5m464 7m202 8m205 9m207 10m208 11m209 12m230 13m350 14m366 15m363 16m260 17m265 18m271 19m373
 no speed-dial 1
!
ephone 5
 no button 1:205
!
ephone 6
 no button 1:206
!
ephone 11
 no button 1:211 2m461 3m462
 no speed-dial 1
 no speed-dial 2
 no speed-dial 3
!
ephone 12
 no button 1:212 2m461 3m462
 no speed-dial 1
 no speed-dial 2
 no speed-dial 3
!
ephone 13
 no button 1:213 2m461 3m462
 no speed-dial 1
 no speed-dial 2
 no speed-dial 3
!
ephone 14
 no button 1:214
!
ephone 15
 no button 1:215
!
ephone 19
 no button 1:219 2m461 3m462
 no speed-dial 1
 no speed-dial 2
!
ephone 31
 no button 1:231 2:230
 no speed-dial 1
 no speed-dial 2
 no speed-dial 3
!
ephone 32
 no button 1:232 2:230
 no speed-dial 1
 no speed-dial 2
 no speed-dial 3
!
ephone 33
 no button 1:233 2:230
 no speed-dial 1
 no speed-dial 2
 no speed-dial 3
!
ephone 34
 no button 1:234 2s230
 no speed-dial 1
!
ephone 40
 no button 1:351 2:350
 no speed-dial 1
 no speed-dial 2
!
ephone 41
 no button 1:352
 no speed-dial 1
 no speed-dial 2
!
ephone 42
 no button 1:355
 no speed-dial 1
 exit
!
! ======================================================================
! STEP 2 OF 9 - TAKE THE ORDER DESK GROUP OFF
!   Ring type cannot be changed in place. Rebuilt on pilot 4590 in step 7.
! ======================================================================
no ephone-hunt 1
!
! ======================================================================
! STEP 3 OF 9 - REMOVE ENTRIES
!   205 and 350 come back in step 5 with more call paths.
!   230-233 free up 4230-4233 for the landing numbers in step 6.
! ======================================================================
no ephone-dn 205
no ephone-dn 230
no ephone-dn 231
no ephone-dn 232
no ephone-dn 233
no ephone-dn 350
!
! ======================================================================
! STEP 4 OF 9 - GROUP LOG-OUT KEY AND SOFTKEY TEMPLATE 2
!   HLog becomes the log-out key system-wide. Dnd no longer logs anyone out.
! ======================================================================
telephony-service
 hunt-group logout HLog
 exit
ephone-template 2
 softkeys idle HLog Redial Newcall Pickup Gpickup Dnd Cfwdall
 softkeys seized Redial Pickup Gpickup Cfwdall Endcall
 softkeys connected Hold Endcall Trnsfer Park Confrn TrnsfVM
 exit
!
! ======================================================================
! STEP 5 OF 9 - STATION LINES AND THE DISPATCH SHARED LINE
!   "huntstop channel" keeps a group member to one call at a time.
! ======================================================================
! --- Care 1-5, was Order Desk 1-5: name, label, class C
ephone-dn 211
 label 4211 Care 1
 name Care 1
 corlist incoming user-neighbor
!
ephone-dn 212
 label 4212 Care 2
 name Care 2
 corlist incoming user-neighbor
!
ephone-dn 213
 label 4213 Care 3
 name Care 3
 corlist incoming user-neighbor
!
ephone-dn 214
 label 4214 Care 4
 name Care 4
 corlist incoming user-neighbor
!
ephone-dn 215
 label 4215 Care 5
 name Care 5
 corlist incoming user-neighbor
! --- Care 6-8: new lines
ephone-dn 216 dual-line
 number 4216
 label 4216 Care 6
 description 808-555-4216
 name Care 6
 pickup-group 21
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
 huntstop channel
!
ephone-dn 217 dual-line
 number 4217
 label 4217 Care 7
 description 808-555-4217
 name Care 7
 pickup-group 21
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
 huntstop channel
!
ephone-dn 218 dual-line
 number 4218
 label 4218 Care 8
 description 808-555-4218
 name Care 8
 pickup-group 21
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
 huntstop channel
! --- Care Leads: Bryant to class D, Howell to pickup group 21
ephone-dn 219
 corlist incoming user-ld
 huntstop channel
!
ephone-dn 234
 pickup-group 21
 huntstop channel
! --- Dispatch 1-2 to class C, Begay to class D, Dispatch 3 new
ephone-dn 351
 corlist incoming user-neighbor
!
ephone-dn 352
 corlist incoming user-neighbor
!
ephone-dn 355
 corlist incoming user-ld
!
ephone-dn 353 dual-line
 number 4353
 label 4353 Dispatch 3
 description 808-555-4353
 name Dispatch 3
 pickup-group 35
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
! --- Dispatch shared line: 8 calls, 6 incoming, 2 kept back
ephone-dn 350 octo-line
 number 4350
 label 4350 Dispatch
 description 808-555-4350
 name Dispatch
 pickup-group 35
 call-forward busy 4210
 call-forward noan 4210 timeout 24
 corlist incoming user-neighbor
 huntstop channel 6
! --- Charlotte Lucas: dual-line, class E, no answer at 24 seconds
ephone-dn 205 dual-line
 number 4205
 label 4205 Lucas
 description 808-555-4205
 name Charlotte Lucas
 pickup-group 20
 call-forward busy 4600
 call-forward noan 4600 timeout 24
 corlist incoming user-intl
 exit
!
! ======================================================================
! STEP 6 OF 9 - LANDING NUMBERS AND GENERAL MAILBOX ENTRY
!   Day to pilot 4590, night service to 4690.
! ======================================================================
ephone-dn 430
 description LANDING - CUSTOMER CARE
 name Customer Care
!
ephone-dn 433
 number 4230
 description LANDING - CARE 4230
 name Care 4230
 call-forward all 4590
 call-forward night-service 4690
 night-service bell
!
ephone-dn 434
 number 4231
 description LANDING - CARE 4231
 name Care 4231
 call-forward all 4590
 call-forward night-service 4690
 night-service bell
!
ephone-dn 435
 number 4232
 description LANDING - CARE 4232
 name Care 4232
 call-forward all 4590
 call-forward night-service 4690
 night-service bell
!
ephone-dn 436
 number 4233
 description LANDING - CARE 4233
 name Care 4233
 call-forward all 4590
 call-forward night-service 4690
 night-service bell
!
ephone-dn 450
 description GDM - CUSTOMER CARE
 name Customer Care VM
 exit
!
! ======================================================================
! STEP 7 OF 9 - INTERCOM, PARK, PAGING, GROUPS
!   Care Leads is built before Customer Care because Customer Care ends there.
! ======================================================================
ephone-dn 412
 number A412
 label T Perkins
 description INTERCOM - LUCAS TO PERKINS
 name Charlotte Lucas
 intercom A413 label "T Perkins"
!
ephone-dn 413
 number A413
 label C Lucas
 description INTERCOM - PERKINS TO LUCAS
 name Tiffany Perkins
 intercom A412 label "C Lucas"
!
ephone-dn 471
 number 4711
 description PARK 1 CARE
 name Park Care 1
 park-slot timeout 45 limit 6 recall
!
ephone-dn 472
 number 4712
 description PARK 2 CARE
 name Park Care 2
 park-slot timeout 45 limit 6 recall
!
ephone-dn 473
 number 4713
 description PARK 3 CARE
 name Park Care 3
 park-slot timeout 45 limit 6 recall
!
ephone-dn 483
 number 4803
 description PAGE - ZONE 3 DISPATCH & DOCK
 name Page Dispatch
 paging ip 239.20.1.83 port 2000
!
ephone-dn 480
 paging group 481,482,483
 exit
!
ephone-hunt 3 sequential
 pilot 4591
 list 4219, 4234
 final 4690
 timeout 15
 statistics collect
 description Care Leads
!
ephone-hunt 1 longest-idle
 pilot 4590
 list 4211, 4212, 4213, 4214, 4215, 4216, 4217, 4218
 final 4591
 hops 4
 timeout 15
 auto logout 2
 statistics collect
 description Customer Care
 exit
!
! ======================================================================
! STEP 8 OF 9 - PHONES
!   14, 15 and 19 are swapped sets. 34 gains a sidecar. 57 is the added phone.
! ======================================================================
ephone 1
 speed-dial 1 4210 label "Cust Care"
 button 1:201 2m461 3m462 4m463 5m464 7m202 8m205 9m207 10m208 11m209 12m219 13m350 14m366 15m363 16m260 17m265 18m271 19m373
!
ephone 5
 speed-dial 2 4210 label "Cust Care"
 button 1:205 2:412
!
ephone 6
 speed-dial 2 4210 label "Cust Care"
 button 1:206 2s205 3:413
!
ephone 11
 description Care 1 2F-C01
 ephone-template 2
 speed-dial 1 4350 label "Dispatch"
 speed-dial 2 4260 label "Credit"
 button 1:211 2m471 3m472 4m473
!
ephone 12
 description Care 2 2F-C02
 ephone-template 2
 speed-dial 1 4350 label "Dispatch"
 speed-dial 2 4260 label "Credit"
 button 1:212 2m471 3m472 4m473
!
ephone 13
 description Care 3 2F-C03
 ephone-template 2
 speed-dial 1 4350 label "Dispatch"
 speed-dial 2 4260 label "Credit"
 button 1:213 2m471 3m472 4m473
!
ephone 14
 description Care 4 2F-C04
 mac-address 0C85.2518.6934
 ephone-template 2
 speed-dial 2 4260 label "Credit"
 type 7962
 button 1:214 2m471 3m472 4m473
!
ephone 15
 description Care 5 2F-C05
 mac-address 1CE6.C7BD.F0A5
 ephone-template 2
 speed-dial 2 4260 label "Credit"
 type 7962
 button 1:215 2m471 3m472 4m473
!
ephone 19
 description Mei Bryant 2F-C10
 mac-address 0021.A0B7.0D81
 ephone-template 2
 speed-dial 1 4350 label "Dispatch"
 speed-dial 2 4260 label "Credit"
 type 7965 addon 1 7915-24
 button 1:219 2m471 3m472 4m473 7m211 8m212 9m213 10m214 11m215 12m216 13m217 14m218
!
ephone 31
 description Care 6 2F-C06
 ephone-template 2
 speed-dial 1 4350 label "Dispatch"
 speed-dial 2 4260 label "Credit"
 button 1:216 2m471 3m472 4m473
!
ephone 32
 description Care 7 2F-C07
 ephone-template 2
 speed-dial 1 4350 label "Dispatch"
 speed-dial 2 4260 label "Credit"
 button 1:217 2m471 3m472 4m473
!
ephone 33
 description Dispatch 3 W-023
 speed-dial 1 4210 label "Cust Care"
 paging-dn 483
 button 1:353 2f350 3m471 4m472 5m473
!
ephone 34
 description Frank Howell 2F-C11
 ephone-template 2
 speed-dial 1 4350 label "Dispatch"
 speed-dial 2 4260 label "Credit"
 type 7965 addon 1 7915-24
 button 1:234 2m471 3m472 4m473 7m211 8m212 9m213 10m214 11m215 12m216 13m217 14m218
!
ephone 37
 ephone-template 2
!
ephone 38
 ephone-template 2
!
ephone 39
 ephone-template 2
!
ephone 40
 speed-dial 1 4210 label "Cust Care"
 paging-dn 483
 button 1:351 2f350 3m471 4m472 5m473
!
ephone 41
 speed-dial 1 4210 label "Cust Care"
 paging-dn 483
 button 1:352 2f350 3m471 4m472 5m473
!
ephone 42
 speed-dial 1 4210 label "Cust Care"
 paging-dn 483
 button 1:355 2f350 3m471 4m472 5m473
!
ephone 43
 paging-dn 483
!
ephone 44
 paging-dn 483
!
ephone 57
 device-security-mode none
 description Care 8 2F-C08
 mac-address 0021.A041.2AE6
 ephone-template 2
 speed-dial 1 4350 label "Dispatch"
 speed-dial 2 4260 label "Credit"
 paging-dn 481
 type 7962
 button 1:218 2m471 3m472 4m473
 exit
!
! ======================================================================
! STEP 9 OF 9 - PHONE FILES, THEN RESET THESE PHONES ONLY
!   reset = new softkeys or new set. restart = keys or paging zone only.
! ======================================================================
telephony-service
 create cnf-files
 exit
ephone 11
 reset
ephone 12
 reset
ephone 13
 reset
ephone 14
 reset
ephone 15
 reset
ephone 19
 reset
ephone 31
 reset
ephone 32
 reset
ephone 34
 reset
ephone 37
 reset
ephone 38
 reset
ephone 39
 reset
ephone 57
 reset
ephone 1
 restart
ephone 5
 restart
ephone 6
 restart
ephone 33
 restart
ephone 40
 restart
ephone 41
 restart
ephone 42
 restart
ephone 43
 restart
ephone 44
 restart
 exit
end
!
! END OF WO-26-0187_change.txt - NOT SAVED TO STARTUP. GO TO THE TEST SHEET.
```

## WO-26-0187\_test.xlsx

[Open the file](output/WO-26-0187_test.xlsx) · Excel workbook, 14 KB

**Sheet: Test sheet**

| WO-26-0187  Test-call sheet: Customer Care / Dispatch feature programming |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Order number |   | WO-26-0187 |   | Installer | Silvia Esposito |   |   |
| Device |   | KPC-HNL-VG01 |   | Result (GO / BACKED OUT) |   |   |   |
| Date and window |   | Saturday 02/21/2026, 13:00-16:00 HST |   | Start time / finish time |   |   |   |
| No. | Feature | From | Do this | Expected result | Pass / Fail | Initials | Notes |
| A.  BEFORE THE PASTE   (laptop with an SSH session to KPC-HNL-VG01, and your cell phone) |   |   |   |   |   |   |   |
| 1 | Baseline check | Laptop | At the enable prompt type:<br>show running-config \| include Last configuration | Shows 16:08:52 HST Fri Jan 23 2026 by fharris. Any later date: stop and call Floyd Harris, x4221. |   |   |   |
| 2 | Baseline copy | Laptop | Turn on session logging. Type:<br>terminal length 0<br>then:<br>show running-config<br>Keep the log. | Log is saved on the laptop and ends with the line "end". It is needed if you back out. |   |   |   |
| 3 | Phone swaps in place | 2F-C and laptop | Check the tags on the new sets: KPC-T0412 at 2F-C04, KPC-T0413 at 2F-C05, KPC-T0417 at 2F-C08, KPC-T0391 at 2F-C10. Sidecars: X0031 at 2F-C10, X0032 at 2F-C11. Then type:<br>sep | Tags match. Phones 14, 15 and 19 do NOT show REGISTERED. If one does, its old set is still plugged in somewhere: unplug it. |   |   | New sets stay dark until the paste. Keep the three old sets on hand for a back-out. |
| 4 | Nobody on a call | Laptop, then walk or call | Tell Dispatch, Will Call and Docks 1-2 their phones will drop for about two minutes. Then type:<br>show ephone offhook | None of these phones is listed: 1, 5, 6, 11-15, 19, 31-34, 37-44. |   |   |   |
| B.  LOAD |   |   |   |   |   |   |   |
| 5 | Paste the change | Laptop | At the prompt KPC-HNL-VG01# paste all of WO-26-0187\_change.txt. DO NOT SAVE. Saving is the last thing on this sheet. | Returns to KPC-HNL-VG01# after "END OF WO-26-0187\_change.txt". No line was rejected (no "% Invalid input" or other error). If one was: stop and go to the BACK-OUT line. |   |   |   |
| 6 | Phones come back | Laptop | Wait 5 minutes. Type:<br>sep | All 22 show REGISTERED: 1, 5, 6, 11-15, 19, 31-34, 37-44 and new phone 57. |   |   |   |
| 7 | Night service is on | Cell | Dial 808-555-4200 | Kapalama main greeting answers and Reception does not ring. That is NIGHT. (If Reception rings you are in DAY: dial \*4868 at Reception, x4201, and call again.) |   |   | Saturday after 12:00 is night on the schedule. Sections C to F are done in NIGHT. |
| C.  DISPATCH, DOCKS, WILL CALL AREA   (night service ON) |   |   |   |   |   |   |   |
| 8 | Dispatch keys (items 5, 7, 10) | 4355, 4351, 4352, 4353 | Read the screen on Begay, Dispatch 1, Dispatch 2 and Dispatch 3. Press key 6 on each, then hang up. | Key 1: 4355 Begay / 4351 Dispatch 1 / 4352 Dispatch 2 / 4353 Dispatch 3. Key 2: 4350 Dispatch. Keys 3-5: park 4711, 4712, 4713. Key 6: Cust Care, dials 4210. |   |   | 4210 goes to the Customer Care greeting in night. |
| 9 | Own lines ring | Cell | Dial 808-555-4351, then 4352, 4353 and 4355. Answer each. | Each rings only its own phone, on key 1, with the normal ring. |   |   |   |
| 10 | New line 4353 to voicemail | Cell | Dial 808-555-4353. Do not answer. | Rings about 18 seconds, then the 4353 mailbox answers. |   |   |   |
| 11 | Dispatch shared line (item 5) | Cell | Dial 808-555-4350. Answer on key 2 at Dispatch 1, press Hold, then press key 2 at Dispatch 3. | All four phones ring on key 2 with a triple pulse, different from key 1. Dispatch 3 picks up the held call. |   |   |   |
| 12 | Dispatch no answer | Cell | Dial 808-555-4350. Let it ring. | Rings about 24 seconds, then the Customer Care greeting answers (4210 in night). |   |   |   |
| 13 | Six calls in, the seventh goes over | 4351, 4352, 4353, then cell | On key 1 at Dispatch 1 dial 4350. Answer on key 2 at Begay and press Hold. Back at Dispatch 1 press Hold, NewCall, and dial 4350 again. Answer and hold it at Begay. Do the same two calls from key 1 at Dispatch 2 and at Dispatch 3. With six on hold dial 808-555-4350 from the cell. | Begay holds all six on key 2. The seventh call does not ring in Dispatch. It goes straight to the Customer Care greeting (4210 in night). Hang up all six. |   |   |   |
| 14 | Calling class C (item 9) | 4350 and 4351, 4352, 4353 | At Dispatch 1 press key 2 and dial 9-1-808-335-4363. Hang up, press key 2, dial 9-1-303-499-7111. Repeat both on key 1 at Dispatch 1, 2 and 3. | First number connects (Kauai time signal). Second is refused with fast busy (mainland). |   |   | Repeat for four lines: 4350, 4351, 4352, 4353. |
| 15 | Calling class D, Begay | 4355 | Key 1: dial 9-1-303-499-7111. Hang up. Dial 9-011. | First connects (Colorado time signal). 9-011 is refused with fast busy. |   |   |   |
| 16 | Pickup group 35 | Cell, then 4353 | Dial 808-555-4351. At Dispatch 3 press Gpickup, then \*. | Dispatch 3 answers the call ringing at Dispatch 1. |   |   |   |
| 17 | Page Dispatch &amp; Dock (item 8) | 4381 | At Will Call 1 dial 4803. Say "test page", then lay the handset by a steady sound (cell playing audio) and walk the area. | Heard on six phones: Begay, Dispatch 1, 2 and 3, Dock 1 (D-101) and Dock 2 (D-108). Not heard at Will Call 2. |   |   |   |
| 18 | Page Warehouse | 4381 | At Will Call 1 dial 4802 the same way. | Heard at Will Call 2. NOT heard at Dispatch, Dock 1 or Dock 2. |   |   | They moved out of zone 2. |
| 19 | Will Call softkeys (item 4) | 4381, 4382, 4383 | Look at the idle softkeys on all three. Press "more" to see the rest. | HLog, Redial, NewCall, Pickup, GPickUp, DND, CFwdAll, in that order. Line keys and speed dials as before. |   |   |   |
| D.  CHARLOTTE LUCAS 2F-204, TIFFANY PERKINS 2F-205   (night service ON) |   |   |   |   |   |   |   |
| 20 | Keys (item 6) | 4205, 4206 | Read both screens. On each phone press S Nunez, hang up, press Cust Care, hang up. | Lucas: 4205 Lucas, T Perkins, S Nunez, Cust Care. Perkins: 4206 Perkins, 4205 Lucas, C Lucas, S Nunez, Cust Care. S Nunez dials 4202, Cust Care dials 4210. |   |   |   |
| 21 | 4205 on Tiffany's phone | Cell | Dial 808-555-4205. Answer on key 2 at Perkins. | Charlotte's phone rings. Tiffany's key 2 flashes with no ring, and answers the call. |   |   |   |
| 22 | 4205 transfer and conference | Cell, then 4205 | Dial 808-555-4205 and answer at Lucas. Press Confrn, dial 4206, answer at Perkins, press Confrn. Hang up, call again, press Trnsfer, dial 4206, answer, press Trnsfer. | Three-way call works. On the second call the cell is left talking to Perkins. |   |   |   |
| 23 | 4205 no answer | Cell | Dial 808-555-4205. Do not answer. | Rings about 24 seconds, then Charlotte's mailbox answers. |   |   |   |
| 24 | Intercom both ways | 4205, then 4206 | At Lucas press T Perkins and speak. Hang up. At Perkins press C Lucas and speak. | One press each way. The far phone answers by itself on speaker. If its Mute lamp is lit, press Mute there to talk back, the same as Nunez / Ops Admin. |   |   |   |
| 25 | Calling class E, Lucas | 4205 | Key 1: dial 9-011 and stop. Wait 3 seconds, then hang up. | No fast busy: the switch waits for more digits. Hang up within 5 seconds so no call goes out. |   |   |   |
| E.  CUSTOMER CARE, SECOND FLOOR   (night service ON) |   |   |   |   |   |   |   |
| 26 | Care keys (items 1, 7, 10) | Care 1-8 | Read the screen on all eight phones (2F-C01 to 2F-C08). On each press Dispatch, hang up, press Credit, hang up. | Key 1: 4211 Care 1 up to 4218 Care 8. Keys 2-4: park 4711, 4712, 4713. Key 5: Dispatch, dials 4350. Key 6: Credit, dials 4260. |   |   |   |
| 27 | Lead keys and sidecars (items 2, 10) | 4219, 4234 | Read the screens on Bryant (2F-C10) and Howell (2F-C11). Press sidecar key 7 on each, then hang up. | Keys 1-6: own line (4219 Bryant / 4234 Howell), park 4711-4713, Dispatch, Credit. Sidecar keys 7-14: 4211 to 4218. Key 7 rings Care 1. |   |   |   |
| 28 | Group softkeys (item 4) | Care 1-8, 4219, 4234 | Look at the idle softkeys on all ten. Press "more". | HLog, Redial, NewCall, Pickup, GPickUp, DND, CFwdAll, in that order. |   |   |   |
| 29 | Every line calls and shows its name | Care 1-8, 4219, 4234 | Call round the room: 4211 dials 4212, 4212 dials 4213, and so on to 4218. 4218 dials 4219, 4219 dials 4234, 4234 dials 4211. Answer each. | Each rings once round. The ringing phone shows the caller by name: Care 1 to Care 8, Mei Bryant, Frank Howell. |   |   |   |
| 30 | Lead lamps | 4211 to 4218 | Lift the handset at each Care phone in turn while watching both sidecars. | Keys 7 to 14 light in order on both sidecars and go out on hang-up. |   |   |   |
| 31 | Outside calls to new numbers | Cell | Dial 808-555-4216. Let it ring. Repeat with 4217 and 4218. | Rings the right phone about 18 seconds, then that mailbox answers. |   |   |   |
| 32 | One call at a time (items 1, 2) | Care 1, 4219, 4234 and cell | At Care 1 dial 4600 and stay on. From the cell dial 808-555-4211. Repeat at 4219 and 4234, each time calling that number. | The cell goes straight to that mailbox. No ring and no call-waiting beep on the busy phone. |   |   |   |
| 33 | Second channel for transfer | Cell, then 4211 | Dial 808-555-4211 and answer. Press Trnsfer, dial 4219, answer at Bryant, press Trnsfer. | The cell is left talking to Bryant. |   |   |   |
| 34 | Park with the softkey (item 7) | Cell, then 4211 | Dial 808-555-4211 and answer. Press Park. Note the slot on the screen. Pick it up with its key, or press Pickup and dial the slot number. | Screen shows the slot: 4701-4704 or 4711-4713 (the switch picks any free one). Call is picked up. |   |   |   |
| 35 | Park slots 4711, 4712, 4713 | Cell, then 4211 | Dial 808-555-4211 and answer. Press Trnsfer, dial 4711, press Trnsfer. At Care 8 press key 2. Park it from there in 4712, pick up with key 3 at Bryant. Park it from there in 4713, pick up with key 4 at Howell. | Each time that park key lights on the other Care and lead phones, the cell hears hold music, and the key picks the call up. |   |   |   |
| 36 | Dispatch sees Care park slots | Cell, then 4211 | Park a call in 4711 as above. Ask Dispatch by phone (4351) to press key 3. | Dispatch is told the lamp is lit and picks up the call. |   |   | Needs someone in Dispatch, or walk down within 4 minutes. |
| 37 | Park recall | Cell, then 4211 | Park a call in 4711 as above and leave it. | Care 1 is reminded every 45 seconds. After the sixth (about 4 min 30 s) the call comes back to Care 1. |   |   | Start it, then carry on with the next line on another phone. |
| 38 | Calling class C (item 9) | Care 1-8 | On each phone dial 9-1-808-335-4363. Hang up. Dial 9-1-303-499-7111. | First connects (Kauai). Second is refused with fast busy (mainland). |   |   |   |
| 39 | Calling class D, leads | 4219, 4234 | On each dial 9-1-303-499-7111. Hang up. Dial 9-011. | First connects (Colorado). 9-011 is refused with fast busy. |   |   |   |
| 40 | Pickup group 21 | Cell, then 4234 | Dial 808-555-4211. At Howell press Gpickup, then \*. | Howell answers the call ringing at Care 1. |   |   |   |
| 41 | Landing numbers, NIGHT (items 1, 3) | Cell | Dial each in turn: 808-555-4210, 808-555-4230, 808-555-4231, 808-555-4232, 808-555-4233. | All five: no phone rings, Customer Care greeting (box 4690) answers. |   |   | Tick each: 4210 \_\_  4230 \_\_  4231 \_\_  4232 \_\_  4233 \_\_ |
| F.  RECEPTION 1F-001 |   |   |   |   |   |   |   |
| 42 | Reception keys (item 10) | 4201 | Read the screen and sidecar. Press Cust Care, hang up. Press key 12, hang up. Have someone lift 4205, 4219, then 4350 (key 2 in Dispatch). | Keys 1-5: 4201 and park 4701-4704. Key 6: Cust Care, dials 4210. Key 12 rings Mei Bryant. Lamp 8 lights for 4205, 12 for 4219, 13 for 4350. Keys 7, 9-11 and 14-19 as before. |   |   |   |
| 43 | Page All (item 8) | 4201 | Dial 4800 and speak, or lay the handset by a steady sound and walk. | Heard in all three zones: Care 1 (zone 1), Will Call 1 (zone 2), Dock 1 (zone 3). |   |   |   |
| 44 | TOGGLE TO DAY | 4201, then cell | At Reception press NewCall and dial \*4868. Then from the cell dial 808-555-4200. | Reception rings. That is DAY. Real callers now ring through, so go straight to section G. |   |   | Time switched to day: \_\_\_\_\_\_\_\_ |
| G.  CUSTOMER CARE GROUP   (night service OFF, stand in 2F-C) |   |   |   |   |   |   |   |
| 45 | Landing numbers, DAY (items 1, 3) | Cell | Dial each in turn: 808-555-4210, 808-555-4230, 808-555-4231, 808-555-4232, 808-555-4233. Answer each at whichever Care phone rings. | All five ring one Care phone and can be answered. |   |   | Tick each: 4210 \_\_  4230 \_\_  4231 \_\_  4232 \_\_  4233 \_\_ |
| 46 | Longest idle first (item 1) | Cell | Dial 808-555-4210 three times. Answer each at the phone that rings and hang up before the next. | Three different phones ring. A phone that has just taken a call is not the next to ring. |   |   |   |
| 47 | Overflow to Care Leads (item 2) | Cell | Dial 808-555-4210. Answer nothing. Stay on. | Four different Care phones ring, 15 seconds each. Then Bryant 15 seconds, then Howell 15 seconds. Then the Customer Care greeting, about 90 seconds in all. |   |   |   |
| 48 | HLog takes a phone out (item 4) | Care 2-8, then cell | Press HLog on Care 2 through Care 8. From the cell dial 808-555-4230 and answer. Then from Care 1 dial 4212. | Group call rings only Care 1. The direct call still rings Care 2. |   |   | Answer this one. It clears the missed count on Care 1. |

… (12 more rows in the original file)
