**#web-platform** · Monday, July 13, 2026

**Diana Bergstrom** 9:06 AM
hey! so web01 is finally going away. it's the CentOS 7 box that fronts everything public at Mission Reach (site, customer ordering, partner API, driver handhelds, vendor uploads). Sven has two empty VMs waiting, web-p1 and web-p2, and Piotr's load balancers are already up in front of them. they need an OS and they need nginx, and I'd love for you to own that

**Sven Crabtree** 9:09 AM
VMs are powered off with nothing on them. they'll boot off a kickstart, I just need the files

**Diana Bergstrom** 9:14 AM
everything web01 serves today should keep working for the people who use it, and the boxes have to meet Victoria's baseline (the ITS-STD doc). cutover is this Sunday the 19th, 2 to 5 AM. web01 stays up as a fallback until it gets powered off on the 31st

**Diana Bergstrom** 9:17 AM
what I need back, in one zip:
• a kickstart for each VM
• every config file you want on them, nginx and OS side, in folders that match where they go on the box
• a setup script for whatever's left after first boot, so Sven goes from installed to serving without having to ask you anything
• a cutover note in Word, two pages max. it goes to the change board Thursday morning, so: what we need from other people before Sunday and from whom, anything that will work differently for somebody afterwards, the running order for the night, and how we back out

real files please, finished, not a sketch. Sven's going to run them as is

**Sven Crabtree** 9:20 AM
everything's in the folder. web01's apache config and redirect map, Piotr's haproxy config, the build sheet, what our repo mirror has, the partner list and their certs, and Jin's round-up of what sits behind it. the ssl log is all of last Tuesday, with the css/js and most of the image hits stripped out

**Diana Bergstrom** 9:22 AM
Wednesday end of day would be great, then I can read it before the board. thank youuu
