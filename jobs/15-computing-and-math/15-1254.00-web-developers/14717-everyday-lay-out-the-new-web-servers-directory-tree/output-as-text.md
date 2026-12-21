# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## make\_tree.sh

[Open the file](output/make_tree.sh) · shell script, 11 KB

```
#!/bin/bash
# make_tree.sh: builds /srv/kag on kag-web1 and puts owners and permissions right.
#
#   make_tree.sh                          build or repair everything
#   make_tree.sh --add 2704 2027-04-10    add a sale (number, sale date), then repair everything
#
# Run as root. Safe to run again at any time, sites live or not: it never deletes,
# moves, renames or empties anything, and only changes what is wrong.
# Added sales need no edit here; later runs find them on disk.
# If README.md is next to this script it is copied to the top of the tree.
#
# Made by the move, not here: consignors/C####/, the two piles in drop/, and what
# is inside archive/. Run this again after the copy to set their owners.

set -uo pipefail
umask 022

ROOT=/srv/kag
MEDIA=$ROOT/media
ORIG=$ROOT/originals

# Dana's register, 11/17/26: year of the sale date, then every sale in it (held, cancelled, booked).
REGISTER='
2017 1701 1702 1703 1704 1705 1706 1707 1708 1709
2018 1801 1802 1803 1804 1805 1806 1807 1808 1809 1810
2019 1901 1902 1903 1904 1905 1906 1907 1908 1909 1910 1911
2020 2001 2002 2003 2004 2005 2006 2007 2008
2021 2101 2102 2103 2104 2105 2106 2107 2108 2109 2110
2022 2201 2202 2203 2204 2205 2206 2207 2208 2209 2210 2211
2023 2301 2302 2303 2304 2305 2306 2307 2308 2309 2310 2311
2024 2401 2402 2403 2404 2405 2406 2407 2408 2409 2410 2411 2412
2025 2501 2502 2503 2504 2505 2506 2507 2508 2509 2510 2511 2512
2026 2601 2602 2603 2604 2605 2606 2607 2608 2609 2610 2611 2612 2613
2027 2701 2702 2703
'

die()  { echo "make_tree.sh: $*" >&2; exit 1; }
warn() { echo "WARNING: $*" >&2; }

# ---------------------------------------------------------------- arguments
add_sale='' add_year=''
case "${1:-}" in
  '') ;;
  --add)
    [[ $# -eq 3 && $2 =~ ^[0-9]{4}$ && $3 =~ ^20[0-9]{2}-[0-9]{2}-[0-9]{2}$ ]] && date -d "$3" >/dev/null 2>&1 \
      || die "use: make_tree.sh --add SALE YYYY-MM-DD    e.g. --add 2704 2027-04-10"
    add_sale=$2 add_year=${3:0:4}
    # 2704 is a 2027 sale, or was put off into 2028. Anything else is a typo.
    off=$(( 10#${add_year:2:2} - 10#${add_sale:0:2} ))
    (( off == 0 || off == 1 )) || die "sale $2 does not go with the date $3, nothing changed" ;;
  *) die "use: make_tree.sh   or   make_tree.sh --add SALE YYYY-MM-DD" ;;
esac

# ---------------------------------------------------------------- checks before touching anything
[[ $EUID -eq 0 ]] || die "run this as root"
command -v setfacl >/dev/null || die "setfacl is missing (apt install acl)"
for u in deploy kagweb kagstage; do getent passwd "$u" >/dev/null || die "no such user: $u"; done
for g in kag-dev kag-photo kag-docs kag-consign kagweb kagstage; do
  getent group "$g" >/dev/null || die "no such group: $g"
done
mountpoint -q /srv || warn "/srv is not a separate mount. Is the 60 GB volume mounted?"

# ---------------------------------------------------------------- helpers
new=0

# one folder: make_dir PATH OWNER GROUP MODE
make_dir() {
  [[ ! -L $1 && ( ! -e $1 || -d $1 ) ]] || die "$1 exists and is not a folder"
  if [[ ! -d $1 ]]; then mkdir -m 0700 -- "$1" || die "could not make $1"; new=$((new + 1)); fi
  [[ $(stat -c %U:%G -- "$1") == "$2:$3" ]] || chown "$2:$3" -- "$1" || die "could not set the owner of $1"
  [[ $(stat -c %a -- "$1") == "$4" ]] || chmod "$4" -- "$1" || die "could not set permissions on $1"
}

# Errors are hidden in the two functions below because people may be uploading or
# moving files while this runs. The recount at the end catches anything left wrong.

# Everything inside shared folders: folders 2775, files 664, given GROUP.
# The uploader stays the owner; what root copied stays root's. tidy GROUP PATH...
tidy() {
  local g=$1; shift
  find "$@" -mindepth 1 -nouser      -exec chown -h root  {} + 2>/dev/null
  find "$@" -mindepth 1 ! -group "$g" -exec chgrp -h "$g" {} + 2>/dev/null
  find "$@" -mindepth 1 -type d ! -perm 2775 -exec chmod 2775 {} + 2>/dev/null
  find "$@" -mindepth 1 -type f ! -perm 0664 -exec chmod 0664 {} + 2>/dev/null
}

# A private folder and everything in it: GROUP can change it, READER (optional, a site's
# PHP user) can only read, nobody else gets in. New files inherit this.
# closed PATH GROUP [READER]
closed() {
  local p=$1 g=$2 r=${3:-} d f
  make_dir "$p" root "$g" 2770
  d="u::rwx,g::rwx,${r:+u:$r:r-x,}m::rwx,o::---"
  f="u::rw-,g::rw-,${r:+u:$r:r--,}m::rw-,o::---"
  setfacl --set "$d,d:${d//,/,d:}" -- "$p" || die "setfacl failed on $p"
  find "$p" -mindepth 1 -nouser       -exec chown -h root {} + 2>/dev/null
  find "$p" -mindepth 1 ! -group "$g" -exec chgrp -h "$g" {} + 2>/dev/null
  find "$p" -mindepth 1 -type d ! -perm 2770 -exec chmod 2770 {} + 2>/dev/null
  find "$p" -mindepth 1 -type d -exec setfacl --set "$d,d:${d//,/,d:}" -- {} + 2>/dev/null
  find "$p" -type f -exec setfacl --set "$f" -- {} + 2>/dev/null
}

# which year a sale's folder is in now, blank if it has none
year_of() { local x; for x in "$MEDIA"/20[0-9][0-9]/"$1"; do [[ -d $x ]] && { x=${x%/*}; echo "${x##*/}"; return; }; done; }

# the year folders and the three folders of one sale: make_sale YEAR SALE
make_sale() {
  make_dir "$MEDIA/$1"            root root      755
  make_dir "$MEDIA/$1/$2"         root root      755    # root's, so nobody renames photos/ or catalog/
  make_dir "$MEDIA/$1/$2/photos"  root kag-photo 2775
  make_dir "$MEDIA/$1/$2/catalog" root kag-docs  2775
  make_dir "$ORIG/$1"             root root      755
  make_dir "$ORIG/$1/$2"          root kag-photo 2775
}

# tells restic --exclude-caches to skip a folder
cache_tag() {
  local t=$1/CACHEDIR.TAG tmp
  [[ -f $t && ! -L $t ]] && head -n1 -- "$t" | grep -qx 'Signature: 8a477f597d28d172789f06886806bc55' && return
  # Written next door and moved in, so root never writes through something a site left here.
  tmp=$(mktemp "${1%/*}/.tag.XXXXXX") || die "could not write in ${1%/*}"
  printf '%s\n' 'Signature: 8a477f597d28d172789f06886806bc55' \
    '# The site can rebuild everything in this folder, so backups skip it.' > "$tmp"
  chmod 644 -- "$tmp" && mv -fT -- "$tmp" "$t" || die "could not write $t"
}

# ---------------------------------------------------------------- a sale already filed under another year
if [[ -n $add_sale ]]; then
  had=$(year_of "$add_sale")
  if [[ -n $had && $had != "$add_year" ]]; then
    die "sale $add_sale is already in $had. If its date moved to $add_year, run these, then run make_tree.sh:
  mkdir -p $MEDIA/$add_year $ORIG/$add_year
  mv $MEDIA/$had/$add_sale $MEDIA/$add_year/
  mv $ORIG/$had/$add_sale $ORIG/$add_year/"
  fi
fi

# ---------------------------------------------------------------- public files, one copy, both sites read it
make_dir "$ROOT"  root root 755
make_dir "$MEDIA" root root 755
for d in forms newsletter news press email; do make_dir "$MEDIA/$d" root kag-docs 2775; done
for y in 2021 2022 2023 2024 2025 2026; do make_dir "$MEDIA/news/$y" root kag-docs 2775; done

# ---------------------------------------------------------------- full-size originals and the drop folder, not public
# These two are closed at the top folder. Files inside keep the ordinary 664 on purpose:
# a file Dana moves from drop/ into a sale keeps its permissions, and 664 is right there too.
make_dir "$ORIG" root kag-photo 750
setfacl --set u::rwx,g::r-x,g:kag-docs:r-x,m::r-x,o::--- -- "$ORIG" || die "setfacl failed on $ORIG"   # Thuy: look and copy
make_dir "$ROOT/drop" root kag-photo 2770

# ---------------------------------------------------------------- sales
while read -r y list; do
  for s in $list; do
    had=$(year_of "$s")
    make_sale "${had:-$y}" "$s"     # a sale moved to another year stays where it was moved
  done
done <<< "$REGISTER"
[[ -n $add_sale ]] && make_sale "$add_year" "$add_sale"

# every sale on disk, so added ones are looked after too
photos=() catalogs=() originals=() sales=0
for d in "$MEDIA"/20[0-9][0-9]/[0-9][0-9][0-9][0-9]; do
  [[ -d $d ]] || continue
  s=${d##*/} y=${d%/*} y=${y##*/}
  make_sale "$y" "$s"
  photos+=("$d/photos") catalogs+=("$d/catalog") originals+=("$ORIG/$y/$s") sales=$((sales + 1))
done
public_docs=("$MEDIA"/{forms,newsletter,news,press,email})
tidy kag-photo "${photos[@]}" "${originals[@]}" "$ROOT/drop"
tidy kag-docs  "${catalogs[@]}" "${public_docs[@]}"

# ---------------------------------------------------------------- consignor papers
closed "$ROOT/consignors" kag-consign kagweb      # the live site reads, staging cannot
closed "$ROOT/w9"         kag-consign             # no website at all

# ---------------------------------------------------------------- archive, root only
make_dir "$ROOT/archive" root root 700
find "$ROOT/archive" -mindepth 1 \( ! -user root -o ! -group root \) -exec chown -h root:root {} + 2>/dev/null
find "$ROOT/archive" -mindepth 1 ! -type l -perm /077 -exec chmod go-rwx {} + 2>/dev/null

# ---------------------------------------------------------------- the two sites
# Nothing inside releases/, cache/, thumbs/, sessions/ or logs/ is touched: the deploy
# script and the sites own those. No CACHEDIR.TAG in releases/ either, because deploy.sh
# counts what is in there.
make_site() {   # make_site NAME PHP_USER
  local p=$ROOT/$1 u=$2
  make_dir "$p"              root   root    755
  make_dir "$p/app"          deploy kag-dev 755      # DEPLOY_PATH
  make_dir "$p/app/releases" deploy kag-dev 755
  closed   "$p/app/shared"   kag-dev "$u"            # .env, this site's PHP reads it, the other's cannot
  make_dir "$p/cache"        "$u" "$u"      750
  make_dir "$p/thumbs"       "$u" "$u"      755      # nginx reads these
  make_dir "$p/sessions"     "$u" "$u"      700
  make_dir "$p/logs"         "$u" kag-dev   2750     # Cheyenne and Logan read
  setfacl --set u::rwx,g::r-x,o::---,d:u::rwx,d:g::r-x,d:o::--- -- "$p/logs" || die "setfacl failed on $p/logs"
  cache_tag "$p/cache"
  cache_tag "$p/thumbs"
}
make_site live    kagweb
make_site staging kagstage
closed "$ROOT/staging/consignors" kag-dev kagstage   # made-up papers only

# ---------------------------------------------------------------- README
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
if [[ -f $here/README.md && ! $here/README.md -ef $ROOT/README.md ]]; then
  cmp -s -- "$here/README.md" "$ROOT/README.md" || install -o root -g root -m 644 -- "$here/README.md" "$ROOT/README.md"
elif [[ ! -f $ROOT/README.md ]]; then
  warn "README.md was not next to this script, so it is not in $ROOT"
fi

# ---------------------------------------------------------------- recount and report
wrong=$( {
  find "${photos[@]}" "${originals[@]}" "$ROOT/drop" -mindepth 1 \( ! -group kag-photo -o -type d ! -perm 2775 -o -type f ! -perm 0664 \)
  find "${catalogs[@]}" "${public_docs[@]}"          -mindepth 1 \( ! -group kag-docs  -o -type d ! -perm 2775 -o -type f ! -perm 0664 \)
  find "$ROOT/consignors" "$ROOT/w9"                 -mindepth 1 \( ! -group kag-consign -o -type d ! -perm 2770 -o -type f ! -perm 0660 \)
  find "$ROOT/archive"                               -mindepth 1 ! -type l \( ! -user root -o -perm /077 \)
} 2>/dev/null )
echo "$ROOT: $sales sales, $new folders made this run"

misfiled=$(find "$MEDIA" -name 'C[0-9][0-9][0-9][0-9]*' 2>/dev/null)
[[ -z $misfiled ]] || warn "consignor papers in the PUBLIC folder, move them now:
$misfiled"
misfiled=$(find "$ROOT/consignors" -type f \( -iname '*w9*' -o -iname '*w-9*' \) 2>/dev/null)
[[ -z $misfiled ]] || warn "W-9s where the website can read them, move them to $ROOT/w9:
$misfiled"
if [[ -n $wrong ]]; then
  warn "still wrong, probably moved or uploaded while this ran. Run it again:
$wrong"
  exit 1
fi
exit 0
```

## move\_map.csv

[Open the file](output/move_map.csv) · CSV table, 1.5 MB

| old\_path | new\_path | action | note |
|---|---|---|---|
| public\_html/.htaccess | /srv/kag/archive/public\_html/.htaccess | archive | old site code |
| public\_html/auction.php | /srv/kag/archive/public\_html/auction.php | archive | old site code |
| public\_html/sitemap.xml | /srv/kag/archive/public\_html/sitemap.xml | archive | old site code |
| public\_html/php.ini | /srv/kag/archive/public\_html/php.ini | archive | old site code |
| public\_html/index.php | /srv/kag/archive/public\_html/index.php | archive | old site code |
| public\_html/consign.php | /srv/kag/archive/public\_html/consign.php | archive | old site code |
| public\_html/catalog\_request.php | /srv/kag/archive/public\_html/catalog\_request.php | archive | old site code |
| public\_html/google7c41e0d95ab2f613.html | /srv/kag/archive/public\_html/google7c41e0d95ab2f613.html | archive | new site code has its own at the same address |
| public\_html/contact.php | /srv/kag/archive/public\_html/contact.php | archive | old site code |
| public\_html/upcoming.php | /srv/kag/archive/public\_html/upcoming.php | archive | old site code |
| public\_html/search.php | /srv/kag/archive/public\_html/search.php | archive | old site code |
| public\_html/error\_log |   | drop | PHP error log |
| public\_html/directions.html | /srv/kag/archive/public\_html/directions.html | archive | old site code |
| public\_html/about.php | /srv/kag/archive/public\_html/about.php | archive | old site code |
| public\_html/favicon.ico | /srv/kag/archive/public\_html/favicon.ico | archive | new site code has its own at the same address |
| public\_html/404.html | /srv/kag/archive/public\_html/404.html | archive | old site code |
| public\_html/public\_html\_backup\_2022-08-03.zip | /srv/kag/archive/public\_html/public\_html\_backup\_2022-08-03.zip | archive | old backup of the whole site, 8/3/22; contents not checked, so not treated as a second copy |
| public\_html/news.php | /srv/kag/archive/public\_html/news.php | archive | old site code |
| public\_html/results.php | /srv/kag/archive/public\_html/results.php | archive | old site code |
| public\_html/info.php | /srv/kag/archive/public\_html/info.php | archive | old site code |
| public\_html/kagdb\_2023-01-15.sql.gz | /srv/kag/archive/public\_html/kagdb\_2023-01-15.sql.gz | archive | old database dump |
| public\_html/robots.txt | /srv/kag/archive/public\_html/robots.txt | archive | new site code has its own at the same address |
| public\_html/css/lightbox.css | /srv/kag/archive/public\_html/css/lightbox.css | archive | old site code |
| public\_html/css/print.css | /srv/kag/archive/public\_html/css/print.css | archive | old site code |
| public\_html/css/style\_old.css | /srv/kag/archive/public\_html/css/style\_old.css | archive | old site code |
| public\_html/css/style.css | /srv/kag/archive/public\_html/css/style.css | archive | old site code |
| public\_html/css/admin.css | /srv/kag/archive/public\_html/css/admin.css | archive | old site code |
| public\_html/consignors/index.html | /srv/kag/archive/public\_html/consignors/index.html | archive | old site code |
| public\_html/consignors/2023/C0920\_stmt\_2301.pdf | /srv/kag/consignors/C0920/C0920\_stmt\_2301.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0644\_stmt\_2308.pdf | /srv/kag/consignors/C0644/C0644\_stmt\_2308.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0810\_stmt\_2305.pdf | /srv/kag/consignors/C0810/C0810\_stmt\_2305.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0573\_stmt\_2304.pdf | /srv/kag/consignors/C0573/C0573\_stmt\_2304.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0184\_stmt\_2306.pdf | /srv/kag/consignors/C0184/C0184\_stmt\_2306.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0330\_stmt\_2309.pdf | /srv/kag/consignors/C0330/C0330\_stmt\_2309.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0561\_stmt\_2309.pdf | /srv/kag/consignors/C0561/C0561\_stmt\_2309.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0244\_stmt\_2302.pdf | /srv/kag/consignors/C0244/C0244\_stmt\_2302.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0910\_stmt\_2305.pdf | /srv/kag/consignors/C0910/C0910\_stmt\_2305.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0780\_stmt\_2302.pdf | /srv/kag/consignors/C0780/C0780\_stmt\_2302.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0644\_stmt\_2311.pdf | /srv/kag/consignors/C0644/C0644\_stmt\_2311.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0152\_stmt\_2309.pdf | /srv/kag/consignors/C0152/C0152\_stmt\_2309.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0209\_stmt\_2302.pdf | /srv/kag/consignors/C0209/C0209\_stmt\_2302.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0928\_stmt\_2302.pdf | /srv/kag/consignors/C0928/C0928\_stmt\_2302.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0368\_stmt\_2303.pdf | /srv/kag/consignors/C0368/C0368\_stmt\_2303.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0681\_stmt\_2302.pdf | /srv/kag/consignors/C0681/C0681\_stmt\_2302.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0615\_stmt\_2307.pdf | /srv/kag/consignors/C0615/C0615\_stmt\_2307.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0150\_stmt\_2305.pdf | /srv/kag/consignors/C0150/C0150\_stmt\_2305.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0910\_stmt\_2307.pdf | /srv/kag/consignors/C0910/C0910\_stmt\_2307.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0644\_stmt\_2306.pdf | /srv/kag/consignors/C0644/C0644\_stmt\_2306.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0193\_stmt\_2310.pdf | /srv/kag/consignors/C0193/C0193\_stmt\_2310.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0432\_stmt\_2304.pdf | /srv/kag/consignors/C0432/C0432\_stmt\_2304.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0280\_stmt\_2308.pdf | /srv/kag/consignors/C0280/C0280\_stmt\_2308.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0476\_stmt\_2307.pdf | /srv/kag/consignors/C0476/C0476\_stmt\_2307.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0244\_stmt\_2305.pdf | /srv/kag/consignors/C0244/C0244\_stmt\_2305.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0403\_stmt\_2311.pdf | /srv/kag/consignors/C0403/C0403\_stmt\_2311.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0405\_stmt\_2304.pdf | /srv/kag/consignors/C0405/C0405\_stmt\_2304.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0780\_stmt\_2303.pdf | /srv/kag/consignors/C0780/C0780\_stmt\_2303.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0782\_stmt\_2309.pdf | /srv/kag/consignors/C0782/C0782\_stmt\_2309.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0780\_stmt\_2305.pdf | /srv/kag/consignors/C0780/C0780\_stmt\_2305.pdf | move | consignor statement, not public |
| public\_html/consignors/2023/C0318\_stmt\_2306.pdf | /srv/kag/consignors/C0318/C0318\_stmt\_2306.pdf | move | consignor statement, not public |

… (12,983 more rows in the original file)

## README.md

[Open the file](output/README.md) · text, 3 KB

# /srv/kag: what goes where

Everything is filed by **year of the sale date, then sale number**. The live and staging sites read the same photos.

| Folder | What goes in it | Who can change it | Who can see it |
|---|---|---|---|
| `media/2026/2612/photos/` | Web-size lot photos, walk-through video | Dana, Jesse | Public |
| `media/2026/2612/catalog/` | Catalog, addenda, price list | Dana, Thuy | Public |
| `media/forms/`, `newsletter/`, `news/2026/`, `press/`, `email/` | Forms, newsletters, news and press pictures, pictures in emails | Dana, Thuy | Public |
| `originals/2026/2612/` | Full-size originals | Dana, Jesse | Thuy can look and copy |
| `drop/` | Unsorted photos for Dana to sort | Dana, Jesse | Nobody else |
| `consignors/C0412/` | Statements and agreements | Linh, Hannah | That consignor, logged in |
| `w9/` | W-9s | Linh, Hannah | Not even the website |
| `archive/` | Old site, database dumps | Marcus | Nobody else |
| `live/`, `staging/` | Site code, cache, thumbnails, logs | Deploy script | Cheyenne, Logan |
| `staging/consignors/` | Made-up papers only | `deploy` login | Staging site |

**Rules**

- Never rename a file once it is in a sale. The lots table looks it up by name.
- No folders inside `photos/`, `catalog/` or a `C####/` folder. The site will not look in them.
- A file named `C####` never goes in `media/`. W-9s go in `w9/`, never in `consignors/`. Linh makes the folder for a new consignor.
- **New sale:** Marcus runs `make_tree.sh --add 2704 2027-04-10` as root. If a date slips into another year, run the same line with the new date and it prints how to move the folder.
- **Can't change a file you should be able to?** Marcus runs `make_tree.sh`. It fixes permissions and deletes nothing.

## Settings for Cheyenne

`DEPLOY_PATH` is `/srv/kag/live/app` or `/srv/kag/staging/app`. Each site's `.env` goes in `shared/` under that.

```
# production
MEDIA_ROOT=/srv/kag/media
PHOTO_PATTERN={year}/{sale}/photos/{file}
SALE_DOC_PATTERN={year}/{sale}/catalog/{file}
CONSIGNOR_ROOT=/srv/kag/consignors
CONSIGNOR_PATTERN={consignor}/{file}
CACHE_DIR=/srv/kag/live/cache
THUMB_DIR=/srv/kag/live/thumbs
SESSION_DIR=/srv/kag/live/sessions
LOG_DIR=/srv/kag/live/logs
```

```
# staging
MEDIA_ROOT=/srv/kag/media
PHOTO_PATTERN={year}/{sale}/photos/{file}
SALE_DOC_PATTERN={year}/{sale}/catalog/{file}
CONSIGNOR_ROOT=/srv/kag/staging/consignors
CONSIGNOR_PATTERN={consignor}/{file}
CACHE_DIR=/srv/kag/staging/cache
THUMB_DIR=/srv/kag/staging/thumbs
SESSION_DIR=/srv/kag/staging/sessions
LOG_DIR=/srv/kag/staging/logs
```

Debian's session clean-up only covers PHP's default folder, so the app has to clear old files from `SESSION_DIR` itself.

## Settings for Marcus

| | Live | Staging |
|---|---|---|
| Document root | `/srv/kag/live/app/current/public` | `/srv/kag/staging/app/current/public` |
| `/media/` | `/srv/kag/media/` | `/srv/kag/media/` |
| `/thumbs/` | `/srv/kag/live/thumbs/` | `/srv/kag/staging/thumbs/` |

- `redirects.conf` goes in the live server block only. Use `location ^~` for `/media/` and `/thumbs/`, so nothing uploaded there can run as PHP.
- `http://` and `kenduskeagauction.com` must redirect to `https://www.` with the path kept. Printed links rely on it.
- The app logs are in `LOG_DIR`, not `/var/log`, and need their own rotation.

## redirects.conf

[Open the file](output/redirects.conf) · CONF file, 8 KB

```
# redirects.conf: old file addresses to new ones, www.kenduskeagauction.com
#
# Include anywhere inside the live server { } block. Every line is a server-level
# "rewrite", which nginx runs before it picks a location, so these work whatever
# location blocks the site has (including "location ^~ /media/").
# Each old address goes to its new one in a single hop. /media/ is MEDIA_ROOT.
#
# Not here:
#   - pages (.php, .html): Cheyenne's.
#   - http:// to https://, and kenduskeagauction.com to www: those belong in the server
#     blocks and have to keep the path. The old .htaccess did both.
#   - originals, drop piles, thumbnails, archived files: no public address any more, so 404.

# --- consignor papers, wherever they used to be: log in and find them there
rewrite "^/(?:consignors|docs|catalogs?|media)/(?:.*/)?C[0-9]{4}_[^/]*[.]pdf$" /portal/ permanent;

# --- short addresses on print ads, flyers and the gallery sign
# Temporary (302) so browsers do not remember them: the file behind them changes,
# e.g. /terms when the 2027 terms come out. Change it here.
rewrite "^/bidform/?$"    /media/forms/absentee_bid_form.pdf redirect;
rewrite "^/terms/?$"      /media/forms/buyer_terms_2026.pdf redirect;
rewrite "^/sell/?$"       /media/forms/how_to_consign.pdf redirect;
rewrite "^/lighthouse/?$" /media/2025/2511/catalog/2511_catalog_FINAL_rev2.pdf redirect;
rewrite "^/sleds/?$"      /media/2026/2610/catalog/2610_catalog_FINAL.pdf redirect;

# --- forms, newsletters, news, press, pictures in sent emails
rewrite "^/forms/([\w-]+[.]pdf)$"                    /media/forms/$1 permanent;
rewrite "^/(?:docs/)?newsletter/([\w-]+[.]pdf)$"     /media/newsletter/$1 permanent;
rewrite "^/images/news/([0-9]{4})/([\w-]+[.]\w+)$"   /media/news/$1/$2 permanent;
rewrite "^/images/(press|email)/([\w-]+[.]\w+)$"     /media/$1/$2 permanent;

# --- catalogs, addenda, price lists (/catalog/ is from the 2019 site)
rewrite "^/catalogs?/(catalog_(1[78])([0-9]{2})[.]pdf)$"                /media/20$2/$2$3/catalog/$1 permanent;
rewrite "^/catalogs?/(?:prices/)?(KAG_(2[1-4])([0-9]{2})_\w+[.]pdf)$"   /media/20$2/$2$3/catalog/$1 permanent;
rewrite "^/catalogs?/(?:prices/)?((2[56])([0-9]{2})_\w+[.]pdf)$"        /media/20$2/$2$3/catalog/$1 permanent;
# 2019 and 2020 were named by date
rewrite "^/catalogs?/((?:Cat|Prices)2019-01-01[.]pdf)$" /media/2019/1901/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2019-02-09[.]pdf)$" /media/2019/1902/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2019-03-16[.]pdf)$" /media/2019/1903/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2019-04-13[.]pdf)$" /media/2019/1904/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2019-05-04[.]pdf)$" /media/2019/1905/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2019-06-15[.]pdf)$" /media/2019/1906/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2019-07-20[.]pdf)$" /media/2019/1907/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2019-08-24[.]pdf)$" /media/2019/1908/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2019-09-21[.]pdf)$" /media/2019/1909/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2019-10-12[.]pdf)$" /media/2019/1910/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2019-11-30[.]pdf)$" /media/2019/1911/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2020-01-01[.]pdf)$" /media/2020/2001/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2020-02-15[.]pdf)$" /media/2020/2002/catalog/$1 permanent;
# 2003 was first set for 3/21/20 and held 7/18/20
rewrite "^/catalogs?/((?:Cat|Prices)(?:2020-03-21|2020-07-18)[.]pdf)$" /media/2020/2003/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2020-05-02[.]pdf)$" /media/2020/2004/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2020-08-22[.]pdf)$" /media/2020/2005/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2020-09-19[.]pdf)$" /media/2020/2006/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2020-10-17[.]pdf)$" /media/2020/2007/catalog/$1 permanent;
rewrite "^/catalogs?/((?:Cat|Prices)2020-11-28[.]pdf)$" /media/2020/2008/catalog/$1 permanent;

# --- photos, 2025 on. Old addresses start with the sale number, new ones with the year, so no loop.
rewrite "^/media/(2[56])([0-9]{2})/([\w-]+[.](?:jpg|mp4))$" /media/20$1/$1$2/photos/$3 permanent;

# --- photos, 2023 and 2024 (/photos/2023/ is from before March 2023; "Sale_2311 copy" was the same photos)
rewrite "^/Photos/Sale_(2[34])([0-9]{2})(?: copy)?/([\w-]+[.]jpg)$" /media/20$1/$1$2/photos/$3 permanent;
rewrite "^/photos/2023/(2[34])([0-9]{2})/([\w-]+[.]jpg)$"           /media/20$1/$1$2/photos/$3 permanent;

# --- photos, 2021 and 2022, by folder name
rewrite "^/photos/2021/New Years Day/([\w-]+[.]jpg)$" /media/2021/2101/photos/$1 permanent;
rewrite "^/photos/2021/Coins Feb/([\w-]+[.]jpg)$" /media/2021/2102/photos/$1 permanent;
rewrite "^/photos/2021/Hampden Estate(?: - extra)?/([\w-]+[.]jpg)$" /media/2021/2103/photos/$1 permanent;
rewrite "^/photos/2021/Spring Equip/([\w-]+[.]jpg)$" /media/2021/2104/photos/$1 permanent;
rewrite "^/photos/2021/Moosehead Camp/([\w-]+[.]jpg)$" /media/2021/2105/photos/$1 permanent;
rewrite "^/photos/2021/Summer Americana/([\w-]+[.]jpg)$" /media/2021/2106/photos/$1 permanent;
rewrite "^/photos/2021/Nautical[+ ]Art/([\w-]+[.]jpg)$" /media/2021/2107/photos/$1 permanent;
rewrite "^/photos/2021/Brewer Tool/([\w-]+[.]jpg)$" /media/2021/2108/photos/$1 permanent;
rewrite "^/photos/2021/Fall Sporting/([\w-]+[.]jpg)$" /media/2021/2109/photos/$1 permanent;
rewrite "^/photos/2021/Jewelry Nov/([\w-]+[.]jpg)$" /media/2021/2110/photos/$1 permanent;
rewrite "^/photos/2022/New Years Day/([\w-]+[.]jpg)$" /media/2022/2201/photos/$1 permanent;
rewrite "^/photos/2022/Coins Feb/([\w-]+[.]jpg)$" /media/2022/2202/photos/$1 permanent;
rewrite "^/photos/2022/Clocks & Instruments/([\w-]+[.]jpg)$" /media/2022/2203/photos/$1 permanent;
rewrite "^/photos/2022/Spring Equip/([\w-]+[.]jpg)$" /media/2022/2204/photos/$1 permanent;
rewrite "^/photos/2022/Ellsworth Restaurant/([\w-]+[.]jpg)$" /media/2022/2205/photos/$1 permanent;
rewrite "^/photos/2022/Dover Farmhouse(?: - extra)?/([\w-]+[.]jpg)$" /media/2022/2206/photos/$1 permanent;
rewrite "^/photos/2022/Summer Americana/([\w-]+[.]jpg)$" /media/2022/2207/photos/$1 permanent;
rewrite "^/photos/2022/Nautical[+ ]Art/([\w-]+[.]jpg)$" /media/2022/2208/photos/$1 permanent;
rewrite "^/photos/2022/Canoe Collection/([\w-]+[.]jpg)$" /media/2022/2209/photos/$1 permanent;
rewrite "^/photos/2022/Fall Sporting/([\w-]+[.]jpg)$" /media/2022/2210/photos/$1 permanent;
rewrite "^/photos/2022/Jewelry Nov/([\w-]+[.]jpg)$" /media/2022/2211/photos/$1 permanent;

# --- photos, 2019 and 2020, by sale date MMDDYY (/jpgs/ is from the 2019 site)
rewrite "^/(?:images/auctions|jpgs)/010119/(\w+[.](?:jpg|JPG))$" /media/2019/1901/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/020919/(\w+[.](?:jpg|JPG))$" /media/2019/1902/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/031619/(\w+[.](?:jpg|JPG))$" /media/2019/1903/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/041319/(\w+[.](?:jpg|JPG))$" /media/2019/1904/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/050419/(\w+[.](?:jpg|JPG))$" /media/2019/1905/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/061519/(\w+[.](?:jpg|JPG))$" /media/2019/1906/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/072019/(\w+[.](?:jpg|JPG))$" /media/2019/1907/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/082419/(\w+[.](?:jpg|JPG))$" /media/2019/1908/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/092119/(\w+[.](?:jpg|JPG))$" /media/2019/1909/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/101219/(\w+[.](?:jpg|JPG))$" /media/2019/1910/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/113019/(\w+[.](?:jpg|JPG))$" /media/2019/1911/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/010120/(\w+[.](?:jpg|JPG))$" /media/2020/2001/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/021520/(\w+[.](?:jpg|JPG))$" /media/2020/2002/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/032120/(\w+[.](?:jpg|JPG))$" /media/2020/2003/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/082220/(\w+[.](?:jpg|JPG))$" /media/2020/2005/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/091920/(\w+[.](?:jpg|JPG))$" /media/2020/2006/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/101720/(\w+[.](?:jpg|JPG))$" /media/2020/2007/photos/$1 permanent;
rewrite "^/(?:images/auctions|jpgs)/112820/(\w+[.](?:jpg|JPG))$" /media/2020/2008/photos/$1 permanent;
```
