All four files are ready for Marcus, but two things need attention before Saturday.

**Before Saturday**
1. **W-9s are exposed now.** The old site has 95 W-9s in its public folders, plus a bidder list, two database dumps and a full site backup. Nothing in the old `.htaccess` blocks them. This line in it would, and it touches nothing in `links_in_use.csv`. I couldn't try it on the old host:
   `RedirectMatch 404 "^/consignors/W9/|^/docs/[^/]+$|\.(sql|gz|zip)$"`
2. **The listing may already be out of date.** It was made at 8:52 Tuesday morning. Anything uploaded after that isn't in the map, and the 2612 price list isn't there. Marcus should list the files again just before he copies; any new ones need a line added.

**Where the 13,042 files go**

| Destination | Files |
|---|---|
| Public (photos, catalogs, forms, news) | 8,115 |
| Full-size originals, private | 2,205 |
| Consignor statements and agreements | 757 |
| W-9s | 95 |
| Jesse's two piles, for Dana to sort | 110 |
| Archive | 86 |
| Dropped | 1,674 |

- **Strays:** six consignor papers were loose in other folders (`docs`, `catalogs` and sale 2506's photos). They now go with Linh's.
- **Dropped:** these are thumbnails, cache, logs, system files and the 84 photos in "Sale_2311 copy". Those match the originals by name, size and date, but I couldn't compare the pictures themselves.
- **Sale 2003:** the photos and catalog dated 3/21/20 are filed here, because the register shows that sale was postponed to July.

**Testing**
- **Redirects:** I ran a full trial with stand-in files. Every old public address and every line in `links_in_use.csv` landed on the right file, or on `/portal/` for consignor papers.
- **Access:** each person's access matched the access list, and running `make_tree.sh` again changed no files.
- **Not tested:** none of this ran on kag-web1. I used nginx 1.24 (yours is 1.22) and a substitute for the `setfacl` permissions command, so Marcus should read the output of his first run.

**Good to know**
- **Short links:** `/terms` points to the 2026 terms. Someone needs to change that line in `redirects.conf` when the 2027 terms come out.
- **Disk space:** about 41 GB goes onto the 60 GB volume, and each year's photos add about 10.5 GB. It will be full in roughly a year and a half.

Files are in /work/output:
- make_tree.sh
- move_map.csv
- redirects.conf
- README.md
