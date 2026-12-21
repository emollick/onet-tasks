# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## build-tree.sh

[Open the file](output/build-tree.sh) · shell script, 20 KB

```
#!/bin/bash
#
# build-tree.sh - directory tree for trweb02.tablerockanalytical.com
#
#   build-tree.sh                     build on this server (trweb02)
#   build-tree.sh --prefix /some/dir  build the same tree under /some/dir (rehearsal, trtest09)
#
# Run as root. Safe to run again at any time, also when the tree is full and in use: it looks
# only at the directories named below, never at what is in them. It creates what is missing and
# corrects owner, group, mode and ACL of what is there. It copies nothing, deletes nothing, and
# never moves a "current" link that exists. A second run reports "created 0, corrected 0".
#
# It also creates group xf-lbws (2300) and adds existing logins to groups. Groups belong to the
# whole machine, so this happens with --prefix too.
#
# Outside the script, see the appendix of directory-standard.docx: fstab bind mount, booleans,
# sshd, nginx, php-fpm, cron, backup include list.
#
# Run it again every December with LAST_YEAR raised by one. It makes the coming year's
# directories. Reasons for every branch are in directory-standard.docx, section 2.

set -Eeuo pipefail
trap 'echo "build-tree: stopped at line $LINENO: $BASH_COMMAND" >&2' ERR
export LC_ALL=C
export PATH=/usr/sbin:/usr/bin:/sbin:/bin
umask 022

FIRST_YEAR=2013        # oldest record
FIRST_FAST_YEAR=2021   # oldest year of last issue on the fast disk on the day of the copy
LAST_YEAR=2027         # this year and the next
FIRST_OPEN_MONTH=23L   # December 2023: oldest login month that LabStream can still amend

# ---------------------------------------------------------------------------- command line

PREFIX=''
usage() { echo "usage: ${0##*/} [--prefix /absolute/dir]"; }
die()   { echo "build-tree: $*" >&2; exit 1; }

while [ $# -gt 0 ]; do
  case $1 in
    --prefix)   [ $# -ge 2 ] || die "--prefix needs a directory"; PREFIX=$2; shift 2 ;;
    --prefix=*) PREFIX=${1#*=}; shift; [ -n "$PREFIX" ] || die "--prefix needs a directory" ;;
    -h|--help)  usage; exit 0 ;;
    *)          usage >&2; exit 2 ;;
  esac
done

if [ -n "$PREFIX" ]; then
  [[ $PREFIX = /* ]] || die "--prefix must be an absolute path"
  while [[ $PREFIX = */ ]]; do PREFIX=${PREFIX%/}; done
  [ -n "$PREFIX" ] || die "--prefix / is the real tree. Leave the option out for that."
fi

# ------------------------------------------------ checks, before anything is changed

[ "$(id -u)" = 0 ] || die "run as root"
cd /

for c in getent groupadd usermod runuser setfacl getfacl stat findmnt mountpoint; do
  command -v "$c" >/dev/null || die "command not found: $c"
done

check_uid() {
  [ "$(id -u "$1" 2>/dev/null)" = "$2" ] || die "login $1 must exist with uid $2"
  [ "$1" = trarchive ] || [ "$(id -gn "$1")" = "$1" ] || die "login $1 must have primary group $1"
}
check_gid() { [ "$(getent group "$1" | cut -d: -f3)" = "$2" ] || die "group $1 must exist with gid $2"; }

while read -r login uid; do check_uid "$login" "$uid"; done <<'LOGINS'
nginx 991
deploy 2001
corpweb 2010
portal 2011
corpweb-stg 2020
portal-stg 2021
lims 2030
exporter 2032
trarchive 2040
content 2045
xf-payette 2101
xf-canyonag 2102
xf-stdw 2103
xf-lbws-a 2104
xf-lbws-b 2105
xf-highdes 2106
xf-oldtrail 2107
xf-magicv 2108
xf-gemline 2109
LOGINS
check_gid records 2200
check_gid webdev 2201
check_gid sftp-only 2202

SELINUX=no
if command -v selinuxenabled >/dev/null && selinuxenabled; then SELINUX=yes; fi

if [ -z "$PREFIX" ]; then
  # An unmounted volume would put the tree on the system disk without anybody noticing.
  for m in /var /var/log /srv/www /srv/data /srv/archive; do
    findmnt -rn -M "$m" >/dev/null || die "$m is not mounted"
  done
  [ "$(findmnt -rn -o FSTYPE -M /srv/archive | tail -1)" = nfs4 ] || die "/srv/archive is not the NAS export"
  [ "$SELINUX" = yes ] || die "SELinux is off. This server must be enforcing."
  for c in semanage restorecon; do
    command -v "$c" >/dev/null || die "command not found: $c (dnf install policycoreutils-python-utils)"
  done
else
  mkdir -p -- "$PREFIX"
  runuser -u trarchive -- test -x "$PREFIX" || die "login trarchive cannot enter $PREFIX. Use a prefix that every login can reach."
fi

# ------------------------------------------------------------------------------- helpers

created=0 corrected=0 problems=0 joined=no
DIRS=() LINKS=() EXPECT=()

say()     { printf '%-9s %s\n' "$1" "$2"; }
problem() { say PROBLEM "$1" >&2; problems=$((problems + 1)); }

# base PATH: a directory that belongs to the operating system. Made if missing, otherwise left alone.
base() {
  local p=$PREFIX$1
  [ -d "$p" ] || { mkdir -m 0755 -- "$p"; say created "$p"; created=$((created + 1)); }
}

# d PATH OWNER GROUP MODE [ACL]
# MODE is what stat shows at the end. With an ACL its middle digit is the ACL mask.
d() {
  local p=$PREFIX$1 own=$2 grp=$3 mode=$4 acl=${5:-} new=no fix=no was
  if [ ! -e "$p" ] && [ ! -L "$p" ]; then
    mkdir -m 0700 -- "$p"; setfacl -b -k -- "$p"; new=yes     # nothing inherited from the directory above
  elif [ ! -d "$p" ] || [ -L "$p" ]; then
    problem "$p exists and is not a directory. Left as it is."; return 0
  fi
  if [ "$(stat -c %U:%G -- "$p")" != "$own:$grp" ]; then chown -- "$own:$grp" "$p"; fix=yes; fi
  # five digits, because chmod 0755 leaves an inherited setgid bit on a directory
  if [ "$(stat -c %04a -- "$p")" != "$mode" ]; then chmod -- "0$mode" "$p"; fix=yes; fi
  if [ -n "$acl" ]; then
    was=$(getfacl -cpE -- "$p"); setfacl -m "$acl" -- "$p"
    [ "$(getfacl -cpE -- "$p")" = "$was" ] || fix=yes
  fi
  if   [ $new = yes ]; then say created   "$p"; created=$((created + 1))
  elif [ $fix = yes ]; then say corrected "$p"; corrected=$((corrected + 1)); fi
  DIRS+=("$p"); EXPECT+=("$own:$grp $mode $p")
}

# a PATH: a directory on the archive. Root is squashed there, so everything, looking included,
# is done as trarchive. No ACL and no SELinux label exists on that export.
arch() { runuser -u trarchive -- "$@"; }
a() {
  local p=$PREFIX$1 s
  if ! arch test -e "$p"; then
    arch mkdir -- "$p"; arch chmod 2750 "$p"
    say created "$p"; created=$((created + 1))
  elif [ "$(arch stat -c %04a -- "$p")" != 2750 ]; then
    arch chmod 2750 "$p"; say corrected "$p"; corrected=$((corrected + 1))
  fi
  s=$(arch stat -c '%F %u:%g %04a' -- "$p")
  [ "$s" = "directory 2040:2200 2750" ] || problem "$p is $s, should be directory 2040:2200 2750"
  ARCH_N=$((ARCH_N + 1))
}

# l TARGET LINK: relative, so that the links are right under a prefix as well
l() {
  local p=$PREFIX$2
  if [ -L "$p" ]; then
    [ "$(readlink -- "$p")" = "$1" ] || problem "$p points to $(readlink -- "$p"), should be $1. Left as it is."
  elif [ -e "$p" ]; then
    problem "$p exists and is not a link. Left as it is."; return 0
  else
    ln -s -- "$1" "$p"; chown -h deploy:deploy -- "$p"
    say created "$p -> $1"; created=$((created + 1))
  fi
  LINKS+=("$p")
}

in_group() { id -nG "$1" | tr ' ' '\n' | grep -Fxq -- "$2"; }   # grep -w would take xf-lbws-a for xf-lbws
join() {
  local g=$1 u; shift
  for u in "$@"; do
    in_group "$u" "$g" || { usermod -aG "$g" "$u"; say member "$u -> $g"; corrected=$((corrected + 1)); joined=yes; }
  done
}

# ---------------------------------------------------------------------------------- groups

if getent group xf-lbws >/dev/null; then check_gid xf-lbws 2300
else groupadd -g 2300 xf-lbws; say group "xf-lbws 2300"; created=$((created + 1)); fi

join records   portal nginx lims            # read the store. The same gid is the only way to read the archive.
join xf-lbws   xf-lbws-a xf-lbws-b          # one organization, two crews, one directory
join sftp-only lims content xf-payette xf-canyonag xf-stdw xf-lbws-a xf-lbws-b \
               xf-highdes xf-oldtrail xf-magicv xf-gemline     # not xf-simcoe, not xf-test: STD-07 6.2

# ---------------------------------------------------------------------------------- labels
# The patterns do not overlap, so their order does not matter.
# Records and the LabStream drop carry the same label because a rename keeps the label.

LABELS=(
  'httpd_sys_content_t     /srv/www(/.*)?'
  'httpd_sys_content_t     /srv/data/records(/.*)?'
  'httpd_sys_content_t     /srv/data/lims(/.*)?'
  'httpd_sys_content_t     /srv/data/content/published(/.*)?'
  'httpd_sys_rw_content_t  /srv/data/content/(www|portal)(/.*)?'
  'httpd_sys_rw_content_t  /srv/data/exports(/.*)?'
  'httpd_sys_rw_content_t  /srv/data/partners(/.*)?'
  'httpd_sys_rw_content_t  /srv/data/staging(/.*)?'
  'httpd_sys_rw_content_t  /var/lib/sites(/.*)?'
  'httpd_log_t             /var/log/(www|portal|edd|staging-www|staging-portal)(/.*)?'
)

if [ -z "$PREFIX" ]; then
  have=$(semanage fcontext -l -C -n)
  for row in "${LABELS[@]}"; do
    read -r type spec <<<"$row"
    is=$(awk -v s="$spec" '$1 == s { split($NF, c, ":"); print c[3] }' <<<"$have")
    if [ "$is" = "$type" ]; then continue
    elif [ -z "$is" ]; then semanage fcontext -a -t "$type" "$spec"
    else semanage fcontext -m -t "$type" "$spec"; fi
    say label "$spec $type"; corrected=$((corrected + 1))
  done
fi

# ------------------------------------------------------------------------------------ ACLs

# Default entries only. They take the place of the umask: whatever a program creates below is
# closed to everyone else, and the group never gets write.
GUARD='d:u::rwx,d:g::r-x,d:o::---'
GUARD_W='d:u::rwx,d:g::rwx,d:o::---'
PUBLIC='d:u::rwx,d:g::r-x,d:o::r-x'            # what any visitor may have anyway
also() { echo "u:$1:$2,d:u:$1:$2"; }           # one more login, now and for new files

# ---------------------------------------------------------------------------- 1 system side

for p in /srv /etc /etc/nginx /var /var/lib /var/log; do base "$p"; done
d /etc/nginx/auth root nginx 0750              # staff.htpasswd, read by the web server itself

d /var/lib/sites root root 0755                # caches, sessions, half-finished uploads
for env in production staging; do
  if [ $env = production ]; then w=corpweb p=portal; else w=corpweb-stg p=portal-stg; fi
  d /var/lib/sites/$env        root root 0755
  d /var/lib/sites/$env/www    root root 0755
  d /var/lib/sites/$env/portal root root 0755
  for x in page-cache form-uploads sessions tmp; do d /var/lib/sites/$env/www/$x    $w $w 0700; done
  for x in cache sessions tmp;                   do d /var/lib/sites/$env/portal/$x $p $p 0700; done
done

for s in www:corpweb portal:portal edd:- staging-www:corpweb-stg staging-portal:portal-stg; do
  site=${s%%:*} login=${s#*:}
  d "/var/log/$site"       root root  0755
  d "/var/log/$site/nginx" root nginx 2750 "g:webdev:r-x,d:g:webdev:r-x,$GUARD"
  [ "$login" = - ] || d "/var/log/$site/app" "$login" webdev 2750 "$GUARD"
done

# ------------------------------------------------------------------------ 2 code, /srv/www

d /srv/www root root 0755
for env in production staging; do
  d /srv/www/$env root root 0755
  for site in www portal edd; do
    case $env/$site in
      production/www) g=corpweb ;; production/portal) g=portal ;; production/edd) g='' ;;
      staging/www) g=corpweb-stg ;; staging/portal) g=portal-stg ;; staging/edd) continue ;;
    esac
    s=/srv/www/$env/$site
    d $s            deploy deploy 0755
    d $s/releases   deploy deploy 0755
    d $s/releases/0 deploy deploy 0755         # empty, so that "current" has a target before the first release
    if [ -L "$PREFIX$s/current" ]; then LINKS+=("$PREFIX$s/current")     # never moved back
    else l releases/0 $s/current; fi
    [ -n "$g" ] || continue
    d $s/shared        deploy deploy 0755
    d $s/shared/config deploy "$g"   2750 "$GUARD"   # secrets: deploy writes, the site reads, nginx does not
  done
  if [ $env = production ]; then data=data; else data=data/staging; fi
  up=../../../..                                     # from shared/ to /srv
  l $up/$data/content/www/uploads             /srv/www/$env/www/shared/uploads
  l $up/../var/lib/sites/$env/www/page-cache  /srv/www/$env/www/shared/page-cache
  l $up/$data/content/portal/public           /srv/www/$env/portal/shared/public
  l $up/../var/lib/sites/$env/portal/cache    /srv/www/$env/portal/shared/cache
  l $up/../var/lib/sites/$env/portal/sessions /srv/www/$env/portal/shared/sessions
  if [ $env = production ]; then logs=portal; else logs=staging-portal; fi
  l $up/../var/log/$logs/app                  /srv/www/$env/portal/shared/logs
done

# --------------------------------------------------------------------- 3 records, fast disk

d /srv/data root root 0755
d /srv/data/records      root   records 2750 "$GUARD"
d /srv/data/records/open portal records 2750 "$GUARD"
for ((y = 2000 + 10#${FIRST_OPEN_MONTH:0:2}; y <= LAST_YEAR; y++)); do
  for m in A B C D E F G H I J K L; do
    ym=${y:2}$m
    [[ $ym < $FIRST_OPEN_MONTH ]] || d "/srv/data/records/open/$ym" portal records 2750 "$GUARD"
  done
done
d /srv/data/records/closed root records 2750 "$GUARD"
for c in ag dwm env dwc lcr; do
  d /srv/data/records/closed/$c root records 2750 "$GUARD"
  for ((y = FIRST_FAST_YEAR; y <= LAST_YEAR; y++)); do
    d "/srv/data/records/closed/$c/$y" portal records 2750 "$GUARD"
  done
done
d /srv/data/records/hold                 root records 2750 "$GUARD"     # only root writes here
d /srv/data/records/hold/qa-hold-2024-03 root records 2750 "$GUARD"

# ------------------------------------------------------------- 4 LabStream drop (SFTP chroot)

d /srv/data/lims                       root   root    0755
d /srv/data/lims/data                  root   root    0755
d /srv/data/lims/data/reports          root   root    0755
d /srv/data/lims/data/reports/incoming lims   records 2750 "$GUARD"     # files keep this group when they are renamed
d /srv/data/lims/data/reports/ready    lims   records 2770 "g::r-x,u:portal:rwx,$GUARD"
d /srv/data/lims/data/reports/ack      portal records 2770 "g::r-x,u:lims:rwx,$GUARD"
# issued is a read-only bind mount of /srv/data/records. Once mounted it is not ours to change.
if mountpoint -q "$PREFIX/srv/data/lims/data/reports/issued"; then say mounted /srv/data/lims/data/reports/issued
else d /srv/data/lims/data/reports/issued root root 0755; fi

# ------------------------------------------------------------------------------ 5 content

d /srv/data/content                          root    root    0755
d /srv/data/content/www                      root    root    0755
d /srv/data/content/www/uploads              corpweb corpweb 2755 "$PUBLIC"
d /srv/data/content/www/careers-applications corpweb corpweb 2700 'd:u::rwx,d:g::---,d:o::---'
d /srv/data/content/portal                   root    root    0755
d /srv/data/content/portal/public            portal  portal  2755 "$PUBLIC"
d /srv/data/content/portal/public/client-logos portal portal 2755 "$PUBLIC"
d /srv/data/content/portal/coc-uploads       portal  portal  2750 "$(also nginx r-x),$GUARD"
d /srv/data/content/portal/invoices          portal  portal  2750 "$(also nginx r-x),$GUARD"
# published is the SFTP chroot of login "content", so it belongs to root
d /srv/data/content/published                root    root    0755
for x in forms coc accreditation sample-kits; do d /srv/data/content/published/$x content content 2755 "$PUBLIC"; done
d /srv/data/content/published/internal-sop            content content 2750 "$(also nginx r-x),$GUARD"
d /srv/data/content/published/internal-sop/superseded content content 2750 "$(also nginx r-x),$GUARD"
d /srv/data/content/published/pricing                 content content 2750 "$(also nginx r-x),$(also portal r-x),$GUARD"
d /srv/data/content/published/pricing/superseded      content content 2750 "$GUARD"

# ---------------------------------------------------------- 6 partners, one SFTP chroot each

d /srv/data/partners root root 0755
for x in xf-payette xf-canyonag xf-stdw xf-lbws xf-highdes xf-oldtrail xf-magicv xf-gemline; do
  d /srv/data/partners/$x root root 0755
done
pd() { d "/srv/data/partners/$1" root root 0755; }
pd xf-canyonag/home; pd xf-canyonag/home/xf-canyonag; pd xf-stdw/edd
pd xf-lbws/data;     pd xf-lbws/data/share;           pd xf-highdes/inbound

d /srv/data/partners/xf-payette/in                      xf-payette  portal 2770 "$GUARD_W"   # login lands here, sshd -d /in
d /srv/data/partners/xf-canyonag/home/xf-canyonag/drop  xf-canyonag portal 2770 "$GUARD_W"
d /srv/data/partners/xf-highdes/inbound/coc             xf-highdes  portal 2770 "$GUARD_W"
d /srv/data/partners/xf-magicv/in                       xf-magicv   portal 2770 "$GUARD_W"
d /srv/data/partners/xf-gemline/manifests               xf-gemline  portal 2770 "$GUARD_W"
d /srv/data/partners/xf-stdw/edd/outbound               portal xf-stdw     2750 "$GUARD"     # can take, cannot remove
d /srv/data/partners/xf-oldtrail/out                    portal xf-oldtrail 2770 "$GUARD"     # takes and removes
d /srv/data/partners/xf-lbws/data/share/lbws            portal xf-lbws     2770 "d:u:portal:rwx,$GUARD_W"

# ------------------------------------------------------------------------------ 7 exports

d /srv/data/exports        root   root   0755
d /srv/data/exports/portal portal portal 2770 "$(also exporter rwx),$(also nginx r-x),$GUARD"

# ------------------------------------------- 8 staging: same names, own logins, made-up data

S=/srv/data/staging
for x in '' /content /content/www /content/portal /content/published /partners /partners/xf-stdw \
         /partners/xf-stdw/edd /lims /lims/data /lims/data/reports /exports; do d $S$x root root 0755; done
d $S/content/www/uploads                   corpweb-stg corpweb-stg 2755
d $S/content/www/careers-applications      corpweb-stg corpweb-stg 2700 'd:u::rwx,d:g::---,d:o::---'
for x in forms coc accreditation sample-kits internal-sop; do d $S/content/published/$x deploy deploy 2755; done
d $S/content/portal/public                 portal-stg  portal-stg  2755
for x in records records/open records/closed records/hold archive archive/closed content/portal/coc-uploads \
         content/portal/invoices content/published/pricing exports/portal partners/xf-stdw/edd/outbound \
         lims/data/reports/incoming lims/data/reports/ready lims/data/reports/ack; do
  d $S/$x portal-stg portal-stg 2750 "$(also nginx r-x),$GUARD"
done

# ----------------------------------------------------------------------- 9 archive, on the NAS

ARCH_N=0
if [ -n "$PREFIX" ]; then d /srv/archive trarchive records 2750; fi     # the storage side made the real one
arch test -x "$PREFIX/srv/archive" || die "login trarchive cannot enter $PREFIX/srv/archive"
[ "$(arch stat -c '%u:%g %04a' "$PREFIX/srv/archive")" = "2040:2200 2750" ] || die "/srv/archive must be 2040:2200 2750"
a /srv/archive/closed
for c in ag dwm env dwc lcr; do
  a /srv/archive/closed/$c
  # ag and dwm have no packages and are destroyed from the fast disk, so only the old years need a place
  case $c in ag|dwm) last=$((FIRST_FAST_YEAR - 1)) ;; *) last=$LAST_YEAR ;; esac
  for ((y = FIRST_YEAR; y <= last; y++)); do a "/srv/archive/closed/$c/$y"; done
done
a /srv/archive/unclassed                       # kept, never on a form, until Records gives it a class
a /srv/archive/unclassed/orders
a /srv/archive/unclassed/xf-simcoe

# -------------------------------------------------------------------------- label and verify

if [ "$SELINUX" = yes ]; then
  if [ -z "$PREFIX" ]; then
    restorecon -- "${DIRS[@]}" "${LINKS[@]}"
  else
    for p in "${DIRS[@]}" "${LINKS[@]}"; do       # same types, set directly, no rule left behind
      for row in "${LABELS[@]}"; do
        read -r type spec <<<"$row"
        if [[ ${p#"$PREFIX"} =~ ^${spec}$ ]]; then chcon -h -t "$type" -- "$p" || problem "cannot label $p"; fi
      done
    done
  fi
else
  echo "SELinux is off on this machine: no labels set."
fi

for row in "${EXPECT[@]}"; do
  read -r want mode p <<<"$row"
  [ "$(stat -c '%U:%G %04a' -- "$p")" = "$want $mode" ] || problem "$p is $(stat -c '%U:%G %04a' -- "$p"), should be $want $mode"
done
for p in "${LINKS[@]}"; do [ -e "$p" ] || problem "$p points to nothing"; done

echo "----"
echo "tree:      ${#DIRS[@]} directories, ${#LINKS[@]} links, $ARCH_N archive directories under ${PREFIX:-/}"
echo "this run:  created $created, corrected $corrected, problems $problems"
if [ $joined = yes ]; then echo "next:      systemctl restart nginx php-fpm    (they read their groups at start)"; fi
[ "$problems" = 0 ] || exit 1
```

## directory-standard.docx

[Open the file](output/directory-standard.docx) · Word document, 51 KB

Table Rock Analytical Laboratories. For the rehearsal on trtest09, the build in the week of 26 January 2026 and the copy on Saturday, 31 January 2026. Goes with build-tree.sh, which builds this tree, and path-map.csv, which says where each item of the trweb01 inventory goes.

#### 1 What is decided

1.  **An order has one folder, named by its number, for as long as LabStream can amend it** (24 months after first issue). Then it moves once, to a directory named by retention class and year of last issue. That directory is what goes on a destruction form.

2.  **Fast disk:** every report, EDD and COC file last issued in 2021 or later, and the Level IV packages of all orders that can still be amended. Everything else is on the archive. With this, both volumes stay under 80 percent on 31 December 2026 (section 4).

3.  **The 38 Gem Flats orders have a tree of their own,** outside every directory that can go on a form.

4.  **LabStream keeps its four paths.** Orders that can still be amended are acknowledged again after the copy, because LabStream remembers the old location of each file (section 3).

5.  **No plugin is installed or updated from the WordPress dashboard.** Plugins come with a release, as STD-07 2.1 requires of all code.

6.  **Forms, COC blanks, kit sheets, accreditation papers, SOPs and price lists are not part of any release.** Their owners replace them over the content login.

7.  **No SFTP partner has to change anything.** The logins xf-simcoe and xf-test get no directory.

8.  **Staging has its own directories and made-up data.** It no longer sees a live file.

9.  **This tree needs no departure from STD-07.** Order numbers keep their capital letter, because LabStream and clients depend on it (7.1).

#### 2 The tree and the rule behind each branch

{yym} is the start of the order number, year and month of login: 25K. {class} is ag, dwm, env, dwc or lcr. {year} is the year of **last issue**, not of login. {env} is production or staging. “Site” is the login that the site runs under: corpweb, portal, corpweb-stg, portal-stg.

/srv/www/ code only, no backup

production/{www,portal,edd}/ releases/{n}/ current -\> releases/{n} shared/config/ shared/ (links)

staging/{www,portal}/ the same

/srv/data/ fast disk

records/ BACKUP ROOT 1

open/{yym}/{order}/ whole order, while LabStream can amend it

closed/{class}/{year}/{yym}/{order}/ what Opal signs for: one class, one year of last issue

hold/qa-hold-2024-03/{order}/ Gem Flats, 38 orders

content/ BACKUP ROOT 2

www/ uploads/ careers-applications/

portal/ coc-uploads/{yyyy}/{mm}/ invoices/{yyyy}/{mm}/ public/client-logos/

published/ forms/ coc/ accreditation/ sample-kits/ internal-sop/ pricing/{client}/

partners/ BACKUP ROOT 3

xf-payette/in/ xf-canyonag/home/xf-canyonag/drop/ xf-stdw/edd/outbound/ xf-lbws/data/share/lbws/

xf-highdes/inbound/coc/ xf-oldtrail/out/ xf-magicv/in/ xf-gemline/manifests/

lims/data/reports/ incoming/ ready/ ack/ issued/ (read-only view of records/)

exports/portal/ bulk exports, 24 hours

staging/ the names of /srv/data and /srv/archive again, made-up data

/srv/archive/ slow disk, NAS snapshots

closed/{class}/{year}/{yym}/{order}/ the same names as in records/closed/

unclassed/ orders/ xf-simcoe/

/var/lib/sites/{env}/{www,portal}/ caches, sessions, half-finished uploads

/var/log/{site}/ nginx/ app/

/etc/nginx/auth/ staff password file

| **Branch**                                            | **Owner:group, mode**             | **Rule**                                                                                                                                                                                                               |
|-------------------------------------------------------|-----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **/srv/www**/{env}/{www, portal, edd}/                | deploy:deploy 0755                | Code. Rebuilt from GitLab, so in no backup. The site can read it and change none of it.                                                                                                                                |
| releases/{n}/ and current                             | deploy:deploy 0755                | One directory per release, five kept. current is a link. Moving it is one step, forward or back.                                                                                                                       |
| shared/config/                                        | deploy:site 2750                  | .env and wp-config.php. Read by that site, deploy and root. Not by nginx, not by another site.                                                                                                                         |
| shared/ (the links)                                   | links                             | Every release links to these, and they lead to the data below. So whatever people add survives a release and a rollback.                                                                                               |
| **/var/lib/sites**/{env}/{www, portal}/               | site:site 0700                    | Caches, sessions, half-finished uploads. May be emptied at any time.                                                                                                                                                   |
| **/var/log**/{site}/nginx/ and app/                   | root:nginx, site:webdev 2750      | Logs under the name of the site. Developers may read them.                                                                                                                                                             |
| **/srv/data/records**/                                | root:records 2750                 | Orders only. Group records (2200) is nginx, portal, lims and trarchive. They can read. No login of group records can write through the group.                                                                          |
| open/{yym}/{order}/                                   | portal:records 2750               | The whole order: report, EDD, COC, index and package, every revision. The path follows from the number and does not change while LabStream may ask for it. Never on a form.                                            |
| closed/{class}/{year}/{yym}/{order}/                  | portal:records 2750               | Orders that LabStream has locked. Class and last issue can no longer change, so what the name says stays true. {class} and {year} are made by root, so none appears by accident.                                       |
| hold/qa-hold-2024-03/{order}/                         | root:records 2750                 | Orders on legal hold, whole, with packages. Only root can change or remove anything. A new hold gets a new directory beside this one.                                                                                  |
| **/srv/data/lims**/data/reports/ incoming, ready, ack | lims or portal:records 2750, 2770 | SFTP root of LabStream, so it still sees /data/reports/. On the same file system as the records, so each rename is a rename. Not in the backup: LabStream keeps every set 30 days.                                     |
| issued/                                               | read-only mount                   | Shows /srv/data/records to LabStream. Outside the backup roots, or every record would be backed up twice.                                                                                                              |
| **/srv/data/content**/www/                            | corpweb:corpweb                   | uploads/ (2755): media from the dashboard. Nothing in it is ever run. careers-applications/ (2700): only the site can read it, HR downloads through the dashboard.                                                     |
| portal/                                               | portal:portal 2750                | coc-uploads/ and invoices/, each by {yyyy}/{mm}, because one directory may not hold 10,000 entries. public/ holds the client logos.                                                                                    |
| published/                                            | content:content 2755, 2750        | SFTP root of login content: forms, coc, accreditation, sample-kits for the public, internal-sop behind the staff password, pricing/{client}/ through the portal only. Replaced SOPs and price lists go to superseded/. |
| **/srv/data/partners**/xf-…/                          | xf-…:portal 2770                  | One SFTP root per organization. Inside it are exactly the directories that their script types. The state program (xf-stdw) can read and not remove.                                                                    |
| **/srv/data/exports**/portal/                         | portal:portal 2770                | Bulk exports, 24 hours. On disk because /tmp is 4 GB of memory. Not in the backup.                                                                                                                                     |
| **/srv/data/staging**/                                | staging logins                    | The same names again, also for the archive, with made-up orders. Not in the backup.                                                                                                                                    |
| **/srv/archive**/closed/{class}/{year}/{yym}/{order}/ | trarchive:records 2750            | The same names as on the fast disk, so a move changes only the root. Packages of closed orders, and all files of orders last issued in 2020 or earlier. Only trarchive can write. Root cannot.                         |
| unclassed/                                            | trarchive:records 2750            | Records without a class: the Simcoe Creek scans, and any order whose index file names no class. Kept until Records decides. Never on a form.                                                                           |

#### 3 How an order moves

**Example from the LabStream spec.** 24L3877 was logged on 19 December 2024 as ENV and first issued on 15 January 2025. The amendment of 6 November 2025 moved it to DWC. It lies in records/open/24L/24L3877/ with both revisions. LabStream locks it on 15 January 2027. The February run moves it to closed/dwc/2025/24L/24L3877/. Ten years after 2025 it is due, with the rest of DWC 2025, on the form of February 2036.

**Closing run, on the 1st of each month.** Orders first issued more than 24 months ago leave open/. Login portal renames the order into closed/. If there is a package, trarchive copies it to the archive and checks it. Portal then updates the documents table with documents:rekey and removes the first copy. Orders on hold go to hold/ instead, by root. **Web and Applications still has to write this job. Its first run is due on 1 March. The date of first issue is in the index file, not in the documents table. Without it the fast disk would stand at 82 percent on 31 December.**

**Archive run, each April, after the forms.** ENV, DWC and LCR directories whose year of last issue is more than five years back move to the archive and join their packages there. From then on one directory holds the whole class and year. AG and DWM have never had a package. From 2021 on they stay on the fast disk and are destroyed from there. Earlier years go to the archive with the copy.

**The forms of February 2026: 28 directories, about 956 GB.** Every order in them has passed its period and none is on hold.

| **Class**     | **Years of last issue** | **Forms** | **Where**                                     | **About, GB** |
|---------------|-------------------------|-----------|-----------------------------------------------|---------------|
| AG, 3 years   | 2013 to 2022            | 10        | 2013 to 2020 archive, 2021 and 2022 fast disk | 31.9          |
| DWM, 5 years  | 2013 to 2020            | 8         | archive                                       | 74.6          |
| ENV, 7 years  | 2013 to 2018            | 6         | archive, with packages                        | 805.2         |
| DWC, 10 years | 2013 to 2015            | 3         | archive, with packages                        | 40.6          |
| LCR, 12 years | 2013                    | 1         | archive, with packages                        | 3.4           |

The sizes are by login year, because the LIMS counts are. Take the count and size for each form from the directory itself (A9).

**Old locations in LabStream.** The old server acknowledged each set as 2024/24L3877_R1.pdf. LabStream opens that path to amend, and in the new tree it does not exist. An amendment to any of the more than 130,000 open orders would fail with LX-420. One folder with 60,000 files per year is not allowed either (STD-07 4.2). So after the copy each open order is acknowledged once more with its new path (A10). The spec says LabStream uses the last StoredPath. It does not say what happens when an acknowledgement arrives twice, so **Ben tests one order on trweb01 by 23 January** (A10).

#### 4 Space on 31 December 2026

Decimal GB, as in the build sheet. Growth is 2025 plus 7 percent, from Ben. Nothing is assumed to be destroyed, because no form is signed yet. Where the cut between the two disks cannot be read from the monthly counts, the files are counted on both.

| **/srv/data, 1,500 GB**                                         | **GB**      | **/srv/archive, 3,000 GB**            | **GB**      |
|-----------------------------------------------------------------|-------------|---------------------------------------|-------------|
| Report sets last issued 2021 or later, logged 2021 to 2025      | 276.6       | Packages logged 2013 to November 2024 | 1,904.6     |
| Report sets logged in 2026 (62.5 GB + 7%)                       | 66.9        | Report sets logged 2013 to 2020       | 295.4       |
| Report sets logged before 2021 but last issued in 2021 or later | 10.0        | Simcoe Creek scans, no class          | 2.2         |
| Amendments in 2026 to orders of earlier years                   | 2.0         |                                       |             |
| Packages logged October to December 2024                        | 51.5        |                                       |             |
| Packages logged in 2025                                         | 242.3       |                                       |             |
| Packages logged in 2026 (242.3 GB + 7%)                         | 259.3       |                                       |             |
| Orders on hold, whole                                           | 1.0         |                                       |             |
| COC uploads and invoices                                        | 36.9        |                                       |             |
| Website uploads, applications, logos                            | 34.9        |                                       |             |
| Published documents, SOPs, price lists                          | 4.2         |                                       |             |
| Partner directories, state EDD                                  | 4.0         |                                       |             |
| Exports                                                         | 60.0        |                                       |             |
| LabStream drop, five days of backlog                            | 5.0         |                                       |             |
| Staging                                                         | 2.0         |                                       |             |
| **Total**                                                       | **1,056.5** | **Total**                             | **2,202.2** |
| **Percent full (limit 80)**                                     | **70.4%**   | **Percent full (limit 80)**           | **73.4%**   |
| Left under the limit                                            | 143.5       | Left under the limit                  | 197.8       |

Exports are 27 GB for three being built and 33 GB for those kept 24 hours, which took 14 GB on trweb01. COC uploads and invoices assume that today’s 28.3 GB came in since June 2022, when their directory was made.

| **Volume** | **Size** | **Used** | **Full** | **What is counted**                                                            |
|------------|----------|----------|----------|--------------------------------------------------------------------------------|
| /          | 40       | 10       | 25%      | 9 GB of system today. Nothing of ours except one script and the password file. |
| /var       | 40       | 10       | 25%      | Caches and sessions are 2.2 GB today. The rest is allowance for packages.      |
| /var/log   | 30       | 16.7     | 56%      | All logs on trweb01 (15.6 GB) plus 7 percent. 60 days are kept.                |
| /srv/www   | 60       | 3        | 5%       | Five releases of each site: www 173 MB, portal 117 MB, edd 11 MB.              |
| /tmp       | 4        | 0        | 0%       | Memory. No site and no export uses it.                                         |

**Entries in one directory (limit 10,000).** The largest is open/26G: 6,409 orders in July 2025, plus 7 percent, is 6,858. In closed/ the largest is about 3,400. Portal sessions would reach 9,800 (9,152 today), so their lifetime has to be shortened (section 6).

**2027.** If no form is signed before then, the archive passes the limit and stands at 82 percent in December 2027. The 28 forms above bring it down from 73 to about 42 percent. Signing them is what keeps us from needing a bigger archive.

#### 5 Who asked for what and did not get it

Each paragraph can be sent as it stands.

**Marisol.** You asked for one folder per order with everything in it. You have that for every order LabStream can still amend, at least two years after first issue: open/25K/25K0412/. After that the report, EDD and COC move to a directory named by class and year, because Opal signs for whole directories, and the package goes to the archive, because the fast disk cannot hold it. So please keep storage_key: the class and the year of last issue are not in the order number. The screens need not change, as 5.2 finds each file through the documents table. Staging gets its own folders for your 2 GB of made-up orders. It can no longer read live files.

**Malia.** Reports, EDD and COC files for five years are on the fast disk, so the 2021 result is there while the caller is talking. The Level IV packages are not. Packages from 2021 to 2026 come to 1,304 GB, and the whole disk may hold 1,200. They stay on the fast disk for two years after first issue. Last quarter 14 of 361 package downloads were for orders from before 2024. Those still open from the same screen, but may take 40 seconds. So do reports last issued before 2021. Orders from before 2021 were 2.2 percent of last quarter’s report, EDD and COC downloads. Your forms, COC blanks, kit sheets and price lists are out of reach of any website release from now on. Price lists get one folder per client number, so I need from you a list that says which of the 231 files belongs to which client, by 28 January.

**Opal.** You sign for one directory: one class, one year of last issue, nothing else in it. Two things differ from what you may expect. There are 28 forms this February, not five, because each year since 2013 is its own directory. And the two collections that have no class are in no directory you sign: 88,140 COC files that clients uploaded and 1,140 scans from Simcoe Creek. They are kept until you give me a rule in writing. The Gem Flats orders lie in a separate tree. When you replace an SOP, move the old one to superseded first. It has to stay five years.

**Cheryl.** Plugins can no longer be installed or updated from the dashboard. A login that can change plugins can change every page, and the standard forbids it on every server. You will not wait for a website release: send us the plugin name, and the update goes out on its own within one working day. Pages, posts, pictures and forms work as before. All four printed addresses go on working, /Forms/ with its capital F too. HR downloads applications from the dashboard as today. Applications older than two years are past their period, and HR should delete them.

**Mark.** None of your partners has to change anything, including the three who cannot. The Payette tablets land in the directory where they put their photos. Two old logins get no directory, xf-simcoe and xf-test: neither has a sponsor, and they were last used in 2021 and 2019. The Simcoe Creek scans are kept. If Simcoe Creek comes back, tell Tuan that you sponsor them.

**Ben.** LabStream’s paths, login and renames stay as they are. I need two things. By 23 January, test one second acknowledgement with us. On 31 January, stop the queue before the copy and start it on the new server after it. The open orders are then acknowledged again, and your analysts can amend every one of them.

**Tuan.** Three backup lines, no request for 82 percent, no new login. What you do not get is an archive that root can write: the NAS refuses root, so every copy to /srv/archive runs as trarchive (A9).

#### 6 What has to be true before 31 January

| **By** | **Who**              | **What**                                                                                                                                                                                                                                                                                                                   |
|--------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 23 Jan | Ben, Tuan            | Second acknowledgement tested (A10). If LabStream ignores it, the fallback is a directory of links per login year, outside the backup, with over 60,000 entries. That would need a written departure from STD-07 4.2, until 31 January 2028.                                                                               |
| 26 Jan | Web and Applications | A list that gives each of the 597,878 orders its new directory, from the index files. path-map.csv gives the rule, not the list. An order without a class goes to unclassed/orders/.                                                                                                                                       |
| 28 Jan | Marisol              | Portal 5.2: new orders go to open/{yym}/{order}/, made with mode 0750 or wider (0700 would shut out nginx and LabStream), COC uploads and invoices to {yyyy}/{mm}, StoredPath equal to storage_key, download locations named as in A1. A shorter session lifetime, so that the session directory stays under 10,000 files. |
| 28 Jan | Web and Applications | In GitLab: the edd site, which has no repository in the inventory, and the plugin versions that run today. Passwords changed for the database, mail and WordPress, because the old files were readable by every login.                                                                                                     |
| 30 Jan | Tuan                 | The partners’ keys are in /home/xf-…/.ssh on trweb02. If the tablets are refused although key and host key are right, they sign with SHA-1: update-crypto-policies --set DEFAULT:SHA1.                                                                                                                                     |
| 27 Feb | Web and Applications | Access logs of trweb01 searched for dump-20240318.sql.gz, a database dump that has been open to the web since March 2024. After the wipe nobody can tell who took it.                                                                                                                                                      |

#### Appendix: lines that depend on the tree

Order: build-tree.sh, then A5, A4, A3, A2, A1, A8. Lines that start with \# are comments. A long line may wrap here, but it is one line when pasted. nginx lines were run on nginx 1.24 against this tree. sshd, php-fpm and SELinux lines could not be run beforehand, so watch them on trtest09. It is permissive but still logs denials: ausearch -m avc -ts today.

To try these lines on trtest09, put the rehearsal tree where the real one will be:

build-tree.sh --prefix /rehearsal && mount --bind /rehearsal/srv /srv

cp -a /rehearsal/var/lib/sites /var/lib/; cp -a /rehearsal/var/log/. /var/log/; cp -a /rehearsal/etc/nginx/auth /etc/nginx/

##### A1 nginx

/etc/nginx/conf.d/trweb02.conf. The certificate file names are assumed.

ssl_certificate /etc/pki/nginx/staging.crt; \# default, overridden per server

ssl_certificate_key /etc/pki/nginx/private/staging.key;

server { listen 80; server_name www.tablerockanalytical.com tablerockanalytical.com; \# /coc/ stays on plain http

access_log /var/log/www/nginx/access.log combined; error_log /var/log/www/nginx/error.log;

location = /coc { return 301 /coc/; }

location ^\~ /coc/ { root /srv/data/content/published; index index.html; autoindex on; }

location / { return 301 https://www.tablerockanalytical.com\$request_uri; } }

server { listen 443 ssl; server_name www.tablerockanalytical.com tablerockanalytical.com;

ssl_certificate /etc/pki/nginx/www.tablerockanalytical.com.crt;

ssl_certificate_key /etc/pki/nginx/private/www.tablerockanalytical.com.key;

access_log /var/log/www/nginx/access.log combined; error_log /var/log/www/nginx/error.log;

set \$env production; set \$data /srv/data; set \$sock /run/php-fpm/www.sock; include snippets/www.inc; }

server { listen 443 ssl; server_name portal.tablerockanalytical.com;

ssl_certificate /etc/pki/nginx/portal.tablerockanalytical.com.crt;

ssl_certificate_key /etc/pki/nginx/private/portal.tablerockanalytical.com.key;

access_log /var/log/portal/nginx/access.log combined; error_log /var/log/portal/nginx/error.log;

set \$env production; set \$data /srv/data; set \$archive /srv/archive; set \$sock /run/php-fpm/portal.sock;

include snippets/portal.inc; }

server { listen 80; listen 443 ssl; server_name edd.tablerockanalytical.com;

ssl_certificate /etc/pki/nginx/edd.tablerockanalytical.com.crt;

ssl_certificate_key /etc/pki/nginx/private/edd.tablerockanalytical.com.key;

access_log /var/log/edd/nginx/access.log combined; error_log /var/log/edd/nginx/error.log;

root /srv/www/production/edd/current; index index.html; autoindex on; add_header Access-Control-Allow-Origin "\*";

location \~ /\\ { return 404; }

location \~ \\(xml\|xsd)\$ { types { } default_type application/xml; expires 1d; } }

server { listen 443 ssl; server_name staging-www.tablerockanalytical.com; allow 10.20.0.0/16; deny all;

access_log /var/log/staging-www/nginx/access.log combined; error_log /var/log/staging-www/nginx/error.log;

set \$env staging; set \$data /srv/data/staging; set \$sock /run/php-fpm/staging-www.sock; include snippets/www.inc; }

server { listen 443 ssl; server_name staging-portal.tablerockanalytical.com; allow 10.20.0.0/16; deny all;

access_log /var/log/staging-portal/nginx/access.log combined; error_log /var/log/staging-portal/nginx/error.log;

set \$env staging; set \$data /srv/data/staging; set \$archive /srv/data/staging/archive;

set \$sock /run/php-fpm/staging-portal.sock; include snippets/portal.inc; }

/etc/nginx/snippets/www.inc. Directory listings stay on for the printed addresses, because Apache showed them.

root /srv/www/\$env/www/current; index index.php index.html; client_max_body_size 64m;

location \~ /\\(?!well-known/) { return 404; }

location /bottle-orders { return 301 /sample-kits/; }

location /certifications { return 301 /accreditation/; }

location /Forms/ { rewrite ^/Forms/(.\*)\$ /forms/\$1 last; }

location \~ ^/(coc\|forms\|Forms\|accreditation\|sample-kits\|internal-sop)\$ { return 301 /\$1/; }

location \~ ^/(coc\|forms\|accreditation\|sample-kits)/ { root \$data/content/published; index index.html; autoindex on; }

location ^\~ /internal-sop/ { root \$data/content/published; index index.html; autoindex on;

auth_basic "Table Rock staff";

auth_basic_user_file /etc/nginx/auth/staff.htpasswd; }

location ^\~ /wp-content/uploads/ { location \~\* \\(php\|phtml\|phar)\$ { return 403; } }

location ^\~ /wp-content/cache/ { return 404; }

location / { try_files \$uri \$uri/ /index.php?\$args; }

location \~ \\php\$ { try_files \$uri =404; include fastcgi_params; fastcgi_pass unix:\$sock;

fastcgi_param DOCUMENT_ROOT \$realpath_root;

fastcgi_param SCRIPT_FILENAME \$realpath_root\$fastcgi_script_name; }

/etc/nginx/snippets/portal.inc. One internal location for each root in .env.

root /srv/www/\$env/portal/current/public; client_max_body_size 64m;

location \~ /\\(?!well-known/) { return 404; }

location / { try_files \$uri /index.php?\$query_string; }

location \~ \\php\$ { return 404; }

location = /index.php { include fastcgi_params; fastcgi_pass unix:\$sock;

fastcgi_param DOCUMENT_ROOT \$realpath_root;

fastcgi_param SCRIPT_FILENAME \$realpath_root\$fastcgi_script_name; }

location /\_reports/ { internal; alias \$data/records/; }

location /\_reports-archive/ { internal; alias \$archive/; }

location /\_packages/ { internal; alias \$data/records/; }

location /\_packages-archive/ { internal; alias \$archive/; }

location /\_coc-uploads/ { internal; alias \$data/content/portal/coc-uploads/; }

location /\_invoices/ { internal; alias \$data/content/portal/invoices/; }

location /\_pricing/ { internal; alias \$data/content/published/pricing/; }

location /\_exports/ { internal; alias \$data/exports/portal/; }

##### A2 php-fpm

/etc/php-fpm.d/www.conf, replaces the stock file. In both pools the two pm lines are placeholders for you to size.

\[www\]

user = corpweb

group = corpweb

listen = /run/php-fpm/www.sock

listen.acl_users = nginx

pm = ondemand

pm.max_children = 10

php_admin_value\[upload_max_filesize\] = 64M

php_admin_value\[post_max_size\] = 64M

php_admin_value\[error_log\] = /var/log/www/app/php-error.log

php_admin_value\[session.save_path\] = /var/lib/sites/production/www/sessions

php_admin_value\[upload_tmp_dir\] = /var/lib/sites/production/www/tmp

php_admin_value\[sys_temp_dir\] = /var/lib/sites/production/www/tmp

/etc/php-fpm.d/portal.conf

\[portal\]

user = portal

group = portal

listen = /run/php-fpm/portal.sock

listen.acl_users = nginx

pm = ondemand

pm.max_children = 10

php_admin_value\[memory_limit\] = 1024M

php_admin_value\[post_max_size\] = 64M

php_admin_value\[error_log\] = /var/log/portal/app/php-error.log

php_admin_value\[session.save_path\] = /var/lib/sites/production/portal/sessions

php_admin_value\[upload_tmp_dir\] = /var/lib/sites/production/portal/tmp

php_admin_value\[sys_temp_dir\] = /var/lib/sites/production/portal/tmp

In the shell:

\# the two staging pools, made from the two above

cd /etc/php-fpm.d && for p in www portal; do sed -e 's/^\\/\[staging-/' -e 's/^\\user\\group\\ = .\*/&-stg/' \\

-e 's#/run/php-fpm/#&staging-#' -e 's#/var/log/#&staging-#' -e 's#/production/#/staging/#' \\

\$p.conf \> staging-\$p.conf; done

##### A3 sshd

At the end of /etc/ssh/sshd_config. The Subsystem line replaces the stock one. Without -d /in the Payette tablets would fail. -m is in Red Hat’s build: check with /usr/libexec/openssh/sftp-server -h.

Subsystem sftp internal-sftp

PasswordAuthentication no

AllowUsers tle deploy lims content xf-payette xf-canyonag xf-stdw xf-lbws-a xf-lbws-b xf-highdes xf-oldtrail xf-magicv xf-gemline

Match User lims

ChrootDirectory /srv/data/lims

ForceCommand internal-sftp -d / -u 0027 -m 0640

Match User content

ChrootDirectory /srv/data/content/published

ForceCommand internal-sftp -d / -u 0022 -m 0644

Match User xf-payette

ForceCommand internal-sftp -d /in -u 0007 -m 0660

Match User xf-lbws-a,xf-lbws-b

ChrootDirectory /srv/data/partners/xf-lbws

Match Group sftp-only

ChrootDirectory /srv/data/partners/%u

ForceCommand internal-sftp -d / -u 0007 -m 0660

DisableForwarding yes

PermitTTY no

In the shell:

\# shut the two dead logins, and bring the host keys, or every partner's script stops at "host key changed"

for u in xf-simcoe xf-test; do usermod -L -e 1 \$u; done

ssh tle@trweb01 'sudo tar -C /etc/ssh -cf - \$(cd /etc/ssh; ls ssh_host\_\*)' \| tar -C /etc/ssh -xpf - && sshd -t && systemctl restart sshd

##### A4 fstab

/srv/data/records /srv/data/lims/data/reports/issued none bind,ro,nodev,nosuid,noexec,noatime 0 0

\# then, once, after build-tree.sh: systemctl daemon-reload && mount /srv/data/lims/data/reports/issued

##### A5 SELinux

setsebool -P httpd_use_nfs on \# nginx and PHP read /srv/archive

setsebool -P httpd_can_network_connect on \# not a tree line, but without it no site reaches db02 or the mail server

\# already done by build-tree.sh, here for the record:

semanage fcontext -a -t httpd_sys_content_t '/srv/www(/.\*)?'

semanage fcontext -a -t httpd_sys_content_t '/srv/data/records(/.\*)?'

semanage fcontext -a -t httpd_sys_content_t '/srv/data/lims(/.\*)?'

semanage fcontext -a -t httpd_sys_content_t '/srv/data/content/published(/.\*)?'

semanage fcontext -a -t httpd_sys_rw_content_t '/srv/data/content/(www\|portal)(/.\*)?'

semanage fcontext -a -t httpd_sys_rw_content_t '/srv/data/exports(/.\*)?'

semanage fcontext -a -t httpd_sys_rw_content_t '/srv/data/partners(/.\*)?'

semanage fcontext -a -t httpd_sys_rw_content_t '/srv/data/staging(/.\*)?'

semanage fcontext -a -t httpd_sys_rw_content_t '/var/lib/sites(/.\*)?'

semanage fcontext -a -t httpd_log_t '/var/log/(www\|portal\|edd\|staging-www\|staging-portal)(/.\*)?'

##### A6 Backup include list

Three lines. /srv/archive has its snapshots on the NAS. Never add /srv/data/lims: it would back up every record twice.

/srv/data/records

/srv/data/content

/srv/data/partners

##### A7 Path keys in .env

STORE_REPORTS_ROOT=/srv/data/records

STORE_REPORTS_ARCHIVE_ROOT=/srv/archive

STORE_PACKAGES_ROOT=/srv/data/records

STORE_PACKAGES_ARCHIVE_ROOT=/srv/archive

COC_UPLOAD_ROOT=/srv/data/content/portal/coc-uploads

INVOICE_ROOT=/srv/data/content/portal/invoices

PRICING_ROOT=/srv/data/content/published/pricing

EXPORT_ROOT=/srv/data/exports/portal

STATE_EDD_ROOT=/srv/data/partners/xf-stdw/edd/outbound

LIMS_DROP_ROOT=/srv/data/lims/data/reports

\# staging: the same lines through sed -e 's#/srv/data#/srv/data/staging#' -e 's#/srv/archive#/srv/data/staging/archive#'

##### A8 cron, log rotation, release links

/etc/cron.d/portal. Keep the SHELL and MAILTO lines. Do not bring nightly-tar across.

\*/5 \* \* \* \* portal cd /srv/www/production/portal/current && php artisan ingest:reports

\* \* \* \* \* portal cd /srv/www/production/portal/current && php artisan schedule:run \>\> /dev/null 2\>&1

\*/2 \* \* \* \* exporter /usr/local/bin/send-exports.sh

17 \* \* \* \* exporter find /srv/data/exports/portal -type f -mmin +1440 -delete

40 1 \* \* \* portal cd /srv/www/production/portal/current && php artisan edd:state --out=/srv/data/partners/xf-stdw/edd/outbound

50 1 \* \* \* portal find /srv/data/partners/xf-stdw/edd/outbound -name '\*.xml' -mtime +400 -delete

12 3 \* \* 0 portal find /srv/data/lims/data/reports/ack -name '\*\_ack.xml' -mtime +7 -delete

\# shell, once, after copying the script:

sed -i 's#^cd /tmp/portal-exports#cd /srv/data/exports/portal#' /usr/local/bin/send-exports.sh

/etc/logrotate.d/sites

/var/log/www/\*/\*.log /var/log/portal/\*/\*.log /var/log/edd/\*/\*.log /var/log/staging-\*/\*/\*.log {

daily

rotate 60

missingok

notifempty

compress

delaycompress

sharedscripts

postrotate

/bin/kill -USR1 \$(cat /run/nginx.pid 2\>/dev/null) 2\>/dev/null \|\| true

endscript

}

In the deploy job. The targets are relative, so the same release works in staging.

\# deploy job, inside the new release directory. www:

ln -s ../../shared/config/wp-config.php wp-config.php

ln -s ../../../shared/uploads wp-content/uploads; ln -s ../../../shared/page-cache wp-content/cache

\# portal:

ln -s ../../shared/config/.env .env; ln -s ../../../shared/public public/storage

ln -s ../../../shared/logs storage/logs

ln -s ../../../../shared/cache storage/framework/cache; ln -s ../../../../shared/sessions storage/framework/sessions

\# every site, the switch, and the way back (N is the release number):

cd /srv/www/production/SITE && ln -s releases/N current.next && mv -T current.next current

##### A9 The copy, and the numbers for a form

\# fast disk, as root. Not rsync -a, -A or -X: they bring the old owners, modes and labels with them.

rsync -rt --chown=portal:records --chmod=D2750,F0640 SOURCE/ /srv/data/records/open/25K/

\# archive. Root is squashed there, so as trarchive:

runuser -u trarchive -- rsync -rt --chmod=D2750,F0640 SOURCE/ /srv/archive/closed/env/2018/

\# file count and size for a form QA-014-F2, on either disk:

runuser -u trarchive -- find /srv/archive/closed/env/2018 -type f -printf '%s\n' \| awk '{s+=\$1} END {print NR " files, " s/1e6 " MB"}'

##### A10 Acknowledging open orders again

The test:

\# on trweb01, with an order Ben names, here 25L0001. Then Ben starts an amendment on it. LX-420 means the test failed.

o=25L0001_R0; cd /data/reports && mkdir -p open/25L/25L0001 && mv 2025/\$o.pdf open/25L/25L0001/

echo "\<ack set=\\\$o\\\>\<StoredPath\>open/25L/25L0001/\$o.pdf\</StoredPath\>\</ack\>" \> ack/\${o}\_ack.xml

\# put back afterwards:

mv open/25L/25L0001/\$o.pdf 2025/; echo "\<ack set=\\\$o\\\>\<StoredPath\>2025/\$o.pdf\</StoredPath\>\</ack\>" \> ack/\${o}\_ack.xml

The real run:

\# once, right after LabStream is started on trweb02. Month by month, so ack/ stays under 10,000 entries.

\# If it stands still, LabStream is not deleting what it has read: ack/ on trweb01 held 1,480 files on 31 December.

runuser -u portal -- bash \<\<'ACK'

R=/srv/data/records A=/srv/data/lims/data/reports/ack; shopt -s nullglob

for m in 23L 24{A..L} 25{A..L} 26A; do

for o in \$R/open/\$m/\*/; do

p=\$(printf '%s\n' "\$o"\*\_R\[0-9\].pdf "\$o"\*\_R\[0-9\]\[0-9\].pdf \| sort -V \| tail -1); \[ -n "\$p" \] \|\| continue

b=\$(basename "\$p" .pdf); echo "\<ack set=\\\$b\\\>\<StoredPath\>\${p#\$R/}\</StoredPath\>\</ack\>" \> "\$A/\${b}\_ack.xml"

done

while \[ "\$(ls "\$A" \| wc -l)" -gt 3000 \]; do sleep 20; done

done

ACK

## path-map.csv

[Open the file](output/path-map.csv) · CSV table, 33 KB

| item | old\_path | action | new\_path | owner | group | mode | note |
|---|---|---|---|---|---|---|---|
| D001 | /var/www/html | drop | none | none | none | none | Empty shell around the sites. /srv/www/production and /srv/www/staging take its place. |
| D002 | /var/www/html/index.html | drop | none | none | none | none | Default page from 2016. No server name leads to it on trweb02. |
| D003 | /var/www/html/.htpasswd-staff | copy | /etc/nginx/auth/staff.htpasswd | root | nginx | 0640 | Web server password file for /internal-sop/. nginx reads the Apache hashes. Not in any backup: put a copy in the vault. |
| D004 | /var/www/html/www | release | /srv/www/production/www/releases/{n}/ | deploy | deploy | 0755 | One directory per release; current points to the live one. The site login cannot write here. |
| D005 | /var/www/html/www/.htaccess | config | /etc/nginx/snippets/www.inc | root | root | 0644 | nginx does not read .htaccess. The WordPress rewrite and both redirects (/bottle-orders, /certifications) are nginx lines, standard A1. |
| D006 | /var/www/html/www/wp-config.php | secret | /srv/www/production/www/shared/config/wp-config.php | deploy | corpweb | 0640 | From the vault, with new passwords and salts: the old file was readable by every login. Each release links to it. Set DISALLOW\_FILE\_MODS to true. |
| D007 | /var/www/html/www/wp-config.php.bak-20230411 | drop | none | none | none | none | Old copy of a secret in the web root. Change the password it holds. |
| D008 | /var/www/html/www/phpinfo.php | drop | none | none | none | none | Shows the server configuration to anyone who asks. |
| D009 | /var/www/html/www/robots.txt | release | /srv/www/production/www/releases/{n}/robots.txt | deploy | deploy | 0644 | Comes from GitLab with the release. Not in .gitignore, so it should be in the repository: check before the first release. |
| D010 | /var/www/html/www/favicon.ico | release | /srv/www/production/www/releases/{n}/favicon.ico | deploy | deploy | 0644 | Comes from GitLab with the release. Not in .gitignore, so it should be in the repository: check before the first release. |
| D011 | /var/www/html/www/google7c1e0b52d9aa.html | release | /srv/www/production/www/releases/{n}/google7c1e0b52d9aa.html | deploy | deploy | 0644 | Comes from GitLab with the release. Not in .gitignore, so it should be in the repository: check before the first release. |
| D012 | /var/www/html/www/.gitignore | release | /srv/www/production/www/releases/{n}/.gitignore | deploy | deploy | 0644 | Stays in the repository. nginx answers 404 for every name that starts with a dot. |
| D013 | /var/www/html/www/.git | drop | none | none | none | none | History lives in GitLab. Push every branch before 31 January: after 27 February this copy is gone. |
| D014 | /var/www/html/www/wp-admin | release | /srv/www/production/www/releases/{n}/wp-admin/ | deploy | deploy | 0755 | Comes from GitLab with the release, not from trweb01. |
| D015 | /var/www/html/www/wp-includes | release | /srv/www/production/www/releases/{n}/wp-includes/ | deploy | deploy | 0755 | Comes from GitLab with the release, not from trweb01. |
| D016 | /var/www/html/www/wp-content | release | /srv/www/production/www/releases/{n}/wp-content/ | deploy | deploy | 0755 | Comes from GitLab with the release, not from trweb01. |
| D017 | /var/www/html/www/wp-content/mu-plugins | release | /srv/www/production/www/releases/{n}/wp-content/mu-plugins/ | deploy | deploy | 0755 | Comes from GitLab with the release, not from trweb01. |
| D018 | /var/www/html/www/wp-content/themes/tablerock2021 | release | /srv/www/production/www/releases/{n}/wp-content/themes/tablerock2021/ | deploy | deploy | 0755 | Comes from GitLab with the release, not from trweb01. |
| D019 | /var/www/html/www/wp-content/themes/tablerock2015 | drop | none | none | none | none | Theme replaced in 2021. It stays in the GitLab history. |
| D020 | /var/www/html/www/wp-content/themes/twentytwentyfour | release | /srv/www/production/www/releases/{n}/wp-content/themes/twentytwentyfour/ | deploy | deploy | 0755 | Comes from GitLab with the release. WordPress falls back to it if the main theme fails. |
| D021 | /var/www/html/www/wp-content/plugins/advanced-custom-fields-pro | release | /srv/www/production/www/releases/{n}/wp-content/plugins/advanced-custom-fields-pro/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D022 | /var/www/html/www/wp-content/plugins/akismet | release | /srv/www/production/www/releases/{n}/wp-content/plugins/akismet/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D023 | /var/www/html/www/wp-content/plugins/classic-editor | release | /srv/www/production/www/releases/{n}/wp-content/plugins/classic-editor/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D024 | /var/www/html/www/wp-content/plugins/contact-form-7 | release | /srv/www/production/www/releases/{n}/wp-content/plugins/contact-form-7/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D025 | /var/www/html/www/wp-content/plugins/duplicate-page | release | /srv/www/production/www/releases/{n}/wp-content/plugins/duplicate-page/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D026 | /var/www/html/www/wp-content/plugins/enable-media-replace | release | /srv/www/production/www/releases/{n}/wp-content/plugins/enable-media-replace/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D027 | /var/www/html/www/wp-content/plugins/gravityforms | release | /srv/www/production/www/releases/{n}/wp-content/plugins/gravityforms/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D028 | /var/www/html/www/wp-content/plugins/redirection | release | /srv/www/production/www/releases/{n}/wp-content/plugins/redirection/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D029 | /var/www/html/www/wp-content/plugins/safe-svg | release | /srv/www/production/www/releases/{n}/wp-content/plugins/safe-svg/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D030 | /var/www/html/www/wp-content/plugins/wordpress-seo | release | /srv/www/production/www/releases/{n}/wp-content/plugins/wordpress-seo/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D031 | /var/www/html/www/wp-content/plugins/wp-mail-smtp | release | /srv/www/production/www/releases/{n}/wp-content/plugins/wp-mail-smtp/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the version that runs on trweb01 first: it was updated from the dashboard and may be newer than the repository. |
| D032 | /var/www/html/www/wp-content/plugins/wp-super-cache | release | /srv/www/production/www/releases/{n}/wp-content/plugins/wp-super-cache/ | deploy | deploy | 0755 | Comes from GitLab with the release, after committing the running version. Commit advanced-cache.php and wp-cache-config.php too: the plugin can no longer write them. |
| D033 | /var/www/html/www/wp-content/plugins/hello-dolly-old | drop | none | none | none | none | Unused since 2016. |
| D034 | /var/www/html/www/wp-content/plugins/revslider.disabled | drop | none | none | none | none | Switched off since 2019 and still reachable by URL. |
| D035 | /var/www/html/www/wp-content/languages | release | /srv/www/production/www/releases/{n}/wp-content/languages/ | deploy | deploy | 0755 | Comes from GitLab with the release. Commit the running version first. |
| D036 | /var/www/html/www/wp-content/upgrade | drop | none | none | none | none | Work directory of the dashboard updater, which is switched off. |
| D037 | /var/www/html/www/wp-content/cache | recreate | /var/lib/sites/production/www/page-cache/ | corpweb | corpweb | 0700 | Starts empty and fills itself. The release links wp-content/cache to it. |
| D038 | /var/www/html/www/wp-content/uploads | copy | /srv/data/content/www/uploads/ | corpweb | corpweb | 2755 | Files 0644. Each release links wp-content/uploads to it. Nothing in it is ever run. |
| D039 | /var/www/html/www/wp-content/uploads/.htaccess | config | /etc/nginx/snippets/www.inc | root | root | 0644 | The ban on PHP in uploads is an nginx line, standard A1. |
| D040 | /var/www/html/www/wp-content/uploads/2013 | copy | /srv/data/content/www/uploads/2013/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D041 | /var/www/html/www/wp-content/uploads/2014 | copy | /srv/data/content/www/uploads/2014/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D042 | /var/www/html/www/wp-content/uploads/2015 | copy | /srv/data/content/www/uploads/2015/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D043 | /var/www/html/www/wp-content/uploads/2016 | copy | /srv/data/content/www/uploads/2016/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D044 | /var/www/html/www/wp-content/uploads/2017 | copy | /srv/data/content/www/uploads/2017/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D045 | /var/www/html/www/wp-content/uploads/2018 | copy | /srv/data/content/www/uploads/2018/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D046 | /var/www/html/www/wp-content/uploads/2019 | copy | /srv/data/content/www/uploads/2019/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D047 | /var/www/html/www/wp-content/uploads/2020 | copy | /srv/data/content/www/uploads/2020/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D048 | /var/www/html/www/wp-content/uploads/2021 | copy | /srv/data/content/www/uploads/2021/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D049 | /var/www/html/www/wp-content/uploads/2022 | copy | /srv/data/content/www/uploads/2022/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D050 | /var/www/html/www/wp-content/uploads/2023 | copy | /srv/data/content/www/uploads/2023/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D051 | /var/www/html/www/wp-content/uploads/2024 | copy | /srv/data/content/www/uploads/2024/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D052 | /var/www/html/www/wp-content/uploads/2025 | copy | /srv/data/content/www/uploads/2025/{mm}/ | corpweb | corpweb | 2755 | Same names below the year, so every link in a page goes on working. Files 0644. |
| D053 | /var/www/html/www/wp-content/uploads/careers-applications | copy | /srv/data/content/www/careers-applications/{form}/{yyyy}/{mm}/ | corpweb | corpweb | 2700 | Personal data, so out of the web root. Files 0600. HR downloads from the dashboard. Update the stored file addresses in Gravity Forms. Those over 2 years old are past QA-014 section 7: HR to delete. |
| D054 | /var/www/html/www/wp-content/uploads/careers-applications/.htaccess | config | /etc/nginx/snippets/www.inc | root | root | 0644 | No line needed: the directory no longer has an address on the web. This row only records that the old rule is covered. |
| D055 | /var/www/html/www/wp-content/uploads/gravity\_forms-tmp | recreate | /var/lib/sites/production/www/form-uploads/ | corpweb | corpweb | 0700 | Half-finished form uploads. Not copied. |
| D056 | /var/www/html/www/wp-content/uploads/wpseo | copy | /srv/data/content/www/uploads/wpseo/ | corpweb | corpweb | 2755 | Files 0644. |
| D057 | /var/www/html/www/forms | copy | /srv/data/content/published/forms/ | content | content | 2755 | Files 0644. Client Services replaces them over SFTP. No release touches them. Same address as before. |
| D058 | /var/www/html/www/Forms | config | /etc/nginx/snippets/www.inc | root | root | 0644 | /Forms/ with a capital F is an nginx line that serves forms/. No link on disk. |
| D059 | /var/www/html/www/coc | copy | /srv/data/content/published/coc/ | content | content | 2755 | Files 0644. Client Services replaces them over SFTP. No release touches them. Same address as before, also without https. |

… (113 more rows in the original file)
