Latoya,

The completed review is ready: **SoilDock 2.4.0-rc2 is not approved.** Three Class A requirements and four Class B requirements are not met, and either count is enough under section 4.4. Two Class C items are also open.

| Finding | Class | What is wrong |
|---|---|---|
| F-03 | A | Door 4, antenna ports 1 and 2, radiate 37.5 dBm EIRP. The limit is 36.0. |
| F-06 | A | Every resend gets a new eventID. This is why cart 31140 showed up three times in test LinenTrak. |
| F-08 | A | The broker password is in the configuration file. Austin cites EX-2025-014, but it expired February 28. |
| F-01 | B | The dock light is switched over HTTP straight to the reader, not through alu_device. |
| F-02 | B | The RSSI floor is fixed in code. |
| F-05 | B | The time offset is fixed at -05:00. Tifton has been on -04:00 since March 8. |
| F-07 | B | Events that fail the schema check are dropped instead of going to a dead-letter topic. |
| F-04, F-09 | C | The tunnel reader's name has a one-digit number, and the log level is DEBUG. |

Read accuracy and the outage tests met the standard. The direct LinenTrak lookup is covered by EX-2025-019 until June 30.

**Two things shouldn't wait for the next build:**
- **Door 4 power:** turn ports 1 and 2 down to 28.5 dBm or lower. Door 4 was tested at the higher power, so its cart reads need checking again afterward.
- **Broker password:** change it, because it went out in the release package. The 2.3.1 rollback has to work with the new one.

**For March 30:** Austin needs to correct all seven Class A and B findings, recheck door 4 and repeat the broker outage test before he resubmits.

**Judgment calls for you to check (none changes the decision):**
- **ARC-02:** I accepted the exception's 2-second timeout condition as met. The code limits the connection to 2 seconds, but not the query itself.
- **ARC-03:** I passed this one. Individual reads do reach the central log, but I recorded that under LOG-02 (F-09).
- **LOG-03:** I passed this too, although the queue depth reported during an outage can be up to 5 minutes old.

Valdosta's 2.3.1 wasn't in the package. It's worth asking Austin whether it has the same resend and time offset problems, since it's in production.

I dated the review March 17, so change that if you want another date. Your sign-off line is blank.

Josiah

The workbook is `output/ACR-2026-07_SoilDock_Review.xlsx`.
