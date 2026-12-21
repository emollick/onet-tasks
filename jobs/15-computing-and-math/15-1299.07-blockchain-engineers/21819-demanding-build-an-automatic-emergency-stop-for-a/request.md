**SET-4471: Automatic stop for the Haulway bridge ("Firebreak")**
Barton Ridge Fleet Payments, Settlement Platform, Austin
Opened Wednesday 9 September 2026, 09:12, by Kavita Wong
Priority: High. Needed by end of day Thursday 10 September

Hello, and thank you for picking this one up. I know it isn't small.

Since July nothing has been watching the bridge except people. I'd like Firebreak to do it: read what both chains are doing, recognise when money is moving that shouldn't be, and shut things down quickly enough to matter. Dmitri has the plumbing on either side ready. The part that decides is yours.

He also has a ten-day recording from the mirror. Eric's team ran an exercise against the mirror in that time. He won't tell me when or what they did, which I suppose is the point.

Could you please send back:

1. **firebreak.py**, with the tests you used. It should run the way Dmitri's interface note describes.
2. **actions.csv**, what Firebreak does when it's run over the whole recording.
3. **A memo in Word, four pages at most**, addressed to me and copied to Graciela in Treasury and Lorraine in Carrier Operations. Neither of them reads code. Please cover:
   - what happened on the recording, what Firebreak did about it, what we'd still have lost and what it saved
   - the instant limit and hourly cap you want the vault to run with day to day, and what that means for Graciela's loss limit and Lorraine's carriers
   - what on-call and the Council do after it fires, through to safely reopening
   - whether we can switch it on in production at 5 p.m. this Friday, as I've told people we would, and anything that has to change first, in the contracts or around them

There's an email thread in the folder where several of us say what we think Firebreak should do. We don't all want the same thing. Please give each of us a straight answer in the memo, and don't feel bound by any of it.

Everything you need should be in the folder. If you have to assume something, say so and carry on.

Thank you, truly. I'll sleep better once this exists.

Kavita

Kavita Wong
Director, Settlement Platform Engineering
k.wong@bartonridgefleet.com
