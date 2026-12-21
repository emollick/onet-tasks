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
