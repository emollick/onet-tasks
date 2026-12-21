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
