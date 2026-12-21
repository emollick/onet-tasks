Priya,

The Frenchman Creek secure installation guide, SIG-26-011 Rev A, is ready for you to read tonight. It's on the SIG template. The part Otis's crew works from is 14 pages, and the six appendices you asked for bring it to 31. Firmware comes first, so nothing gets set twice. There are no passwords, factory PINs or SNMP community names in it.

I checked the addresses and switch settings against Logan's Rev 2 list. None of the steps have been tried on real equipment.

**Needed before Monday the 23rd**
1. **Doc control:** "By" and "Checked" on page 1 are blank for you to fill in.
2. **Deepa, by Friday:** the sealed password list has to fit the devices.
   - The vibration monitors take 8 characters at most, the clock 12, the UPS cards 16 and the server management ports 20.
   - The list also needs panel PINs, UEFI passwords and an SNMPv3 user, which her Table 1 doesn't show.
   - We also need Eastline's CA certificate by March 27.
3. **Mei, by Friday:** the port sheet doesn't give first-logon addresses for the switches, clock, UPS cards or server management ports.
4. **Otis:** ToolLink and VM-Config have to be on the laptops. He also fills in the phone numbers, and the phone or radio line on Bruce's page.

**Dates to watch**
- **Exceptions:** there are ten. The guide has Otis file them April 3; April 13 is the last day Eastline's rule allows.
- **Weekend of April 25–26:** loop checks end Friday the 24th and Unit 1 fires Monday the 27th. Program blocking, the last port checks, about 3 hours of Windows backups and Deepa's Hold B signature all fall in between. Plan on weekend work, and book Deepa for early Monday.
- **April 30:** our accounts come off with both units running, then the backups are redone because the old ones still contain those accounts. It's a full day.

**My choices, please check**
- The day-by-day targets in bay 6 are mine.
- The temporary laptop addresses for setup and port checks (.250, and 10.62.99.5) are not on Logan's list, though nothing in Rev 2 uses them.
- A few switch commands (`vlan`, `no shutdown`) and the exact form of some Windows baseline commands go beyond what Mei's sheet shows. Patrick should try each on one device first.
- Traffic inspection is on for the two remote access rules only. A note in Appendix A offers Deepa two more.

If you edit the body, recheck the page numbers on pages 1 and 14.

The guide is in `output/`:
- SIG-26-011_RevA_Frenchman_Creek_Secure_Installation_Guide.docx
