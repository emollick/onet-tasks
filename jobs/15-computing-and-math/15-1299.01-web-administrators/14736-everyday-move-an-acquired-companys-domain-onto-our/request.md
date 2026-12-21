**From:** Anita Mendez, Manager, Infrastructure Services <amendez@springwellslinen.com>
**To:** Elijah Khoury, Web Administrator <ekhoury@springwellslinen.com>
**Date:** Monday, May 11, 2026, 9:12 AM
**Subject:** FW: ACQ-2026-02 Maumee Bend: domain cutover, Saturday, May 16

Mr. Khoury,

Please see Mr. Reed's message below. Kindly prepare the server files that bring maumeebendlinen.com onto our name, mail and web servers, following IS-214 and the integration worksheet.

I require four plain text files, complete and ready to load:

1. `db.maumeebendlinen.com`, the zone file
2. `maumeebendlinen.com.conf`, the nginx configuration for web02
3. `virtual.d/maumeebendlinen.com`, the Postfix address map
4. `main.cf`, our current file with the domain added

I have attached our current main.cf and the Lapeer Towel files from November, which show the customary layout. The certificate for maumeebendlinen.com, www and careers is already installed on web02 under the standard file names.

Please let me have the files by noon on Thursday, May 14. I will load them myself at 6:00 AM on Saturday and change the delegation at the registrar once they are in place.

Respectfully,
Anita Mendez

---

**From:** Duane Reed, Director, Acquisition Integration <dreed@springwellslinen.com>
**To:** Anita Mendez
**Date:** Friday, May 8, 2026, 4:26 PM
**Subject:** ACQ-2026-02 Maumee Bend: domain cutover, Saturday, May 16

Ms. Mendez,

Revision 4 of the worksheet for Maumee Bend Towel & Linen is attached and has been approved by Mr. Rojas in Toledo and by Mr. Cooper for the web pages. I also attach the two exports from their present host, Buckeye Web Host: the DNS records and the mail accounts.

All of the new Toledo mailboxes have been created and tested. Cutover remains set for the morning of Saturday, May 16. I would be grateful if your section would have the domain ready by then.

Sincerely,
Duane Reed
