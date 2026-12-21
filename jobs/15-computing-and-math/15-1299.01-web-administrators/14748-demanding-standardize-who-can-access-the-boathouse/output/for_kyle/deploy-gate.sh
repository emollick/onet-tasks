#!/usr/bin/env bash
# /srv/mcb/bin/deploy-gate.sh
# The only thing the GitHub deploy key can do on the server: copy the theme, copy the mu-plugins,
# flush the cache. No shell, no database, no staging. In ~mcbsite/.ssh/authorized_keys:
#
#   restrict,command="/srv/mcb/bin/deploy-gate.sh" ssh-ed25519 AAAA... gh-deploy-2026
#
# A refused command is logged:  journalctl -t deploy-gate
set -euf -o pipefail

cmd="${SSH_ORIGINAL_COMMAND:-}"
wp_content=/srv/mcb/prod/wp-content
copy="^rsync --server -[A-Za-z0-9.]+ (--delete(-before|-during|-delay)? )?\. $wp_content/(themes/mcb|mu-plugins)/\$"

if [[ "$cmd" =~ $copy ]]; then
  exec $cmd
elif [[ "$cmd" == 'cd /srv/mcb/prod && wp cache flush' ]]; then
  cd /srv/mcb/prod
  exec wp cache flush
fi

logger -t deploy-gate "refused: $cmd" || true
echo "deploy-gate: refused" >&2
exit 126
