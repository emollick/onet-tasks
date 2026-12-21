# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Farallon\_web\_access\_endorsement\_and\_questionnaire.pdf

[Open the file](inputs/Farallon_web_access_endorsement_and_questionnaire.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Farallon Specialty Mutual Insurance Company   FSM-WA 214 / 210
Page 1
Farallon Specialty Mutual Insurance Company
Web Property Access Conditions
Endorsement FSM-WA 214 (07/25). Forms part of Policy FSM-NP-0063187. Named insured: Mission Creek
Community Boathouse, San Francisco, California. Effective 12:01 a.m. February 27, 2026.
1. Definitions
Covered Web Property means each public website and domain name the Named Insured operates, and the
services that host, build, deliver or name it.
Privileged Access means the ability, through any credential, key, token, role or delegated right and whatever it is
called, to:
(a) change the program code that a Covered Web Property runs, or that it delivers to a visitor's browser;
(b) create, remove or change another person's access to a Covered Web Property, other than a customer's own
shop account; or
(c) change where a covered domain name points, or who controls it.
Ability to write or publish text and images, to take orders, or to read records is not by itself Privileged Access.
Person means an employee, officer, contractor or volunteer, present or former, who holds or knows a credential. If a
credential is shared, each individual to whom it has been given is a Person.
2. Conditions
2.1 Number. No more than three Persons have Privileged Access at any one time.
2.2 Individual and strongly authenticated. Privileged Access is used only through a credential issued to one
Person, with multi-factor authentication wherever a person signs in.
2.3 No single point of control. For each service that makes up a Covered Web Property, at least two Persons can
administer it.
2.4 Second approval. A change to program code in the Named Insured's own repositories is approved, before
release, by a Person other than its author who is competent to review it. The system that releases the change must
refuse one that has not been approved. Vendor updates installed unmodified are outside this condition.
2.5 Departures. Privileged Access ends within one business day after a Person leaves or no longer needs it. All
other access ends within ten business days.
2.6 Unattended credentials. Keys and tokens used by software, and not by a Person, do not count toward 2.1 if
each has a named owner, does one job, and has no more than the rights that job needs.
2.7 Emergency credential. One sealed emergency credential may be kept. It does not count toward 2.1 if each
opening is recorded and it is changed after use.
2.8 Review. The Named Insured reviews all access every quarter and keeps the record for three years.
3. Effect
The Company has relied on the answers in the Web Access Questionnaire (FSM-WA 210). If a condition in section
2 is not met when a loss occurs, and the failure contributed to the loss, the Company may decline that part of the
loss that arises from it.

--- page 2 of 2 ---
Farallon Specialty Mutual Insurance Company   FSM-WA 214 / 210
Page 2
Farallon Specialty Mutual Insurance Company
Web Access Questionnaire
FSM-WA 210 (07/25). Renewal of Policy FSM-NP-0063187. Received by underwriting February 2, 2026.
No.
Question
Answer
Comment
1
How many individuals have Privileged Access, as defined
in FSM-WA 214?
3
Noah, Kyle and me
2
Is every individual with Privileged Access required to use
multi-factor authentication?
Yes
3
Is every credential with Privileged Access assigned to one
individual and never shared?
Yes
4
Is Privileged Access removed within one business day
when someone leaves?
Yes
5
Are code changes approved by a second person before
release?
Yes
Noah and Kyle
6
Are card numbers entered only in fields hosted by the
payment processor?
Yes
Stripe
7
Is the administration area of the website reached only over
HTTPS?
Yes
8
Does the Named Insured have a written access standard?
In progress
To be adopted Feb 2026
9
Has the Named Insured had a loss or claim involving a
website in the past five years?
No
Pop-up on sponsor page June
2023, no loss
Declaration
I am authorized to answer for the Named Insured. The answers are true to the best of my knowledge. If I learn
before the effective date that an answer is wrong or has changed, I will tell the Company in writing without delay.
Signed: Rosemary Walsh     Title: Executive Director     Date: January 30, 2026
```

## board\_policy\_extracts.docx

[Open the file](inputs/board_policy_extracts.docx) · Word document, 37 KB

#### Mission Creek Community Boathouse

Board Policy Manual. Extracts: 3.5, 4.2, 7.1. Printed January 12, 2026

##### 3.5 Refunds and reconciliation

Adopted September 17, 2019. Amended November 16, 2022.

3.5.1 Refunds are made by front desk staff or the Executive Director. Each refund is made under the login of the person making it.

3.5.2 The person who reconciles card receipts to the bank may not make refunds, and may not hold access that would let them do so.

3.5.3 A refund over \$500 needs the Executive Director's written approval first.

3.5.4 The Finance Committee receives a monthly list of refunds prepared by the person who reconciles.

##### 4.2 Health information about youth participants

Adopted April 19, 2023.

4.2.1 "Youth health information" means anything a family gives us about the health of a participant under 18: allergies, medications, conditions, physician and the form they are written on, in any copy and in any system.

4.2.2 It may be seen only by:  
(a) the Youth Programs Manager;  
(b) the Executive Director;  
(c) an instructor or assistant, paid or volunteer, assigned to a youth class, for the participants in that class, from seven days before its first day through its last day;  
(d) a person who maintains the system that holds it, where the work cannot be done without it.

4.2.3 Nobody in 4.2.2 may see it until a Live Scan clearance for that person is on file with Finance & HR. Submitted is not cleared.

4.2.4 Front desk and dock staff may be told whether a participant's form has been received. They may not read it.

4.2.5 Forms are destroyed two years after the last class the participant attended, except where an incident report has been opened.

4.2.6 The Executive Director tells the Board Chair if youth health information has been seen by someone this policy does not allow.

##### 7.1 Accounts and systems

Adopted March 20, 2019.

7.1.1 The Executive Director and at least one other person are always able to get into, and control, every system the Boathouse depends on.

7.1.2 Accounts belong to the Boathouse and not to the person who opened them.

7.1.3 The Executive Director may set written standards under this policy. The Finance Committee adopts them.

## github\_workflows.yml

[Open the file](inputs/github_workflows.yml) · YAML, 2 KB

```
# missioncreek-boathouse/mcb-site
# Both workflow files, pasted one after the other. 2026-02-09

# ---------------------------------------------------------------
# .github/workflows/deploy.yml
# ---------------------------------------------------------------
name: Deploy to production

on:
  push:
    branches: [main]
  workflow_dispatch:

concurrency: production

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Build theme assets
        run: |
          npm ci --prefix wp-content/themes/mcb
          npm run build --prefix wp-content/themes/mcb

      - name: Load deploy key
        uses: webfactory/ssh-agent@v0.9.0
        with:
          ssh-private-key: ${{ secrets.PROD_SSH_KEY }}

      - name: Copy theme, mu-plugins and race results
        run: |
          rsync -az --delete wp-content/themes/mcb/ mcbsite@192.0.2.40:/srv/mcb/prod/wp-content/themes/mcb/
          rsync -az --delete wp-content/mu-plugins/ mcbsite@192.0.2.40:/srv/mcb/prod/wp-content/mu-plugins/
          rsync -az data/results/ mcbsite@192.0.2.40:/srv/mcb/prod/wp-content/uploads/results/

      - name: Clear caches
        run: ssh mcbsite@192.0.2.40 'cd /srv/mcb/prod && wp cache flush'

---
# ---------------------------------------------------------------
# .github/workflows/refresh-staging.yml
# ---------------------------------------------------------------
name: Refresh staging

on:
  schedule:
    - cron: "15 11 * * *"   # 03:15 Pacific, standard time
  workflow_dispatch:

jobs:
  refresh:
    runs-on: ubuntu-latest
    steps:
      - name: Load deploy key
        uses: webfactory/ssh-agent@v0.9.0
        with:
          ssh-private-key: ${{ secrets.PROD_SSH_KEY }}

      - name: Copy production to staging
        run: |
          ssh mcbsite@192.0.2.40 '
            set -e
            cd /srv/mcb/prod && wp db export /tmp/mcb-prod.sql --quiet
            cd /srv/mcb/staging && wp db import /tmp/mcb-prod.sql --quiet
            wp search-replace "www.missioncreekboathouse.org" "staging.missioncreekboathouse.org" --all-tables --quiet
            wp option update blog_public 0
            wp plugin deactivate woocommerce-gateway-stripe
            rsync -a --delete /srv/mcb/prod/wp-content/uploads/ /srv/mcb/staging/wp-content/uploads/
            rm -f /tmp/mcb-prod.sql
          '
```

## mcb-site-tools.php

[Open the file](inputs/mcb-site-tools.php) · PHP file, 8 KB

```
<?php
/**
 * Plugin Name: MCB Site Tools
 * Description: Dock closure banner, class rosters, role loader, tag manager snippet. Loaded from mu-plugins.
 * Version:     1.9.2
 * Author:      Mission Creek Community Boathouse
 *
 * Changelog
 *  1.9.2  2025-06-11  roster: health column reads Gravity Forms form 7 (was a spreadsheet)      TE
 *  1.9.0  2024-11-07  roles now come from roles.json so they are in the repo                     TE
 *  1.7.3  2024-03-29  closure banner: allow a line break in the message                          KH
 *  1.7.0  2023-02-27  class pages (mcb_class) exposed to REST for the calendar                   TE
 *  1.4.0  2019-05-30  closure banner                                                             TE
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'MCB_HEALTH_FORM', 7 );

/* ------------------------------------------------------------------ *
 *  Class pages
 * ------------------------------------------------------------------ */

add_action( 'init', function () {
	register_post_type( 'mcb_class', array(
		'label'           => 'Classes',
		'public'          => true,
		'show_in_rest'    => true,
		'capability_type' => 'post',
		'map_meta_cap'    => true,
		'supports'        => array( 'title', 'editor', 'thumbnail', 'custom-fields', 'author' ),
		'rewrite'         => array( 'slug' => 'classes' ),
		'menu_icon'       => 'dashicons-groups',
	) );

	// Meta the calendar sync writes. _mcb_staff is a comma list of logins, lead first: "i203,i210".
	foreach ( array( '_mcb_code', '_mcb_starts', '_mcb_ends', '_mcb_staff', '_mcb_audience', '_mcb_product_id' ) as $key ) {
		register_post_meta( 'mcb_class', $key, array(
			'single'        => true,
			'type'          => 'string',
			'show_in_rest'  => true,
			'auth_callback' => function () {
				return current_user_can( 'edit_posts' );
			},
		) );
	}
} );

/* ------------------------------------------------------------------ *
 *  Dock closure banner
 * ------------------------------------------------------------------ */

add_action( 'admin_init', function () {
	register_setting( 'mcb_closure', 'mcb_closure_on', array(
		'type'              => 'boolean',
		'sanitize_callback' => 'rest_sanitize_boolean',
		'default'           => false,
	) );
	register_setting( 'mcb_closure', 'mcb_closure_text', array(
		'type'              => 'string',
		'sanitize_callback' => 'sanitize_textarea_field',
		'default'           => '',
	) );
} );

add_action( 'admin_menu', function () {
	add_menu_page(
		'Dock closure',
		'Dock closure',
		'manage_options',
		'mcb-closure',
		'mcb_closure_screen',
		'dashicons-flag',
		3
	);
	add_menu_page(
		'Class rosters',
		'Class rosters',
		'edit_others_posts',
		'mcb-rosters',
		'mcb_roster_screen',
		'dashicons-clipboard',
		4
	);
} );

function mcb_closure_screen() {
	?>
	<div class="wrap">
		<h1>Dock closure</h1>
		<form method="post" action="options.php">
			<?php settings_fields( 'mcb_closure' ); ?>
			<p>
				<label>
					<input type="checkbox" name="mcb_closure_on" value="1" <?php checked( get_option( 'mcb_closure_on' ) ); ?>>
					Dock is closed. Show the red banner on every page.
				</label>
			</p>
			<p>
				<label for="mcb_closure_text">Message</label><br>
				<textarea id="mcb_closure_text" name="mcb_closure_text" rows="3" cols="50"><?php echo esc_textarea( get_option( 'mcb_closure_text' ) ); ?></textarea>
			</p>
			<?php submit_button( 'Save closure' ); ?>
		</form>
	</div>
	<?php
}

add_action( 'wp_body_open', function () {
	if ( get_option( 'mcb_closure_on' ) ) {
		printf(
			'<div class="mcb-closure" role="alert"><strong>Dock closed.</strong> %s</div>',
			nl2br( esc_html( get_option( 'mcb_closure_text' ) ) )
		);
	}
} );

/* ------------------------------------------------------------------ *
 *  Class rosters
 * ------------------------------------------------------------------ */

function mcb_roster_screen() {
	$today   = current_time( 'Y-m-d' );
	$classes = get_posts( array(
		'post_type'      => 'mcb_class',
		'posts_per_page' => -1,
		'meta_key'       => '_mcb_starts',
		'orderby'        => 'meta_value',
		'order'          => 'ASC',
		'meta_query'     => array(
			array( 'key' => '_mcb_ends', 'value' => $today, 'compare' => '>=' ),
		),
	) );

	echo '<div class="wrap"><h1>Class rosters</h1>';

	foreach ( $classes as $class ) {
		$code  = get_post_meta( $class->ID, '_mcb_code', true );
		$youth = 'youth' === get_post_meta( $class->ID, '_mcb_audience', true );

		printf( '<h2>%s %s</h2>', esc_html( $code ), esc_html( $class->post_title ) );
		echo '<table class="widefat striped"><thead><tr><th>Name</th><th>Phone</th><th>Emergency contact</th>';
		if ( $youth ) {
			echo '<th>Age</th><th>Allergies</th><th>Medications / conditions</th>';
		}
		echo '</tr></thead><tbody>';

		foreach ( mcb_class_participants( $class->ID ) as $p ) {
			echo '<tr>';
			printf( '<td>%s</td><td>%s</td><td>%s</td>', esc_html( $p['name'] ), esc_html( $p['phone'] ), esc_html( $p['emergency'] ) );
			if ( $youth ) {
				$h = mcb_health_entry( $p['order_item'] );
				printf(
					'<td>%s</td><td>%s</td><td>%s</td>',
					esc_html( $h ? $h['4'] : '' ),
					esc_html( $h ? $h['11'] : 'NO FORM' ),
					esc_html( $h ? $h['12'] : 'NO FORM' )
				);
			}
			echo '</tr>';
		}
		echo '</tbody></table>';
	}
	echo '</div>';
}

function mcb_class_participants( $class_id ) {
	$product = (int) get_post_meta( $class_id, '_mcb_product_id', true );
	$out     = array();
	if ( ! $product ) {
		return $out;
	}
	$orders = wc_get_orders( array( 'limit' => -1, 'status' => array( 'processing', 'completed' ) ) );
	foreach ( $orders as $order ) {
		foreach ( $order->get_items() as $item ) {
			if ( (int) $item->get_product_id() !== $product ) {
				continue;
			}
			$out[] = array(
				'order_item' => $item->get_id(),
				'name'       => $item->get_meta( 'Participant name' ),
				'phone'      => $order->get_billing_phone(),
				'emergency'  => $item->get_meta( 'Emergency contact' ),
			);
		}
	}
	return $out;
}

function mcb_health_entry( $order_item_id ) {
	$entries = GFAPI::get_entries( MCB_HEALTH_FORM, array(
		'status'        => 'active',
		'field_filters' => array( array( 'key' => '20', 'value' => (string) $order_item_id ) ),
	) );
	return $entries ? $entries[0] : null;
}

/* ------------------------------------------------------------------ *
 *  Role loader
 *
 *  roles.json is the only source for roles. When its "version" differs from
 *  the one last applied:
 *    - any role on the site that is not in the file is removed
 *    - every role in the file is deleted and written again exactly as listed
 *  It does not touch people. Who holds which role is set with wp user set-role.
 * ------------------------------------------------------------------ */

add_action( 'init', function () {
	$file = __DIR__ . '/roles.json';
	$spec = is_readable( $file ) ? json_decode( file_get_contents( $file ), true ) : null;
	if ( empty( $spec['roles'] ) || get_option( 'mcb_roles_version' ) === $spec['version'] ) {
		return;
	}
	foreach ( array_keys( wp_roles()->roles ) as $slug ) {
		remove_role( $slug );
	}
	foreach ( $spec['roles'] as $slug => $def ) {
		add_role( $slug, $def['name'], $def['capabilities'] );
	}
	update_option( 'mcb_roles_version', $spec['version'] );
}, 5 );

/* ------------------------------------------------------------------ *
 *  Google Tag Manager, every page including checkout
 * ------------------------------------------------------------------ */

add_action( 'wp_head', function () {
	?>
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-5MCB7Q2');</script>
	<?php
}, 1 );
```

## people\_and\_classes.xlsx

[Open the file](inputs/people_and_classes.xlsx) · Excel workbook, 11 KB

**Sheet: Staff**

| Staff on payroll at 2026-02-06 (P. Wang) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Badge | Name | Job | Type | Started | Live Scan cleared | Note |
|   | Rosemary Walsh | Executive Director | Salaried | 2018-09-04 | 2021-02-11 |   |
|   | Noah Rios | Web Administrator | Salaried | 2022-10-03 | 2022-10-19 |   |
|   | Tamika White | Marketing &amp; Communications Manager | Salaried | 2020-02-18 | 2021-02-11 |   |
|   | Andre Murphy | Waterfront Director | Salaried | 2021-04-02 | 2021-04-20 |   |
|   | Justin Salazar | Youth Programs Manager | Salaried | 2021-03-15 | 2021-03-24 |   |
|   | Patrick Wang | Finance &amp; HR | Salaried | 2020-07-06 |   | Not required for role |
| 104 |   | Front desk lead | Hourly | 2021-06-01 | 2023-05-02 |   |
| 107 |   | Front desk | Hourly | 2023-04-19 | 2023-05-02 |   |
| 112 |   | Front desk | Hourly | 2025-03-10 | 2025-03-21 |   |
| 115 |   | Volunteer coordinator | Hourly, 20 h/wk | 2022-05-09 | 2022-05-23 |   |
| 120 |   | Dock captain | Hourly | 2022-05-20 | 2022-06-01 |   |
| 121 |   | Dock captain | Hourly | 2022-05-20 | 2022-06-01 |   |
| 123 |   | Dock captain | Hourly | 2024-04-12 | 2024-04-25 |   |
| 126 |   | Boatwright | Hourly | 2022-08-01 |   | Shop only |
| 201 |   | Instructor | Seasonal | 2021-04-02 | 2021-04-20 |   |
| 202 |   | Instructor | Seasonal | 2021-04-02 | 2021-04-20 |   |
| 203 |   | Instructor | Seasonal | 2022-03-30 | 2022-04-11 |   |
| 204 |   | Instructor | Seasonal | 2022-03-30 | 2022-04-11 |   |
| 205 |   | Instructor | Seasonal | 2022-03-30 | 2022-04-11 | Covered front desk Jul-Aug 2025 |
| 206 |   | Instructor | Seasonal | 2023-04-03 | 2023-04-14 |   |
| 208 |   | Instructor | Seasonal | 2023-04-03 | 2023-04-14 |   |
| 210 |   | Instructor | Seasonal | 2024-04-01 | 2024-04-09 |   |
| 211 |   | Instructor | Seasonal | 2026-01-26 | pending | Prints submitted 2026-01-28 |
| 212 |   | Instructor | Seasonal | 2025-03-31 | 2025-04-10 |   |
| 214 |   | Instructor | Seasonal | 2025-03-31 | 2025-04-10 |   |
| 215 |   | Instructor | Seasonal | 2026-02-23 |   | Starts 2026-02-23. Prints at orientation |
| 216 |   | Instructor | Seasonal | 2025-04-14 | 2025-04-28 | On leave 2025-11-10 to 2026-05-01 |

**Sheet: Former staff**

| Left in the last 12 months |   |   |   |   |   |
|---|---|---|---|---|---|
| Badge | Name | Job | Started | Last day | Note |
|   | Tuan Estrada | Web &amp; Systems Coordinator | 2016-04-11 | 2025-08-29 | Final check 2025-08-29. Laptop returned |
| 207 |   | Instructor | 2023-04-03 | 2025-10-31 | Live Scan 2023-04-14. Now volunteers, see V-09 |
| 209 |   | Instructor | 2024-04-01 | 2025-10-31 | Not returning |
| 213 |   | Instructor | 2025-03-31 | 2025-12-19 | Moved away |
| 122 |   | Dock captain | 2023-04-28 | 2025-11-30 |   |

**Sheet: Board and contractors**

| Not on payroll |   |   |   |   |   |
|---|---|---|---|---|---|
| Name | Role | Since | Agreement | Live Scan cleared | Note |
| Arthur Novak | Board treasurer, finance committee chair | 2019-01-15 | n/a |   | No program contact |
| Kyle Harrison | Web developer, contractor | 2023-01-16 | SOW 2026-01, 10 h/month, through 2026-12-31 |   |   |

**Sheet: Volunteers**

| Volunteers with any login (about 60 others have none) |   |   |   |   |
|---|---|---|---|---|
| No. | Does what | Since | Live Scan cleared | Note |
| V-03 | Monthly newsletter | 2019-11-12 |   |   |
| V-09 | Youth class assistant | 2025-11-08 | 2023-04-14 | Was badge 207. Still uses login i207 |
| V-11 | Winter series scorer, posts results | 2023-06-05 |   |   |
| V-14 | Photographer | 2024-07-19 | 2024-08-02 |   |

**Sheet: Spring classes**

| Spring 2026 classes and who teaches them (J. Salazar, 2026-02-05) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Code | Class | Audience | First day | Last day | Meets | Lead | Assistant |
| A-201 | Adult Basic Keelboat 1 | adult | 2026-02-14 | 2026-03-21 | Sat 9:00 | 201 |   |
| A-202 | Adult Basic Keelboat 1 | adult | 2026-02-15 | 2026-03-22 | Sun 9:00 | 202 |   |
| Y-101 | Opti Beginners (8-11) | youth | 2026-02-28 | 2026-04-25 | Sat 9:30 | 203 | 210 |
| Y-102 | Opti Intermediate (9-12) | youth | 2026-02-28 | 2026-04-25 | Sat 13:00 | 206 | V-09 |
| Y-103 | Feva Crew (11-14) | youth | 2026-03-01 | 2026-05-03 | Sun 10:00 | 205 | 214 |
| A-203 | Women on the Water | adult | 2026-03-01 | 2026-03-29 | Sun 13:30 | 204 |   |
| Y-104 | After School Sailing | youth | 2026-03-04 | 2026-05-06 | Wed 15:30 | 208 | 211 |
| Y-105 | After School Sailing | youth | 2026-03-06 | 2026-05-08 | Fri 15:30 | 203 | 206 |
| A-204 | Adult Dinghy 1 | adult | 2026-03-07 | 2026-04-11 | Sat 9:00 | 201 | 215 |
| A-205 | Adult Dinghy 2 | adult | 2026-03-08 | 2026-04-12 | Sun 9:00 | 208 |   |
| A-206 | Evening Keelboat | adult | 2026-03-10 | 2026-04-14 | Tue 17:30 | 202 |   |
| A-207 | Paddle &amp; Safety | adult | 2026-03-14 | 2026-03-14 | Sat 13:00 | 204 |   |
| A-208 | Adult Basic Keelboat 2 | adult | 2026-03-28 | 2026-05-02 | Sat 9:00 | 204 | 215 |
| Y-106 | Spring Break Camp | youth | 2026-04-06 | 2026-04-10 | Mon-Fri 9:00 | 214 | 210 |
| Y-107 | Race Team Prep (13-17) | youth | 2026-04-11 | 2026-06-06 | Sat 13:00 | 212 | 205 |
| A-209 | Evening Keelboat | adult | 2026-04-21 | 2026-05-26 | Tue 17:30 | 202 |   |
| A-210 | Adult Dinghy 1 | adult | 2026-05-09 | 2026-06-13 | Sat 9:00 | 216 | 201 |

## platform\_access\_2026-02-09.xlsx

[Open the file](inputs/platform_access_2026-02-09.xlsx) · Excel workbook, 17 KB

**Sheet: About**

| Access exports, everything except WordPress |   |
|---|---|
| Pulled | Monday 2026-02-09, by Noah Rios, from each vendor's own user or access page. |
| WordPress | Separate files: wp\_users, wp\_usermeta, roles.json, signin\_activity\_90d. The 3,912 shop customers (role "customer" and nothing else) are left out of the user files. |
| Badge numbers | Hourly staff, instructors and volunteers are listed by badge number, as payroll does. WordPress logins for them are "i" + badge or "v" + number. |
| Blank cells | The vendor page showed nothing there. |

**Sheet: GitHub**

| Organization: missioncreek-boathouse |   |   |   |   |   |
|---|---|---|---|---|---|
| Setting | Value |   |   |   |   |
| Plan | Free |   |   |   |   |
| Base permission for members | No access |   |   |   |   |
| Require two-factor for members | Off |   |   |   |   |
| Forking of private repositories | Not allowed |   |   |   |   |
| Repositories |   |   |   |   |   |
| Repository | Visibility | Default branch | Branch rules | What is in it |   |
| mcb-site | Private | main | None | Theme, mu-plugins (incl. mcb-site-tools.php, roles.json), data/results/\*.csv, workflows |   |
| mcb-brand | Private | main | None | Logos, fonts, sponsor artwork |   |
| mcb-docs | Private | main | None | Boat manuals, rigging diagrams |   |
| People |   |   |   |   |   |
| Handle | Type | Organization role | Repository access | Two-factor | Last activity |
| testrada-dev | Member | Owner | all | Disabled | 2025-08-27 |
| noahr-mcb | Member | Owner | all | Enabled | 2026-02-06 |
| kharrison | Member | Member | mcb-site: Write | Enabled | 2026-02-03 |
| twhite-mcb | Member | Member | mcb-brand: Write | Enabled | 2026-01-14 |
| bayresults | Outside collaborator |   | mcb-site: Write | Disabled | 2026-02-01 |
| Deploy keys, mcb-site |   |   |   |   |   |
| Title | Access | Added | Last used |   |   |
| testrada-mbp | Read/write | 2021-11-04 | 2025-08-27 |   |   |
| host-pull | Read-only | 2022-10-12 | 2023-01-09 |   |   |
| Actions secrets, mcb-site |   |   |   |   |   |
| Name | Scope | Updated |   |   |   |
| PROD\_SSH\_KEY | Repository | 2023-02-21 |   |   |   |
| Last 14 runs of "Deploy to production" |   |   |   |   |   |
| Started | Trigger | Pushed by | Pull request | Reviewed by | Commit message |
| 2026-02-03 21:14 | push to main | kharrison |   |   | fix mobile nav overlap |
| 2026-02-01 19:22 | push to main | bayresults |   |   | winter series race 6 |
| 2026-01-25 19:40 | push to main | bayresults |   |   | winter series race 5 |
| 2026-01-22 10:05 | push to main | noahr-mcb |   |   | spring rates |
| 2026-01-20 22:31 | push to main | kharrison |   |   | gift card template, WC 10 compat |
| 2026-01-11 20:02 | push to main | bayresults |   |   | race 4 (fixed) |
| 2026-01-11 19:48 | push to main | bayresults |   |   | race 4 |
| 2026-01-06 14:12 | push to main | noahr-mcb |   |   | footer year |
| 2025-12-18 23:07 | push to main | kharrison |   |   | checkout field order |
| 2025-12-14 19:15 | push to main | bayresults |   |   | winter series race 3 |
| 2025-12-09 11:30 | push to main | noahr-mcb | 12 |   | holiday hours block |
| 2025-11-23 19:33 | push to main | bayresults |   |   | winter series race 2 |
| 2025-11-19 22:48 | push to main | kharrison |   |   | class page template |
| 2025-11-09 19:51 | push to main | bayresults |   |   | winter series race 1 |

**Sheet: Hosting**

| Control panel users |   |   |   |   |   |
|---|---|---|---|---|---|
| Name | Login | Panel role | What the role covers | Two-factor | Last login |
| Noah Rios | noah.rios@missioncreekboathouse.org | Owner | Everything | On | 2026-02-09 |
| Rosemary Walsh | rosemary.walsh@missioncreekboathouse.org | Administrator | Everything except closing the account | Off | 2024-10-03 |
| Kyle Harrison | kyle.harrison@missioncreekboathouse.org | Technical | Files, databases, SSH keys, both environments | On | 2026-01-20 |
| Patrick Wang | patrick.wang@missioncreekboathouse.org | Billing | Invoices and card only | On | 2026-01-06 |
| Server 192.0.2.40 |   |   |   |   |   |
| Item | Value |   |   |   |   |
| Production | /srv/mcb/prod |   |   |   |   |
| Staging | /srv/mcb/staging  (https://staging.missioncreekboathouse.org) |   |   |   |   |
| System user for both | mcbsite |   |   |   |   |
| SSH | Keys only, password sign-in off |   |   |   |   |
| Web server rule, uploads | location \~\* ^/wp-content/uploads/.\*\\.(php\|phtml\|phar)\$ { deny all; } |   |   |   |   |
| PHP | 8.2 |   |   |   |   |
| SSH keys in \~mcbsite/.ssh/authorized\_keys |   |   |   |   |   |
| Comment on key | Added |   |   |   |   |
| testrada-mbp | 2021-11-04 |   |   |   |   |
| noah@mcb-laptop | 2022-10-12 |   |   |   |   |
| kyle@kh-workstation | 2023-01-18 |   |   |   |   |
| gh-actions-deploy | 2023-02-21 |   |   |   |   |
| SFTP |   |   |   |   |   |
| Login | Locked to folder | Sign-in | Used by |   |   |
| photos\_upload | /srv/mcb/prod/wp-content/uploads/photos | Password | Tamika White, V-14 |   |   |
| Scheduled jobs, mcbsite crontab |   |   |   |   |   |
| When | Command |   |   |   |   |
| \*/5 \* \* \* \* | cd /srv/mcb/prod &amp;&amp; wp cron event run --due-now --quiet |   |   |   |   |
| 10 3 \* \* \* | /srv/mcb/bin/sailsync.sh   # class calendar to site |   |   |   |   |
| 40 4 \* \* \* | /srv/mcb/bin/host-backup.sh |   |   |   |   |

**Sheet: Cloudflare**

| Members, missioncreekboathouse.org |   |   |   |
|---|---|---|---|
| Member | Role | Two-factor | Last active |
| noah.rios@missioncreekboathouse.org | Super Administrator - All Privileges | On | 2026-01-28 |
| rosemary.walsh@missioncreekboathouse.org | Super Administrator - All Privileges | Off | 2023-09-12 |
| kyle.harrison@missioncreekboathouse.org | DNS | On | 2025-06-18 |
| tamika.white@missioncreekboathouse.org | Analytics | On | 2025-12-30 |
| API tokens |   |   |   |
| Token | Permission | Belongs to | Last used |
| host-acme | Zone: DNS: Edit (missioncreekboathouse.org) | noah.rios@missioncreekboathouse.org | 2026-01-31 |

**Sheet: Registrar**

| Domain |   |   |   |   |   |
|---|---|---|---|---|---|
| Domain | Name servers | Expires | Auto-renew | Transfer lock | Renewal card |
| missioncreekboathouse.org | Cloudflare | 2026-09-14 | On | On | ending 4410 (P. Wang) |
| mcboathouse.org | Cloudflare, forwards to main site | 2026-09-14 | On | On | ending 4410 (P. Wang) |
| Who can sign in |   |   |   |   |   |
| Login | Access | Two-factor | Last login |   |   |
| tuan.estrada@missioncreekboathouse.org | Account holder: name servers, contacts, transfers, users | Off | 2025-07-30 |   |   |
| noah.rios@missioncreekboathouse.org | Authorized user: name servers and renewals. Cannot add or remove users or change the account holder | On | 2025-10-11 |   |   |
| Password resets go by email to the account holder's login address. |   |   |   |   |   |

**Sheet: Tag Manager**

| Container GTM-5MCB7Q2 |   |   |   |
|---|---|---|---|
| Google account | Account permission | Container permission | Last published |
| noah.rios@missioncreekboathouse.org | Admin | Publish | 2025-04-22 |
| tuan.estrada@missioncreekboathouse.org | Admin | Publish | 2024-12-11 |
| tamika.white@missioncreekboathouse.org | User | Publish | 2026-01-29 |
| kyle.harrison@missioncreekboathouse.org | User | Read |   |
| v03@missioncreekboathouse.org | User | Edit |   |
| Recent versions |   |   |   |
| Version | Published | By | Name |
| 61 | 2026-01-29 | tamika.white | Meta pixel, spring session |
| 60 | 2026-01-15 | tamika.white | early bird pop-up (Custom HTML) |
| 59 | 2026-01-08 | tamika.white | remove holiday bar |
| 58 | 2025-12-02 | tamika.white | holiday gift card bar (Custom HTML) |
| 57 | 2025-11-18 | tamika.white | Giving Tuesday conversion tag |
| 56 | 2025-11-06 | tamika.white | Mailchimp connected site tag |

**Sheet: Analytics**

| GA4 property 318842907 |   |
|---|---|
| Google account | Role |
| noah.rios@missioncreekboathouse.org | Administrator |
| tuan.estrada@missioncreekboathouse.org | Administrator |
| tamika.white@missioncreekboathouse.org | Editor |
| rosemary.walsh@missioncreekboathouse.org | Viewer |
| arthur.novak@missioncreekboathouse.org | Viewer |

**Sheet: Stripe**

| Team members |   |   |   |   |
|---|---|---|---|---|
| Member | Role | Can refund from the dashboard | Two-step | Last login |
| rosemary.walsh@missioncreekboathouse.org | Administrator | Yes | On | 2025-11-04 |
| patrick.wang@missioncreekboathouse.org | Administrator | Yes | On | 2026-02-03 |
| noah.rios@missioncreekboathouse.org | View only | No | On | 2025-12-18 |
| arthur.novak@missioncreekboathouse.org | View only | No | On | 2024-02-27 |
| Connected |   |   |   |   |
| Item | Value |   |   |   |
| Site | WooCommerce Stripe gateway, live mode, card fields hosted by Stripe |   |   |   |
| Refunds started in WooCommerce | Sent to Stripe by the gateway |   |   |   |

**Sheet: Mailchimp**

| Users |   |   |   |
|---|---|---|---|
| User | Role | Two-factor | Last login |
| rosemary.walsh@missioncreekboathouse.org | Owner | On | 2025-03-19 |
| tamika.white@missioncreekboathouse.org | Admin | On | 2026-02-05 |
| tuan.estrada@missioncreekboathouse.org | Admin | Off | 2025-08-21 |
| v03@missioncreekboathouse.org | Author | Off | 2026-01-08 |

**Sheet: Google Workspace**

| Accounts |   |   |   |   |   |
|---|---|---|---|---|---|
| Address | Type | Status | Admin role | 2-Step | Note |
| rosemary.walsh@missioncreekboathouse.org | Person | Active | Super admin | On |   |
| noah.rios@missioncreekboathouse.org | Person | Active | Super admin | On |   |
| tamika.white@missioncreekboathouse.org | Person | Active |   | On |   |
| andre.murphy@missioncreekboathouse.org | Person | Active |   | Off |   |
| justin.salazar@missioncreekboathouse.org | Person | Active |   | On |   |
| patrick.wang@missioncreekboathouse.org | Person | Active |   | On |   |
| arthur.novak@missioncreekboathouse.org | Person | Active |   | On |   |
| kyle.harrison@missioncreekboathouse.org | Person | Active |   | On | Contractor |
| v03@missioncreekboathouse.org | Person | Active |   | Off |   |
| tuan.estrada@missioncreekboathouse.org | Person | Suspended 2025-09-02 |   | On | Set to be deleted 2026-03-02 (license cleanup, P. Wang) |
| desk@missioncreekboathouse.org | Group |   |   |   | 104, 107, 112 |
| dock@missioncreekboathouse.org | Group |   |   |   | A. Murphy, 120, 121, 123 |
| web@missioncreekboathouse.org | Group |   |   |   | N. Rios, R. Walsh |
| youth@missioncreekboathouse.org | Group |   |   |   | J. Salazar |

**Sheet: Forms**

| Gravity Forms on the site |   |   |   |   |   |
|---|---|---|---|---|---|
| Form | Title | Entries | What it asks | Who gets the notification email | Who works with it |
| 1 | Contact us | 6120 | Name, email, message | desk@missioncreekboathouse.org | Front desk |
| 3 | Rental inquiry | 884 | Name, phone, boat type, experience, dates | none | Front desk |
| 4 | Volunteer sign-up | 1312 | Name, phone, age band, interests | none | Badge 115 |
| 5 | Photo contest | 407 | Name, email, photo, permission to use | none | Tamika White |
| 7 | Youth participant health form | 2266 | Child's name, date of birth, allergies, medications and conditions, physician, parent signature | none | Justin Salazar, instructors |
| 8 | Youth scholarship application | 173 | Household size and income, school lunch status, letter | youth@missioncreekboathouse.org | Justin Salazar |
| 9 | Job application | 298 | Resume, work history, references | none | Rosemary Walsh |

## roles.json

[Open the file](inputs/roles.json) · JSON data, 13 KB

```
{
  "version": "2024.3",
  "roles": {
    "administrator": {
      "name": "Administrator",
      "capabilities": {
        "switch_themes": true,
        "edit_themes": true,
        "activate_plugins": true,
        "edit_plugins": true,
        "edit_users": true,
        "edit_files": true,
        "manage_options": true,
        "moderate_comments": true,
        "manage_categories": true,
        "manage_links": true,
        "upload_files": true,
        "import": true,
        "unfiltered_html": true,
        "edit_posts": true,
        "edit_others_posts": true,
        "edit_published_posts": true,
        "publish_posts": true,
        "edit_pages": true,
        "read": true,
        "edit_others_pages": true,
        "edit_published_pages": true,
        "publish_pages": true,
        "delete_pages": true,
        "delete_others_pages": true,
        "delete_published_pages": true,
        "delete_posts": true,
        "delete_others_posts": true,
        "delete_published_posts": true,
        "delete_private_posts": true,
        "edit_private_posts": true,
        "read_private_posts": true,
        "delete_private_pages": true,
        "edit_private_pages": true,
        "read_private_pages": true,
        "delete_users": true,
        "create_users": true,
        "unfiltered_upload": true,
        "edit_dashboard": true,
        "update_plugins": true,
        "delete_plugins": true,
        "install_plugins": true,
        "update_themes": true,
        "install_themes": true,
        "update_core": true,
        "list_users": true,
        "remove_users": true,
        "promote_users": true,
        "edit_theme_options": true,
        "delete_themes": true,
        "export": true,
        "manage_woocommerce": true,
        "view_woocommerce_reports": true,
        "edit_product": true,
        "read_product": true,
        "delete_product": true,
        "edit_products": true,
        "edit_others_products": true,
        "publish_products": true,
        "read_private_products": true,
        "delete_products": true,
        "delete_private_products": true,
        "delete_published_products": true,
        "delete_others_products": true,
        "edit_private_products": true,
        "edit_published_products": true,
        "manage_product_terms": true,
        "edit_product_terms": true,
        "delete_product_terms": true,
        "assign_product_terms": true,
        "edit_shop_order": true,
        "read_shop_order": true,
        "delete_shop_order": true,
        "edit_shop_orders": true,
        "edit_others_shop_orders": true,
        "publish_shop_orders": true,
        "read_private_shop_orders": true,
        "delete_shop_orders": true,
        "delete_private_shop_orders": true,
        "delete_published_shop_orders": true,
        "delete_others_shop_orders": true,
        "edit_private_shop_orders": true,
        "edit_published_shop_orders": true,
        "manage_shop_order_terms": true,
        "edit_shop_order_terms": true,
        "delete_shop_order_terms": true,
        "assign_shop_order_terms": true,
        "edit_shop_coupon": true,
        "read_shop_coupon": true,
        "delete_shop_coupon": true,
        "edit_shop_coupons": true,
        "edit_others_shop_coupons": true,
        "publish_shop_coupons": true,
        "read_private_shop_coupons": true,
        "delete_shop_coupons": true,
        "delete_private_shop_coupons": true,
        "delete_published_shop_coupons": true,
        "delete_others_shop_coupons": true,
        "edit_private_shop_coupons": true,
        "edit_published_shop_coupons": true,
        "manage_shop_coupon_terms": true,
        "edit_shop_coupon_terms": true,
        "delete_shop_coupon_terms": true,
        "assign_shop_coupon_terms": true,
        "gform_full_access": true
      }
    },
    "editor": {
      "name": "Editor",
      "capabilities": {
        "moderate_comments": true,
        "manage_categories": true,
        "manage_links": true,
        "upload_files": true,
        "unfiltered_html": true,
        "edit_posts": true,
        "edit_others_posts": true,
        "edit_published_posts": true,
        "publish_posts": true,
        "edit_pages": true,
        "read": true,
        "edit_others_pages": true,
        "edit_published_pages": true,
        "publish_pages": true,
        "delete_pages": true,
        "delete_others_pages": true,
        "delete_published_pages": true,
        "delete_posts": true,
        "delete_others_posts": true,
        "delete_published_posts": true,
        "delete_private_posts": true,
        "edit_private_posts": true,
        "read_private_posts": true,
        "delete_private_pages": true,
        "edit_private_pages": true,
        "read_private_pages": true
      }
    },
    "author": {
      "name": "Author",
      "capabilities": {
        "upload_files": true,
        "edit_posts": true,
        "edit_published_posts": true,
        "publish_posts": true,
        "read": true,
        "delete_posts": true,
        "delete_published_posts": true
      }
    },
    "contributor": {
      "name": "Contributor",
      "capabilities": {
        "edit_posts": true,
        "read": true,
        "delete_posts": true
      }
    },
    "subscriber": {
      "name": "Subscriber",
      "capabilities": {
        "read": true
      }
    },
    "customer": {
      "name": "Customer",
      "capabilities": {
        "read": true
      }
    },
    "shop_manager": {
      "name": "Shop manager",
      "capabilities": {
        "moderate_comments": true,
        "manage_categories": true,
        "manage_links": true,
        "upload_files": true,
        "edit_posts": true,
        "edit_others_posts": true,
        "edit_published_posts": true,
        "publish_posts": true,
        "edit_pages": true,
        "read": true,
        "edit_others_pages": true,
        "edit_published_pages": true,
        "publish_pages": true,
        "delete_pages": true,
        "delete_others_pages": true,
        "delete_published_pages": true,
        "delete_posts": true,
        "delete_others_posts": true,
        "delete_published_posts": true,
        "delete_private_posts": true,
        "edit_private_posts": true,
        "read_private_posts": true,
        "delete_private_pages": true,
        "edit_private_pages": true,
        "read_private_pages": true,
        "export": true,
        "import": true,
        "list_users": true,
        "edit_theme_options": true,
        "manage_woocommerce": true,
        "view_woocommerce_reports": true,
        "edit_product": true,
        "read_product": true,
        "delete_product": true,
        "edit_products": true,
        "edit_others_products": true,
        "publish_products": true,
        "read_private_products": true,
        "delete_products": true,
        "delete_private_products": true,
        "delete_published_products": true,
        "delete_others_products": true,
        "edit_private_products": true,
        "edit_published_products": true,
        "manage_product_terms": true,
        "edit_product_terms": true,
        "delete_product_terms": true,
        "assign_product_terms": true,
        "edit_shop_order": true,
        "read_shop_order": true,
        "delete_shop_order": true,
        "edit_shop_orders": true,
        "edit_others_shop_orders": true,
        "publish_shop_orders": true,
        "read_private_shop_orders": true,
        "delete_shop_orders": true,
        "delete_private_shop_orders": true,
        "delete_published_shop_orders": true,
        "delete_others_shop_orders": true,
        "edit_private_shop_orders": true,
        "edit_published_shop_orders": true,
        "manage_shop_order_terms": true,
        "edit_shop_order_terms": true,
        "delete_shop_order_terms": true,
        "assign_shop_order_terms": true,
        "edit_shop_coupon": true,
        "read_shop_coupon": true,
        "delete_shop_coupon": true,
        "edit_shop_coupons": true,
        "edit_others_shop_coupons": true,
        "publish_shop_coupons": true,
        "read_private_shop_coupons": true,
        "delete_shop_coupons": true,
        "delete_private_shop_coupons": true,
        "delete_published_shop_coupons": true,
        "delete_others_shop_coupons": true,
        "edit_private_shop_coupons": true,
        "edit_published_shop_coupons": true,
        "manage_shop_coupon_terms": true,
        "edit_shop_coupon_terms": true,
        "delete_shop_coupon_terms": true,
        "assign_shop_coupon_terms": true
      }
    },
    "marketing_lead": {
      "name": "Marketing lead",
      "capabilities": {
        "moderate_comments": true,
        "manage_categories": true,
        "manage_links": true,
        "upload_files": true,
        "unfiltered_html": true,
        "edit_posts": true,
        "edit_others_posts": true,
        "edit_published_posts": true,
        "publish_posts": true,
        "edit_pages": true,
        "read": true,
        "edit_others_pages": true,
        "edit_published_pages": true,
        "publish_pages": true,
        "delete_pages": true,
        "delete_others_pages": true,
        "delete_published_pages": true,
        "delete_posts": true,
        "delete_others_posts": true,
        "delete_published_posts": true,
        "delete_private_posts": true,
        "edit_private_posts": true,
        "read_private_posts": true,
        "delete_private_pages": true,
        "edit_private_pages": true,
        "read_private_pages": true,
        "edit_theme_options": true,
        "gravityforms_edit_forms": true,
        "gravityforms_preview_forms": true,
        "gravityforms_view_entries": true,
        "gravityforms_export_entries": true
      }
    },
    "volunteer_coord": {
      "name": "Volunteer coordinator",
      "capabilities": {
        "upload_files": true,
        "edit_posts": true,
        "edit_published_posts": true,
        "publish_posts": true,
        "read": true,
        "delete_posts": true,
        "delete_published_posts": true,
        "list_users": true,
        "create_users": true,
        "edit_users": true,
        "promote_users": true,
        "gravityforms_view_entries": true,
        "gravityforms_export_entries": true
      }
    },
    "youth_manager": {
      "name": "Youth programs",
      "capabilities": {
        "moderate_comments": true,
        "manage_categories": true,
        "manage_links": true,
        "upload_files": true,
        "unfiltered_html": true,
        "edit_posts": true,
        "edit_others_posts": true,
        "edit_published_posts": true,
        "publish_posts": true,
        "edit_pages": true,
        "read": true,
        "edit_others_pages": true,
        "edit_published_pages": true,
        "publish_pages": true,
        "delete_pages": true,
        "delete_others_pages": true,
        "delete_published_pages": true,
        "delete_posts": true,
        "delete_others_posts": true,
        "delete_published_posts": true,
        "delete_private_posts": true,
        "edit_private_posts": true,
        "read_private_posts": true,
        "delete_private_pages": true,
        "edit_private_pages": true,
        "read_private_pages": true,
        "gravityforms_create_form": true,
        "gravityforms_edit_forms": true,
        "gravityforms_delete_forms": true,
        "gravityforms_preview_forms": true,
        "gravityforms_view_entries": true,
        "gravityforms_edit_entries": true,
        "gravityforms_delete_entries": true,
        "gravityforms_view_entry_notes": true,
        "gravityforms_edit_entry_notes": true,
        "gravityforms_export_entries": true
      }
    },
    "front_desk": {
      "name": "Front desk",
      "capabilities": {
        "read": true,
        "upload_files": true,
        "manage_woocommerce": true,
        "view_woocommerce_reports": true,
        "edit_shop_order": true,
        "read_shop_order": true,

… (the rest is in the original file)
```

## signin\_activity\_90d.csv

[Open the file](inputs/signin_activity_90d.csv) · CSV table, 99 KB

| time\_local | user\_login | event | detail | ip | user\_agent |
|---|---|---|---|---|---|
| 2025-11-12 03:10:04 | tuan.estrada | app\_password\_auth | sailsync: POST /wp/v2/mcb\_class | 192.0.2.40 | SailSync/1.4 python-requests/2.31.0 |
| 2025-11-12 05:45:23 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-12 10:06:17 | i104 | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-12 11:01:33 | i115 | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-12 11:12:40 | i115 | form\_entries\_viewed | form 4 | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-12 12:39:57 | frontdesk | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-12 12:45:41 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-12 12:46:08 | frontdesk | refund\_issued | order 48704 \$420.00 | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-12 16:01:01 | tamika.white | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 Version/18.2 Safari/605.1.15 |
| 2025-11-13 03:10:28 | tuan.estrada | app\_password\_auth | sailsync: POST /wp/v2/mcb\_class | 192.0.2.40 | SailSync/1.4 python-requests/2.31.0 |
| 2025-11-13 05:45:05 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-13 06:23:04 | dockadmin | login\_ok |   | 203.0.113.77 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-13 06:26:56 | dockadmin | settings\_saved | mcb\_closure: on | 203.0.113.77 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-13 11:24:59 | frontdesk | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-13 12:45:30 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-13 15:04:46 | justin.salazar | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-13 15:08:18 | dockadmin | settings\_saved | mcb\_closure: off | 203.0.113.77 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-13 15:13:04 | i115 | login\_failed |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-13 15:19:47 | justin.salazar | post\_updated | mcb\_class | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-14 03:10:30 | tuan.estrada | app\_password\_auth | sailsync: POST /wp/v2/mcb\_class | 192.0.2.40 | SailSync/1.4 python-requests/2.31.0 |
| 2025-11-14 05:45:23 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-14 12:45:48 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-14 16:14:44 | frontdesk | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-15 03:10:12 | tuan.estrada | app\_password\_auth | sailsync: POST /wp/v2/mcb\_class | 192.0.2.40 | SailSync/1.4 python-requests/2.31.0 |
| 2025-11-15 05:41:46 | dockadmin | login\_failed |   | 203.0.113.77 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-15 05:44:39 | dockadmin | login\_ok |   | 203.0.113.77 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-15 05:45:37 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-15 05:47:02 | dockadmin | settings\_saved | mcb\_closure: on | 203.0.113.77 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-15 08:11:39 | i213 | login\_ok |   | 203.0.113.190 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-15 08:13:58 | i213 | roster\_viewed |   | 203.0.113.190 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-15 10:31:57 | frontdesk | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-15 12:45:05 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-15 13:39:20 | dockadmin | settings\_saved | mcb\_closure: off | 203.0.113.77 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-16 03:10:29 | tuan.estrada | app\_password\_auth | sailsync: POST /wp/v2/mcb\_class | 192.0.2.40 | SailSync/1.4 python-requests/2.31.0 |
| 2025-11-16 05:45:58 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-16 09:16:07 | i210 | login\_ok |   | 203.0.113.136 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-16 09:23:03 | i208 | login\_ok |   | 203.0.113.197 | Mozilla/5.0 (Linux; Android 14; SM-S921U) AppleWebKit/537.36 Chrome/142.0.0.0 Mobile Safari/537.36 |
| 2025-11-16 09:39:04 | i208 | roster\_viewed |   | 203.0.113.197 | Mozilla/5.0 (Linux; Android 14; SM-S921U) AppleWebKit/537.36 Chrome/142.0.0.0 Mobile Safari/537.36 |
| 2025-11-16 09:54:42 | i210 | roster\_viewed |   | 203.0.113.136 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_2 like Mac OS X) AppleWebKit/605.1.15 Version/18.2 Mobile/15E148 Safari/604.1 |
| 2025-11-16 12:45:13 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-17 03:10:35 | tuan.estrada | app\_password\_auth | sailsync: POST /wp/v2/mcb\_class | 192.0.2.40 | SailSync/1.4 python-requests/2.31.0 |
| 2025-11-17 05:45:16 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-17 08:20:36 | i104 | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-17 12:45:04 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-17 13:25:56 | frontdesk | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-17 13:34:09 | frontdesk | form\_entries\_viewed | form 7 | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-17 15:05:04 | tamika.white | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 Version/18.2 Safari/605.1.15 |
| 2025-11-17 15:10:15 | tamika.white | post\_updated | page 1180 spring-session | 198.51.100.22 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 Version/18.2 Safari/605.1.15 |
| 2025-11-17 15:16:46 | noah.rios | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 Version/18.2 Safari/605.1.15 |
| 2025-11-18 03:10:19 | tuan.estrada | app\_password\_auth | sailsync: POST /wp/v2/mcb\_class | 192.0.2.40 | SailSync/1.4 python-requests/2.31.0 |
| 2025-11-18 05:45:32 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-18 10:03:19 | i104 | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-18 10:08:36 | i104 | refund\_issued | order 48726 \$45.00 | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-18 10:36:03 | frontdesk | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-18 10:48:29 | frontdesk | order\_viewed | order 48727 | 198.51.100.22 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36 |
| 2025-11-18 12:30:01 | tamika.white | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 Version/18.2 Safari/605.1.15 |
| 2025-11-18 12:45:26 | svc\_windfeed | app\_password\_auth | weather station: POST /wp/v2/posts | 203.0.113.9 | WeatherLink-WP/2.0 |
| 2025-11-18 14:04:27 | kyle.harrison | login\_ok |   | 203.0.113.178 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 Version/18.2 Safari/605.1.15 |
| 2025-11-18 16:07:46 | noah.rios | login\_ok |   | 198.51.100.22 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 Version/18.2 Safari/605.1.15 |

… (646 more rows in the original file)

## what\_people\_need\_replies.docx

[Open the file](inputs/what_people_need_replies.docx) · Word document, 38 KB

#### What do you use the website and web accounts for?

Replies to my all-hands email of February 3. Pasted in as they came. RW

###### Andre Murphy, Feb 3, 7:12 am

Closure banner. That's the whole list. Duty captain looks at the wind at 5:30, and if it's a no go the banner has to be up before 7 because parents start driving at 7. We do it from our phones standing on the dock. Login is on the card in the key box, same card since spring 2024, everybody on the rota has it in their phone by now.

Mornings I do open the class list to see how many boats to rig. Names and head count. I have never written a web page and don't intend to.

###### Badge 120 (dock captain), Feb 3, 12:40 pm

Just closures. 121 and 123 say same. Please don't make it an app. If it asks for a code every time at 5:30 with wet hands somebody is going to skip it, once in a while is fine.

###### Tamika White, Feb 3, 2:05 pm

Pages, posts, class page copy and photos, every day. I approve the newsletter post V-03 drafts. Photo contest entries: I need the list once, in June. Logo files on GitHub. Mailchimp. Analytics.

Tag Manager: I need to keep Publish. I do three or four changes a month, pixels and the odd pop-up, and the spring campaign goes out the first week of March. If every tag has to wait on somebody else we will miss dates. Two-day turnaround would kill me, same-day I could live with if somebody really does it same day.

###### Justin Salazar, Feb 3, 4:48 pm

Health forms: read them, chase the missing ones, fix typos parents make, and pull a list for camp. Scholarship applications too. I write the youth class pages and publish them myself.

Instructors need allergies and meds for the kids in their own class. Some check it on the phone at the dock, some like me to print it. Printing is fine by me, I print camp anyway.

###### Badge 205 (instructor), Feb 4, 8:20 am

Asked around the instructors. Roster with names, phone, emergency contact, and for the kids the allergy stuff. Nobody uses anything else. My menu has Pages, Media, Comments, WooCommerce and I don't know what those are for.

###### Badge 104 (front desk lead), Feb 4, 10:15 am

Orders all day: look up, change the date, refund. Rental inquiries. Gift certificates. I have my own login, 107 and 112 use the counter login on the desk PC, it just stays signed in.

Also on class mornings we look to see if the kid's health form is in, because nobody goes on the water without one. That's open form 7 and search the name.

###### Badge 115 (volunteer coordinator), Feb 4, 1:32 pm

Volunteer sign-ups, I call them all back within a week. I set up website accounts for volunteers when somebody asks, maybe twice a season.

###### Patrick Wang, Feb 4, 3:00 pm

Monthly: match Stripe payouts to orders and to the bank, then sales by category for the books. Now and then I do a refund if the desk has gone home and somebody is upset on the phone. Hosting and domain invoices.

###### V-03 (newsletter), Feb 5, 9:44 am

One draft in Mailchimp and the same thing as a post on the site, monthly. Tamika reads it and pushes the button on both.

###### V-11 (race results), Feb 5, 9:10 pm

I push the results file to GitHub as bayresults on Sunday night and the results page picks it up. I only learned GitHub for this. I'd be as happy pasting the table into a post, so long as it's up the same night, the skippers are waiting.

###### V-14 (photographer), Feb 6, 11:26 am

I drop photos in the photo folder with the SFTP login. Sometimes I write a photo post and publish it. Twice a month at most.

###### Arthur Novak, Feb 6, 2:15 pm

I did not know I had a login. Send me the monthly sales figures as a PDF and I am content.

###### Badge 126 (boatwright), Feb 6, 4:30 pm

Don't use it.

###### Kyle Harrison, Feb 8, 10:52 pm

GitHub and staging is 95% of it. I build on staging and push when it looks right. Admin on live is for checking plugin screens and reading the error log when something breaks, every couple of months. DNS I touched once for the mail records.

I don't need any customer or kid data to do the work. If you want a background check I'll do one, nobody has asked. I do want somebody other than me looking at what Noah and I ship, or at least each other.

###### Me, for the record

Yearly look at Stripe, sales totals when the board asks. Job applications come to me. I want to keep a way in if Noah is hit by a bus. I sign in about once or twice a year and I can never find the password.

## wp-config\_excerpt.php

[Open the file](inputs/wp-config_excerpt.php) · PHP file, 1 KB

```
<?php
/* wp-config.php on production, pulled 2026-02-09. Database settings, keys and salts cut. */

define( 'WP_ENVIRONMENT_TYPE', 'production' );
define( 'WP_HOME',    'https://www.missioncreekboathouse.org' );
define( 'WP_SITEURL', 'https://www.missioncreekboathouse.org' );

define( 'FORCE_SSL_ADMIN', true );
define( 'WP_DEBUG', false );
define( 'WP_POST_REVISIONS', 20 );
define( 'EMPTY_TRASH_DAYS', 30 );
define( 'WP_MEMORY_LIMIT', '256M' );
define( 'WP_AUTO_UPDATE_CORE', 'minor' );
define( 'DISABLE_WP_CRON', true );

/* 2023-06-20, after the sponsor-page pop-up */
define( 'DISALLOW_FILE_EDIT', true );
define( 'DISALLOW_UNFILTERED_HTML', true );

$table_prefix = 'wp_';

require_once ABSPATH . 'wp-settings.php';
```

## wp\_usermeta\_2026-02-09.csv

[Open the file](inputs/wp_usermeta_2026-02-09.csv) · CSV table, 6 KB

| umeta\_id | user\_id | meta\_key | meta\_value |
|---|---|---|---|
| 1041 | 1 | wp\_capabilities | a:1:{s:13:"administrator";b:1;} |
| 1046 | 1 | wp\_user\_level | 10 |
| 1050 | 1 | show\_admin\_bar\_front | true |
| 1053 | 1 | locale |   |
| 1054 | 1 | \_application\_passwords | a:2:{i:0;a:7:{s:4:"uuid";s:36:"01c2a689-0a53-d6fb-5aa1-c084e722c369";s:6:"app\_id";s:0:"";s:4:"name";s:8:"old ipad";s:8:"password";s:21:"\[removed from … |
| 1057 | 4 | wp\_capabilities | a:1:{s:13:"administrator";b:1;} |
| 1061 | 4 | wp\_user\_level | 10 |
| 1064 | 4 | show\_admin\_bar\_front | true |
| 1069 | 4 | locale |   |
| 1074 | 6 | wp\_capabilities | a:1:{s:13:"administrator";b:1;} |
| 1078 | 6 | wp\_user\_level | 10 |
| 1083 | 6 | show\_admin\_bar\_front | true |
| 1087 | 6 | locale |   |
| 1089 | 7 | wp\_capabilities | a:1:{s:13:"administrator";b:1;} |
| 1092 | 7 | wp\_user\_level | 10 |
| 1097 | 7 | show\_admin\_bar\_front | true |
| 1098 | 7 | locale |   |
| 1100 | 9 | wp\_capabilities | a:1:{s:14:"marketing\_lead";b:1;} |
| 1104 | 9 | wp\_user\_level | 0 |
| 1107 | 9 | show\_admin\_bar\_front | true |
| 1108 | 9 | locale |   |
| 1109 | 11 | wp\_capabilities | a:1:{s:12:"shop\_manager";b:1;} |
| 1110 | 11 | wp\_user\_level | 0 |
| 1114 | 11 | show\_admin\_bar\_front | true |
| 1116 | 11 | locale |   |
| 1117 | 12 | wp\_capabilities | a:4:{s:13:"youth\_manager";b:1;s:15:"install\_plugins";b:1;s:16:"activate\_plugins";b:1;s:14:"update\_plugins";b:1;} |
| 1118 | 12 | wp\_user\_level | 0 |
| 1123 | 12 | show\_admin\_bar\_front | true |
| 1127 | 12 | locale |   |
| 1129 | 15 | wp\_capabilities | a:1:{s:6:"editor";b:1;} |
| 1131 | 15 | wp\_user\_level | 7 |
| 1136 | 15 | show\_admin\_bar\_front | true |
| 1137 | 15 | locale |   |
| 1138 | 17 | wp\_capabilities | a:1:{s:13:"administrator";b:1;} |
| 1143 | 17 | wp\_user\_level | 10 |
| 1148 | 17 | show\_admin\_bar\_front | true |
| 1150 | 17 | locale |   |
| 1155 | 18 | wp\_capabilities | a:1:{s:13:"administrator";b:1;} |
| 1158 | 18 | wp\_user\_level | 10 |
| 1160 | 18 | show\_admin\_bar\_front | true |
| 1163 | 18 | locale |   |
| 1168 | 18 | \_application\_passwords | a:1:{i:0;a:7:{s:4:"uuid";s:36:"ce173828-ef74-a217-69b2-4b91c257cc8c";s:6:"app\_id";s:0:"";s:4:"name";s:9:"local-dev";s:8:"password";s:21:"\[removed from export\]";s:7:"created";i:1729022400;s:9:"last\_used";i:1764654060;s:7:"last\_ip";s:13:"203.0.113.178";}} |
| 1171 | 20 | wp\_capabilities | a:1:{s:6:"author";b:1;} |
| 1176 | 20 | wp\_user\_level | 0 |
| 1180 | 20 | show\_admin\_bar\_front | true |
| 1182 | 20 | locale |   |
| 1185 | 20 | \_application\_passwords | a:1:{i:0;a:7:{s:4:"uuid";s:36:"580cf588-b4d9-bf7f-b284-5dd918aea923";s:6:"app\_id";s:0:"";s:4:"name";s:15:"weather station";s:8:"password";s:21:"\[removed from export\]";s:7:"created";i:1678303800;s:9:"last\_used";i:1770644712;s:7:"last\_ip";s:11:"203.0.113.9";}} |
| 1188 | 21 | wp\_capabilities | a:1:{s:10:"front\_desk";b:1;} |
| 1192 | 21 | wp\_user\_level | 0 |
| 1194 | 21 | show\_admin\_bar\_front | true |
| 1198 | 21 | locale |   |
| 1202 | 22 | wp\_capabilities | a:2:{s:12:"shop\_manager";b:1;s:10:"front\_desk";b:1;} |
| 1205 | 22 | wp\_user\_level | 0 |
| 1206 | 22 | show\_admin\_bar\_front | true |
| 1211 | 22 | locale |   |
| 1212 | 23 | wp\_capabilities | a:1:{s:15:"volunteer\_coord";b:1;} |
| 1216 | 23 | wp\_user\_level | 0 |
| 1218 | 23 | show\_admin\_bar\_front | true |
| 1221 | 23 | locale |   |

… (96 more rows in the original file)

## wp\_users\_2026-02-09.csv

[Open the file](inputs/wp_users_2026-02-09.csv) · CSV table, 4 KB

| ID | user\_login | display\_name | user\_email | roles | user\_registered | posts\_authored | last\_login | two\_factor |
|---|---|---|---|---|---|---|---|---|
| 1 | tuan.estrada | Tuan Estrada | tuan.estrada@missioncreekboathouse.org | administrator | 2016-04-11 | 437 | 2025-08-28 17:22:40 | no |
| 4 | rosemary.walsh | Rosemary Walsh | rosemary.walsh@missioncreekboathouse.org | administrator | 2018-09-04 | 11 | 2026-01-30 09:12:26 | no |
| 6 | arthur.novak | Arthur Novak | arthur.novak@missioncreekboathouse.org | administrator | 2019-01-22 | 0 | 2023-06-14 19:03:11 | no |
| 7 | dockadmin | Dock Office | dock@missioncreekboathouse.org | administrator | 2019-05-30 | 3 | 2026-02-07 05:41:38 | no |
| 9 | tamika.white | Tamika White | tamika.white@missioncreekboathouse.org | marketing\_lead | 2020-02-18 | 286 | 2026-02-06 16:37:15 | yes |
| 11 | patrick.wang | Patrick Wang | patrick.wang@missioncreekboathouse.org | shop\_manager | 2020-07-06 | 0 | 2026-02-02 11:29:22 | yes |
| 12 | justin.salazar | Justin Salazar | justin.salazar@missioncreekboathouse.org | youth\_manager | 2021-03-15 | 64 | 2026-02-06 17:20:53 | yes |
| 15 | andre.murphy | Andre Murphy | andre.murphy@missioncreekboathouse.org | editor | 2021-04-02 | 2 | 2025-05-11 07:40:02 | no |
| 17 | noah.rios | Noah Rios | noah.rios@missioncreekboathouse.org | administrator | 2022-10-03 | 58 | 2026-02-06 11:08:25 | yes |
| 18 | kyle.harrison | Kyle Harrison | kyle.harrison@missioncreekboathouse.org | administrator | 2023-01-17 | 1 | 2026-01-26 19:10:57 | yes |
| 20 | svc\_windfeed | Dock Weather | web@missioncreekboathouse.org | author | 2023-03-08 | 9120 |   | no |
| 21 | frontdesk | Front Desk Counter | desk@missioncreekboathouse.org | front\_desk | 2023-04-19 | 0 | 2026-02-08 08:36:25 | no |
| 22 | i104 | Badge 104 | badge104@missioncreekboathouse.org | shop\_manager,front\_desk | 2021-06-01 | 0 | 2026-02-06 10:16:59 | yes |
| 23 | i115 | Badge 115 | badge115@missioncreekboathouse.org | volunteer\_coord | 2022-05-09 | 17 | 2026-02-06 14:12:50 | no |
| 24 | i120 | Badge 120 | badge120@missioncreekboathouse.org | subscriber | 2022-05-20 | 0 | 2024-09-02 06:12:50 | no |
| 25 | i121 | Badge 121 | badge121@missioncreekboathouse.org | subscriber | 2022-05-20 | 0 |   | no |
| 26 | i122 | Badge 122 | badge122@missioncreekboathouse.org | subscriber | 2023-04-28 | 0 | 2024-05-18 06:31:09 | no |
| 27 | i123 | Badge 123 | badge123@missioncreekboathouse.org | subscriber | 2024-04-12 | 0 |   | no |
| 28 | i126 | Badge 126 | badge126@missioncreekboathouse.org | subscriber | 2022-08-01 | 0 |   | no |
| 31 | i201 | Badge 201 | badge201@missioncreekboathouse.org | editor | 2021-04-02 | 1 | 2026-02-07 09:17:08 | no |
| 32 | i202 | Badge 202 | badge202@missioncreekboathouse.org | editor | 2021-04-02 | 0 | 2026-01-10 09:18:44 | no |
| 33 | i203 | Badge 203 | badge203@missioncreekboathouse.org | editor | 2022-03-30 | 0 | 2025-12-27 09:08:10 | no |
| 34 | i204 | Badge 204 | badge204@missioncreekboathouse.org | editor | 2022-03-30 | 0 | 2025-10-18 08:40:12 | no |
| 35 | i205 | Badge 205 | badge205@missioncreekboathouse.org | editor,shop\_manager | 2022-03-30 | 4 | 2026-01-25 08:08:03 | no |
| 36 | i206 | Badge 206 | badge206@missioncreekboathouse.org | editor | 2023-04-03 | 0 | 2026-01-10 07:24:23 | no |
| 37 | i207 | Badge 207 | badge207@missioncreekboathouse.org | editor | 2023-04-03 | 0 | 2026-02-07 09:12:37 | no |
| 38 | i208 | Badge 208 | badge208@missioncreekboathouse.org | editor | 2023-04-03 | 0 | 2026-02-08 07:35:50 | yes |
| 39 | i209 | Badge 209 | badge209@missioncreekboathouse.org | editor | 2024-04-01 | 0 | 2025-10-25 08:22:17 | no |
| 40 | i210 | Badge 210 | badge210@missioncreekboathouse.org | subscriber | 2024-04-01 | 0 | 2026-02-07 09:26:51 | no |
| 41 | i211 | Badge 211 | badge211@missioncreekboathouse.org | editor | 2026-01-28 | 0 | 2026-02-07 09:09:59 | no |
| 42 | i212 | Badge 212 | badge212@missioncreekboathouse.org | editor | 2025-03-31 | 0 | 2025-08-16 07:51:36 | no |
| 43 | i213 | Badge 213 | badge213@missioncreekboathouse.org | editor | 2025-03-31 | 0 | 2025-12-06 08:11:22 | no |
| 44 | i214 | Badge 214 | badge214@missioncreekboathouse.org | editor | 2025-03-31 | 0 | 2026-02-01 09:38:22 | no |
| 45 | i216 | Badge 216 | badge216@missioncreekboathouse.org | editor | 2025-04-14 | 0 | 2025-11-02 08:03:44 | no |
| 46 | v03 | Volunteer V-03 | v03@missioncreekboathouse.org | newsletter\_editor | 2019-11-12 | 73 | 2026-01-08 20:31:09 | no |
| 47 | v11 | Volunteer V-11 | v11@missioncreekboathouse.org | subscriber | 2023-06-05 | 0 | 2023-06-05 21:10:00 | no |
| 48 | v14 | Volunteer V-14 | v14@missioncreekboathouse.org | author | 2024-07-19 | 22 | 2026-01-18 18:05:27 | no |
| 51 | testuser2 | test test | web@missioncreekboathouse.org | editor | 2024-11-06 | 0 | 2024-11-06 14:15:27 | no |
