**From:** Jacqueline Sanders, Manager, Web and Applications, Table Rock Analytical Laboratories
**Sent:** Monday, January 12, 2026 8:06 AM
**Subject:** FW: trweb02 tree needed

This one is yours. Read what Tuan attached before you draw anything, all of it.

I want three files, by Wednesday, January 21:

1. `build-tree.sh`. Bash. Creates the whole tree on trweb02: directories, owners, groups, modes, ACLs, links, SELinux labels. Run as root. It must be safe to run twice, and `--prefix /some/dir` must build the same tree under a scratch directory, because Tuan will rehearse it on trtest09 first. It copies no data and deletes nothing.
2. `path-map.csv`. One line for every item in the trweb01 inventory, D001 to the last, in order. Columns: item, old_path, action, new_path, owner, group, mode, note. Where one old directory fans out into many, write the pattern. No blanks and no "TBD".
3. `directory-standard.docx`. Eight pages at most. The tree and the rule behind each branch. The space arithmetic to 31 December 2026, by volume. Who asked for what and did not get it, and why, in words I can send them. An appendix with the exact lines that depend on the tree, for Tuan to paste: nginx, php-fpm, sshd, fstab, SELinux, backup include list.

Where people want things that cannot all be had, decide. Tell me what you decided. Do not send me options.

I will read every line. So will Tuan.

Jacqueline Sanders

---------- Forwarded message ----------
**From:** Tuan Le, Infrastructure
**Sent:** Friday, January 9, 2026 4:12 PM
**To:** Jacqueline Sanders
**Subject:** trweb02 tree needed

Jacqueline,

Everybody has answered. I need the tree from your side by the 21st so that I can rehearse it, then run it on trweb02 in the week of the 26th. The copy is Saturday the 31st.

Attached:

- my build sheet for trweb02
- the inventory and the config bundle from trweb01
- report store counts by month, from Ben
- the LabStream file exchange spec
- Mark's SFTP partner list
- IT-STD-07 and Opal's QA-014
- the thread with what each person wants

If something has to be typed outside the script, give me the line, not a description of it.

Tuan
