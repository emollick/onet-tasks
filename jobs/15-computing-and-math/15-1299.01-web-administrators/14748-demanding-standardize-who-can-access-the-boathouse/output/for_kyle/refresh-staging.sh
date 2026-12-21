#!/usr/bin/env bash
# /srv/mcb/bin/refresh-staging.sh   Replaces .github/workflows/refresh-staging.yml
#
# Copies the site to staging without people, health forms, orders or payment keys. Those rows never
# leave production, so staging can be used by someone with no Live Scan clearance.
#
#   mcbsite  crontab:  15 3 * * *  /srv/mcb/bin/refresh-staging.sh out
#   mcbstage crontab:  30 3 * * *  /srv/mcb/bin/refresh-staging.sh in
#
# Once, before the first night:  refresh-staging.sh wipe
# The tables left out below are never overwritten, so the old full copy has to be emptied by hand once.
#
# Staging keeps its own users, test orders and test health forms from one night to the next.
# Needs: /srv/mcb/handoff (owner mcbsite, group mcbstage, mode 2750); prod/wp-config.php mode 600;
#        prod/wp-content/uploads/gravity_forms mode 700.
set -euo pipefail
umask 027

PROD=/srv/mcb/prod
STAGE=/srv/mcb/staging
HAND=/srv/mcb/handoff

# Left out completely
SKIP=wp_users,wp_usermeta
SKIP+=,wp_gf_entry,wp_gf_entry_meta,wp_gf_entry_notes,wp_gf_draft_submissions
SKIP+=,wp_wc_orders,wp_wc_orders_meta,wp_wc_order_addresses,wp_wc_order_operational_data
SKIP+=,wp_wc_order_stats,wp_wc_order_product_lookup,wp_wc_order_tax_lookup,wp_wc_order_coupon_lookup,wp_wc_customer_lookup
SKIP+=,wp_woocommerce_order_items,wp_woocommerce_order_itemmeta,wp_woocommerce_sessions
SKIP+=,wp_woocommerce_api_keys,wp_woocommerce_payment_tokens,wp_woocommerce_payment_tokenmeta
# Copied with rows filtered out, below
PARTIAL=wp_posts,wp_postmeta,wp_comments,wp_commentmeta,wp_options

ORDERS="'shop_order','shop_order_refund','shop_order_placehold'"

case "${1:-}" in
out)
  cd "$PROD"
  dump() { wp db export "$HAND/$1.sql.new" --quiet --single-transaction --skip-lock-tables "${@:2}" && mv "$HAND/$1.sql.new" "$HAND/$1.sql"; }
  dump 1-site     --exclude_tables="$SKIP,$PARTIAL"
  dump 2-posts    --tables=wp_posts       --where="post_type NOT IN ($ORDERS)"
  dump 3-postmeta --tables=wp_postmeta    --where="post_id NOT IN (SELECT ID FROM wp_posts WHERE post_type IN ($ORDERS))"
  dump 4-comments --tables=wp_comments    --where="comment_type <> 'order_note'"
  dump 5-cmeta    --tables=wp_commentmeta --where="comment_id NOT IN (SELECT comment_ID FROM wp_comments WHERE comment_type = 'order_note')"
  # Payment, mail and newsletter keys live in options
  dump 6-options  --tables=wp_options     --where="option_name NOT LIKE '%stripe%' AND option_name NOT LIKE '%mailchimp%' AND option_name NOT LIKE '%smtp%' AND option_name NOT LIKE '%transient%'"
  ;;
in)
  cd "$STAGE"
  for f in 1-site 2-posts 3-postmeta 4-comments 5-cmeta 6-options; do
    wp db import "$HAND/$f.sql" --quiet
  done
  wp search-replace "www.missioncreekboathouse.org" "staging.missioncreekboathouse.org" --all-tables --quiet
  wp option update blog_public 0
  wp plugin deactivate woocommerce-gateway-stripe || true
  rsync -a --delete --exclude 'gravity_forms/' "$PROD/wp-content/uploads/" "$STAGE/wp-content/uploads/"
  # Proof, and a loud failure if anyone changes this script badly
  live=$(wp db query "SELECT COUNT(*) FROM wp_options WHERE option_value LIKE '%sk\\_live\\_%' OR option_value LIKE '%rk\\_live\\_%'" --skip-column-names)
  [ "$live" = "0" ] || { echo "A live payment key reached staging"; exit 1; }
  ;;
wipe)
  cd "$STAGE"
  case "$(wp option get siteurl)" in
    *//staging.*) ;;
    *) echo "This is not staging. Nothing done."; exit 1 ;;
  esac
  for t in ${SKIP//,/ }; do
    case "$t" in wp_users|wp_usermeta) continue ;; esac
    wp db query "TRUNCATE TABLE $t" || echo "$t: not on this site"
  done
  wp db query "DELETE FROM wp_users WHERE user_login NOT IN ('noah.rios','kyle.harrison')"
  wp db query "DELETE FROM wp_usermeta WHERE user_id NOT IN (SELECT ID FROM wp_users)"
  wp db query "DELETE FROM wp_posts WHERE post_type IN ($ORDERS)"
  wp db query "DELETE FROM wp_postmeta WHERE post_id NOT IN (SELECT ID FROM wp_posts)"
  wp db query "DELETE FROM wp_comments WHERE comment_type = 'order_note'"
  wp db query "DELETE FROM wp_options WHERE option_name LIKE '%stripe%' OR option_name LIKE '%mailchimp%' OR option_name LIKE '%smtp%'"
  rm -rf "$STAGE/wp-content/uploads/gravity_forms"
  ;;
*)
  echo "usage: $0 out|in|wipe"; exit 2 ;;
esac
