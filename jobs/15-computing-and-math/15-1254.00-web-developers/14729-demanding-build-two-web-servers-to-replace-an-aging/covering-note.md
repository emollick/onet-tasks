Diana, the zip has everything you asked for, plus a drafted variance request. **I had no RHEL or nginx machine to run it on.** Sven should build web-p1 first and web-p2 once that one is right.

I replayed all 13,393 requests from last Tuesday's log through a model of the nginx files, and every one went where web01 sent it. `setup.sh` has only been run with stand-ins for the system commands. It ends with a readiness check that names who can fix each failure.

**Please send the variance request to Victoria as soon as you get this.** She needs two working days and it has to be approved in writing. It's unsigned, with your name and the date left blank. It covers two things her standard rules out:
- **Handhelds:** the 143 units only speak TLS 1.0. I gave them their own address, 203.0.113.41, open only to the networks they use now.
- **Two EDI partners:** Hill Country Creamery's and Guadalupe Paper's certificates rely on SHA-1 signatures, which RHEL 9 refuses. Neither can be replaced before Sunday.

If she refuses one, pod (handhelds) or api (partners) stays on web01 and the rest still moves. That only lasts until web01 is powered off on the 31st.

**Other things to know before the board:**
- **Five customer locations will lose the ordering site.** They're on Internet Explorer 9, which the standard no longer allows. Their IP addresses are in the note, and someone should call them.
- **Piotr has to raise a load balancer timeout.** Otherwise AR's longer statement runs get cut off at five minutes; three of last Tuesday's five ran past that.
- **Every app server's firewall only accepts web01 today.** Jin has to open them to the new servers.
- **The nightly product feed and Danielle's publishing must go to both new servers.** They also have to keep going to web01 until the 31st, or it stops being a usable fallback.
- **The last 14 lines of Danielle's redirect list have never worked**, and I kept it that way. For example, `/Catering` gives "not found" today.

I assumed Jin's team runs the app server firewalls and Sven controls access to the spec sheet share. Please correct the note if either is wrong.

Files are in output/:
- web01-replacement.zip (Sven starts with `README.txt`; your two documents are in `docs/`)
