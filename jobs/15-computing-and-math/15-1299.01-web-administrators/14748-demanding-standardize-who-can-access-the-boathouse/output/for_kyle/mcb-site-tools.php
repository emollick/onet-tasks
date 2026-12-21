<?php
/**
 * Plugin Name: MCB Site Tools
 * Description: Dock closure banner, class rosters, role loader, tag manager snippet. Loaded from mu-plugins.
 * Version:     2.0.0
 * Author:      Mission Creek Community Boathouse
 *
 * Changelog
 *  2.0.0  2026-02-18  roles 2026.1. Banner and rosters have their own permissions. Roster shows
 *                     health details only to people Board Policy 4.2 allows. Load together with
 *                     roles.json 2026.1, never one without the other.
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
	// _mcb_staff decides who sees health details, so only the sync and administrators may write it.
	foreach ( array( '_mcb_code', '_mcb_starts', '_mcb_ends', '_mcb_staff', '_mcb_audience', '_mcb_product_id' ) as $key ) {
		register_post_meta( 'mcb_class', $key, array(
			'single'        => true,
			'type'          => 'string',
			'show_in_rest'  => true,
			'auth_callback' => function ( $allowed, $meta_key, $post_id, $user_id ) {
				$user = get_userdata( $user_id );
				return $user && ( 'svc_sailsync' === $user->user_login || user_can( $user, 'manage_options' ) );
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
		'mcb_set_closure',
		'mcb-closure',
		'mcb_closure_screen',
		'dashicons-flag',
		3
	);
	add_menu_page(
		'Class rosters',
		'Class rosters',
		'mcb_view_rosters',
		'mcb-rosters',
		'mcb_roster_screen',
		'dashicons-clipboard',
		4
	);
} );

// options.php asks for manage_options unless told otherwise. Without this line the Dock closure
// screen opens for a captain but Save is refused.
add_filter( 'option_page_capability_mcb_closure', function () {
	return 'mcb_set_closure';
} );

// Crew phones stay signed in for 30 days when "Remember Me" is ticked, so the sign-in code is not
// asked for at 5:30 every morning. Nobody else gets the longer session.
add_filter( 'auth_cookie_expiration', function ( $seconds, $user_id, $remember ) {
	$user = get_userdata( $user_id );
	if ( $remember && $user && array( 'mcb_crew' ) === array_values( $user->roles ) ) {
		return 30 * DAY_IN_SECONDS;
	}
	return $seconds;
}, 10, 3 );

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

function mcb_is_class_staff( $user, $class_id ) {
	$staff = array_map( 'trim', explode( ',', (string) get_post_meta( $class_id, '_mcb_staff', true ) ) );
	return in_array( $user->user_login, $staff, true );
}

/**
 * Board Policy 4.2.2 and 4.2.3.
 *  - mcb_health_all: Youth Programs Manager, Executive Director, Web Administrator. Every youth class.
 *  - anyone else: only the class they are assigned to, from seven days before its first day through
 *    its last day, and only with a Live Scan clearance date on the account (user meta mcb_live_scan,
 *    YYYY-MM-DD). No date, or anything that is not a date, means no.
 */
function mcb_can_see_health( $user, $class_id, $today ) {
	if ( user_can( $user, 'mcb_health_all' ) ) {
		return true;
	}
	if ( ! mcb_is_class_staff( $user, $class_id ) ) {
		return false;
	}
	$date    = '/^\d{4}-\d{2}-\d{2}$/';
	$cleared = (string) get_user_meta( $user->ID, 'mcb_live_scan', true );
	$starts  = (string) get_post_meta( $class_id, '_mcb_starts', true );
	$ends    = (string) get_post_meta( $class_id, '_mcb_ends', true );
	if ( ! preg_match( $date, $cleared ) || ! preg_match( $date, $starts ) || ! preg_match( $date, $ends ) ) {
		return false;
	}
	$opens = gmdate( 'Y-m-d', strtotime( $starts . ' 00:00:00 UTC' ) - 7 * DAY_IN_SECONDS );
	return $cleared <= $today && $today >= $opens && $today <= $ends;
}

function mcb_roster_screen() {
	$user    = wp_get_current_user();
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
		$code    = get_post_meta( $class->ID, '_mcb_code', true );
		$youth   = 'youth' === get_post_meta( $class->ID, '_mcb_audience', true );
		$contact = mcb_is_class_staff( $user, $class->ID ) || user_can( $user, 'mcb_health_all' );
		$health  = $youth && mcb_can_see_health( $user, $class->ID, $today );
		$people  = mcb_class_participants( $class->ID );

		printf( '<h2>%s %s (%d)</h2>', esc_html( $code ), esc_html( $class->post_title ), count( $people ) );
		echo '<table class="widefat striped"><thead><tr><th>Name</th>';
		if ( $contact ) {
			echo '<th>Phone</th><th>Emergency contact</th>';
		}
		if ( $youth ) {
			echo '<th>Health form</th>';
		}
		if ( $health ) {
			echo '<th>Age</th><th>Allergies</th><th>Medications / conditions</th>';
		}
		echo '</tr></thead><tbody>';

		foreach ( $people as $p ) {
			echo '<tr>';
			printf( '<td>%s</td>', esc_html( $p['name'] ) );
			if ( $contact ) {
				printf( '<td>%s</td><td>%s</td>', esc_html( $p['phone'] ), esc_html( $p['emergency'] ) );
			}
			if ( $youth ) {
				$h = mcb_health_entry( $p['order_item'] );
				printf( '<td>%s</td>', $h ? 'Received' : 'NO FORM' ); // Policy 4.2.4: anyone on this screen may be told this.
				if ( $health ) {
					printf(
						'<td>%s</td><td>%s</td><td>%s</td>',
						esc_html( $h ? $h['4'] : '' ),
						esc_html( $h ? $h['11'] : '' ),
						esc_html( $h ? $h['12'] : '' )
					);
				}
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
