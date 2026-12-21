**From:** Teresa Riley
**To:** Kevin Tesfaye
**Date:** Tuesday, July 14, 2026, 10:52 AM
**Subject:** SFTP02 config, need it by Thursday noon

Kevin,

Between two meetings so this is quick. The VM for the new partner SFTP server (MCA-SFTP02) is up and the OS is on it, nothing else. I need you to do the server configuration so it meets Priya's functional spec. Marcus runs it from the console Thursday night and Joshua moves the public address Saturday morning, so there's no slack after that.

What I want from you is one zip, sftp02-build.zip, with:

- the config files, laid out in folders the way they sit on the server (etc/ssh/..., etc/nftables.conf and so on)
- one build script, build.sh, that takes the box from where it is now to finished: disk, accounts, keys, folders, quotas, configs in place, services on. Marcus unzips it, runs it as root, and that's it. He shouldn't be typing in partner names or pasting keys. If it dies halfway he needs to be able to run it again without wrecking anything, and it must never wipe a data disk that already has something on it.

Attached:

- Priya's functional spec, v1.2, which I approved Friday
- her partner register from yesterday, with all the addresses, keys, quotas and so on
- John's Linux/SSH baseline, rev 6. It applies to whatever the spec doesn't cover
- what Marcus captured off the box yesterday, so you can see exactly what's there

You can't get on the VM before Thursday, so check what you can on your own machine. The old SFTP host keys are already sitting on the new server in /root/hostkeys. Use those, I don't want 17 partners calling Saturday about a changed key.

No write-up needed, Priya already has the docs. Just comment the files where the next person would wonder why.

Thanks,
Teresa
