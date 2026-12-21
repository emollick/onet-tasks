**From:** Ruth Choi <ruth.choi@sandlakefoodservice.com>
**To:** Vincent Arnold <vincent.arnold@sandlakefoodservice.com>
**Cc:** Winona Lynch <winona.lynch@sandlakefoodservice.com>
**Date:** Thursday, November 19, 2026, 8:52 AM
**Subject:** VR-210 decoder, need by Tuesday 11/24

Vincent,

I need you to finish the decoder for the Marrowby VR-210 truck recorders. Marrowby has closed and FleetView went off on September 30, so we can pull the memory from a recorder but can no longer read it. We have 412 tractors on 3.x firmware and 731 on 4.x, and Claims will keep sending us these.

The first one that matters is SL-5316, the Landstreet Road collision on November 10. Winona has to give the recorder data to the other side. She will work from your CSVs and so will their expert. They will look hardest at the speed, the braking and the clock time in the seconds around the collision.

Otis got partway before he retired. His notes and script are in the folder, along with the images, what we saved from FleetView for two reference trucks, Isabella's drive test, the Marrowby service guide and our output standard, LTS-07.

Please send me:

1. **vr210_decode.py**. One script that reads any VR-210 image we have, 3.x or 4.x, and writes the LTS-07 files.
2. **The LTS-07 CSV files** from your script for all three images: SL-4471, SL-5208 and SL-5316.
3. **VR-210_format.docx**. A description of the memory format, complete enough that an examiner at another lab could write their own decoder from it without seeing our code. Say how you established each field, what is still not known, and how you tested the script and what the tests showed. If our output differs from FleetView anywhere, list where and why. Include a short section on SL-5316 covering what a reader of those files needs to know before relying on them.

I don't need a claim report or an opinion on fault. Anna Rice's group handles that.

The images are the working copies. Jeremy has the originals, and the hashes are in the acquisition log.

Thanks,
Ruth

Ruth Choi
Manager, Digital Forensics Lab, Corporate Risk
Sandlake Foodservice Group, Orlando, FL
