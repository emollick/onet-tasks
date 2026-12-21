Virginia,

The zip holds the program, its settings file, the three March 9 output files and Isabella's one-page run note. **The program agrees with Reggie on all 14 tickets**, including every distance to within a foot.

| March 9 result | Tickets |
|---|---|
| LOCATE | 55 (49 hits, 6 emergencies) |
| REVIEW | 10 (5 dig site missing or invalid, 5 past the service area) |
| CLEAR | 80 |
| CANCEL | 5 |
| **Total** | **150** (155 records, 5 older revisions passed over) |

I checked all 150 tickets, plus 1,500 made-up ones, against a second, separately written calculation and found no differences. The closest CLEAR on March 9 is 5.2 ft beyond its screening distance. I ran it on Python 3.11 under Linux. If your server runs Windows, Isabella should repeat the March 9 test described in the run note.

**Planned cable is the main risk.** Exhibit C says proposed facilities do not count. Twelve of the 80 CLEAR tickets are on or close to cable your March 2 file shows as proposed:

- **Larkmeadow Dr:** 260680550, 260681462
- **Bobolink Ct:** 260680316, 260680588
- **Vesper Ln:** 260681537
- **Pressley Bottom Rd:** 260680468, 260681249, 260681285, 260681323, 260681502, 260681655, 260681925

If any of that cable has gone in the ground since March 2, those CLEARs are wrong. The same gap opens whenever cable is buried between monthly files, so you may want a mid-month facility file when that happens.

Exhibit C does not cover these cases, so I chose. Please tell me before April 1 if you want any handled differently:

1. **Facilities with no location.** If a facility that counts has no usable location, or a facility layer is empty, the run stops and names the problem. No ticket gets a result that night until the file is fixed. I chose this because any CLEAR could be wrong.
2. **Blasting left blank or unreadable.** It is read as Y, which adds 75 ft, and the log names the ticket. There were none on March 9.
3. **Damaged ticket records.** They still get a row, and the log names them. A record with no readable dig site goes to REVIEW unless it is an emergency or a cancellation.
4. **Crew map.** For structures, I read "CLASS (TYPE for structures)" to mean the property itself is named TYPE. Blank codes stay blank on the map.

Isabella should set an alert for failed runs, because a failed run means no tickets were screened. The run note covers this.

Files are in output:
- RCC_ticket_screening.zip
