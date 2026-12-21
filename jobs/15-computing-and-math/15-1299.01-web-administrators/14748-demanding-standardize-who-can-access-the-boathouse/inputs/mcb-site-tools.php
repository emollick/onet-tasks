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
