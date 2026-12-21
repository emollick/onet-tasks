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
