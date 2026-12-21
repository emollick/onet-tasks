**Website move mtg, Tues 11/17** (typed between the Orrington walk-through and my 2:00)

There: Keith, Dana, Jesse, Linh, Thuy, Marcus, Cheyenne by phone, me. Logan, you were out so you got the action item, sorry.

Where we landed:

- New server is up and empty. Old public_html is everybody's folders since forever. We are NOT copying it over as is.
- Dana: sort everything by year, then sale number. File names don't change, the lots table needs them.
- Jesse: keep the full-size originals but not where the public can get them. His two unsorted piles go in a drop folder Dana sorts from, also not public.
- Linh: consignor papers are sitting in the public folder!! Out. Anything named C#### is hers, wherever it turned up. A logged-in consignor can see statements and agreements. W-9s are Linh and me only, not even the website. Links she's already emailed go to /portal/.
- Keith: throw nothing out except second copies and stuff the computers make (thumbnails, cache, error logs, .DS_Store and so on). Anything else we don't use goes in an archive.
- Staging shows the same photos, can't change them, never sees real consignor papers.

**ACTION: Logan, by end of day Thurs 11/19.** Marcus copies files Saturday, uploads are frozen till then.

1. **make_tree.sh**: builds the whole folder tree on the new server, live and staging, owners and permissions included. A folder for every sale in Dana's register, booked ones too, and we need to be able to add a sale later with it.
2. **move_map.csv**: one line for every file in the old listing. Columns old_path, new_path, action (move / archive / drop), note.
3. **redirects.conf**: nginx, for files whose address changes. Everything in links_in_use.csv has to land on the right thing. Page addresses are Cheyenne's, skip those.
4. **README.md**: one page for the top of the tree. What goes where, who can put things there, plus the path settings Cheyenne needs (env.example) and the ones Marcus asked for.

Marcus's email has the server details, access_list is who gets what.

Hannah
