# Store 118 device fixes: notes from Monday 13 April

There: Sergio, Keisha, Janet, Thomas, Samuel, you, me. Mason's out this week, but his findings are in the folder.

- Everyone's fine with fencing the devices off. Patch what can be patched, box in what can't.
- Thomas, Janet, Keisha and Samuel have all said what their gear needs to talk to. It's in the email thread, so go by that. The flow export is there for addresses and ports.
- Window is Thursday 23 April, 10 PM to 4 AM. Store's closed, Keisha and Sergio will be on site. The owners load their own firmware that night.
- The 2 AM scale job has to run as normal.
- Kathryn takes it to change board on Monday 20 April.
- If it goes well we copy it to the other 40 stores, so stick to the network standard.

**Action item (you): design the fix for store 118.** I need two things by end of day Friday 17 April:

1. **The switch change file (.txt).** Sergio pastes it into SW-118-01 on the night, so it needs to be the real config: new VLANs, port moves, access lists, the switch's own fixes, and the back-out.
2. **The design document (.docx).** This is for Kathryn's board and for the device owners. Cover:
   - what we're doing about each finding, D-01 to D-11
   - old and new address for every device
   - what's allowed to talk to what, and why
   - the order of work for the night
   - how we check it worked
   - what's still exposed afterwards, and until when

Keep the document to something people will read, 6 to 8 pages or so. No need to write up the test again, they've all seen it.

Everything's in the folder: findings and device list, the email thread, Sergio's switch capture, the flow export and the network standard.

Thanks!
Emily
