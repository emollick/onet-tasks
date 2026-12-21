Sharon, Jacob,

The recovery plan (Word) and the schedule workbook (Excel) are ready. The plan opens with a two-page summary for the Committee, and the step cards for the cage start at section 3.4.

**Jacob: the Tier 1 objective is not met.** If LIC1 were lost at 02:30 this Sunday, two of the nine Tier 1 services would be back within four hours: the directory and internal DNS.

| | Objective | Time down |
|---|---|---|
| Payments and registers, most stores | 4 h | 4 h 45 min |
| Pharmacy dispensing, most stores | 4 h | 4 h 50 min |
| Online shop | 4 h | 4 h 55 min |
| E-prescriptions | 4 h | 5 h 25 min |
| Last of the 47 stores with no path to NJ2 | 4 h | 14 h |
| Pharmacy claims | 4 h | Until Wednesday, about 78 h |

We would lose about 25 minutes of data; the payment limit is 5 minutes. The November exercise timed only the starting of applications. Staff were already in the room, LIC1's sign-on servers stayed up, and no owner confirmed a service.

**What the records show about NJ2**
- Four NJ2 switches and routers refuse commands once LIC1 is gone. This is the fault in Terrence's incident record.
- NJ2's second internet line ends in the LIC1 building, so one line is left. Nine services, including CCTV and payroll, are held back or moved to the night for about two days.
- The November report says NJ2 is ready to announce our LIC1 public addresses. Tristate would discard them, so the plan uses NJ2 addresses instead.

Once items 1 to 8 on the list of work are done, all nine Tier 1 services should meet four hours. Five would have 10 minutes or less to spare, so I advise not reporting the objective as met until it has been exercised.

**Please supply or confirm before the plan is printed for the cage**
1. Telephone numbers. The staff file has none, so Appendix B has blanks.
2. Where the NJ2 local passwords are kept. If they are only at LIC1, the firewall cannot be opened.
3. Whether store routers accept a local sign-in without LIC1. Their configurations were not in the folder. If they do not, all 47 stores need a visit.
4. The inside addresses of the mail, supplier EDI and vendor portal servers.
5. Sharon, whether you are content to be shown as plan owner and recovery director. I assumed this.

**Where the figures are least certain**
- The shop, refill portal and e-prescription times depend on a way of signing in to our DNS provider that has never been tried. If it fails, they wait until Monday evening.
- Times marked "Estimate" in the workbook have never been measured. These include public DNS, the Tier 2 services and the store visits.
- The switch and router recovery commands are standard for the software versions on file. The hardware models are not recorded, so Arjun and Jose should check the cards before approval.
- The server teams' own run sheets were not in the folder. Those cards give the order and the proof, not the server commands.

Files are in output/:
- LIC1 Network Disaster Recovery Plan.docx
- LIC1 Recovery Schedule and Figures.xlsx
