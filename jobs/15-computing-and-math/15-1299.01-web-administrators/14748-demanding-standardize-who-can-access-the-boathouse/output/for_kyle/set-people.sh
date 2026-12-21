#!/usr/bin/env bash
# set-people.sh   Run once, on production, straight after roles.json 2026.1 has loaded.
#
# roles.json does not touch people. The moment it loads, everyone whose old role is gone can do
# nothing until this has run. It takes about a minute. Safe to run twice.
#
#   cd /srv/mcb/prod && bash /srv/mcb/bin/set-people.sh
#
# Already closed before this runs (Order of work, steps 6 and 11): arthur.novak, testuser2, i122, i126,
# i209, i213, i115. If one of them is still there it keeps a role that no longer exists and can do nothing.
set -euo pipefail

case "$(wp option get mcb_roles_version)" in
  2026.1*) ;;
  *) echo "roles.json 2026.1 has not loaded. Nothing changed."; exit 1 ;;
esac

KEY="$(wp db prefix)capabilities"

# Writes the level as the only thing the account holds. Not "wp user set-role", for two reasons:
#  - rights given to one person directly (justin.salazar, i210) survive set-role
#  - once the old roles are gone, set-role no longer sees the old role name and leaves it on the account.
#    Every WooCommerce update puts the shop_manager role back, so i104, i205 and patrick.wang would
#    quietly become shop managers again, refunds included.
# After today every old name is gone and plain "wp user set-role" is fine.
level() {
  wp role exists "$2" >/dev/null || { echo "No such role: $2"; exit 1; }
  wp user meta update "$1" "$KEY" "{\"$2\":true}" --format=json || echo "!! $1 NOT SET. Carry on, fix this one after."
}

# New accounts. A password is printed once for each: hand it over in person, then they change it.
add() { wp user get "$1" --field=ID >/dev/null 2>&1 || wp user create "$1" "$2" --role="$3" --display_name="$4"; }

echo "== Dock first: the key-box login keeps the banner and loses everything else"
level dockadmin    mcb_crew
level andre.murphy mcb_crew
for u in i120 i121 i123; do level "$u" mcb_crew; done

echo "== Front desk"
level i104      mcb_desk
level frontdesk mcb_desk          # closes Friday Feb 20
add i107 badge107@missioncreekboathouse.org mcb_desk "Badge 107"
add i112 badge112@missioncreekboathouse.org mcb_desk "Badge 112"

echo "== Finance and managers"
level patrick.wang   mcb_finance
level tamika.white   mcb_manager
level justin.salazar mcb_manager
wp user add-role justin.salazar mcb_health     # Policy 4.2.2(a). Nobody else gets this role.

echo "== Instructors"
for u in i201 i202 i203 i204 i205 i206 i208 i210 i211 i212 i214 i216; do level "$u" mcb_crew; done
add v09 v09@missioncreekboathouse.org mcb_crew "Volunteer V-09"
level i207 mcb_crew               # closes once V-09 has signed in as v09

echo "== Writers and the two machines"
for u in v03 v11 v14 svc_windfeed svc_sailsync; do level "$u" mcb_writer; done

echo "== Live Scan clearance dates, from Finance & HR's list of 2026-02-06"
scan() { wp user meta update "$1" mcb_live_scan "$2"; }
scan i201 2021-04-20; scan i202 2021-04-20
scan i203 2022-04-11; scan i204 2022-04-11; scan i205 2022-04-11
scan i206 2023-04-14; scan i208 2023-04-14; scan v09  2023-04-14
scan i210 2024-04-09
scan i212 2025-04-10; scan i214 2025-04-10; scan i216 2025-04-28
# i211 (prints pending) and i215 (starts Feb 23) get a date only when Finance & HR has the clearance.

echo "== Anyone still on an old role? This list should be empty."
for r in editor author contributor subscriber shop_manager marketing_lead volunteer_coord youth_manager front_desk newsletter_editor; do
  wp db query "SELECT u.user_login, '$r' FROM $(wp db prefix)users u JOIN $(wp db prefix)usermeta m ON m.user_id = u.ID AND m.meta_key = '$KEY' WHERE m.meta_value LIKE '%\"$r\"%'" --skip-column-names
done
echo "== Administrators. Expect noah.rios and rosemary.walsh, plus kyle.harrison and tuan.estrada until they are closed."
wp user list --role=administrator --fields=ID,user_login
