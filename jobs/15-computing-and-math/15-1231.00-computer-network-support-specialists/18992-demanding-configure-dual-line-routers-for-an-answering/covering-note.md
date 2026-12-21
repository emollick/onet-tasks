Zachary, I've done the two router configs, the Dallas switch changes and a three-page cutover plan. I had no router to try them on: I checked names, references and addresses, but the commands haven't been run. Step B3 of the plan has you paste and test the Dallas router on 22 January, while it's still off the live network.

**The date has to move.** Sunday 25 January won't work. Wednesday 28 January, 02:00 to 04:00, is the only night before Elmwood shuts off when both Caddo and Cedar Elm will make their changes.

**First deadline: Thursday 22 January, 17:00.**
- Caddo needs written confirmation of the night by then, with Arjun's mobile number, which I don't have.
- Ask them to add 203.0.113.179, the current Elmwood address, as a third address. Without it, calls won't come back if you have to go back to the old router.
- Jessica needs to approve the date by noon that day. Her two other decisions are on page 1.

**What can't be done as asked**
- **Cedar Elm feed:** it stops while you're on the cable, because their form allows one address and it's on the fiber. They hold messages for 72 hours. The plan includes asking for a second address.
- **On-call portal:** it's ready on both lines, but someone has to change its DNS address by hand.
- **Calls:** calls in progress drop on each move, and new incoming calls take up to two minutes to come back.
- **Cable capacity:** all 34 seats fit, by my figures: about 8.3 Mbps needed, against 8.7 in the slowest speed test. To make room, guest Wi-Fi and camera uploads stop while you're on the cable.

**Before you paste**
- Shut Tunnel10 until the night, because Cedar Elm only reads out its key then.
- Don't paste the switch file early. It moves Dallas to the new router.
- I chose 203.0.113.67 and 192.0.2.132 for the portal.
- I left out the Lakewood VPN, Tri-County's remote access, the `mspadmin` login, SNMP "public" and telnet. Tell me if any of those is still needed.
- The plan relies on MON01 alerting you and Victoria when the line changes. I couldn't tell from the folder whether it can.

Files are in /work/output:
- DAL-R1.txt
- RCH-R1.txt
- DAL-SW1-changes.txt
- cutover-plan.docx
