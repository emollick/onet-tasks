**Hoyt & Lathrop Supply Company**  
**Web Services and Infrastructure, Tuesday August 11, 2026**  
Notes by Peggy Mitchell. Present: Terrence Martinez, Brandon Parker, Emily Lynch, Arjun Romero, Cheryl Torres, Andrea Alvarado

**Where we are**

- web03 is still CentOS 7 and Apache. Our insurer wants it off the network by August 31.
- Terrence has web11 up as a bare Ubuntu 24.04 install. We agreed on nginx.
- Four sites move: www, trade, docs and careers. counter is retired.
- No site code changes. Arjun has careers on PHP 8.3 already.
- Emily: the two portal servers don't share sessions, so a signed-in contractor has to stay on the same one.
- Cheryl's redirects.csv replaces the redirects in the old Apache config. Old links should land on the new page in one hop, whichever of our four public names they came in on.

**Action item 3: web11 setup. Andrea, due Tuesday August 18**

Write the complete setup for web11 and send it to Terrence and me as one zip, web11-build.zip, containing:

1. **etc/** Every configuration file we add or change on web11, in the folders where it will sit on the server. That covers the operating system as well as nginx and PHP.
2. **setup.sh** Takes the server from where it is in web11-first-boot.txt to ready for the site files. Terrence runs it as root. It has to be safe to run a second time if something stops it partway.
3. **Install sheet** (Word or PDF, two pages at most). Terrence works from this at the console on Thursday the 20th, so put the steps in order, with what he should see after each one. Include what has to happen on Sunday the 23rd at go-live.

Visitors should see the sites behave as they do on web03, except where the build sheet or the web server standard (WS-07) says otherwise.

**Files**

- web11-build-sheet.xlsx, web11-first-boot.txt
- WS-07-web-server-standard.docx
- web03-vhosts.conf, careers-htaccess.txt, web03-system.txt
- redirects.csv
