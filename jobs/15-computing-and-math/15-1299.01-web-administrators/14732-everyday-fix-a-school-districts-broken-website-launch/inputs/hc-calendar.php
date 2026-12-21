<?php
/**
 * Plugin Name: HC Calendar
 * Description: Shows the district or building calendar from the iCal export. [hc_calendar cal="12"]
 * Version:     1.1
 * Author:      SWHESC Web Services
 *
 * Used on: Calendar (12), Elementary (14), Middle School (15), High School (16)
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

// iCal export on the district web server. %d is the calendar number.
// 12 = whole district, 14 = elementary, 15 = middle, 16 = high school
define( 'HC_CAL_FEED', 'http://10.40.8.21/calendar/export.ashx?cal=%d' );

add_shortcode( 'hc_calendar', 'hc_calendar_shortcode' );

/**
 * Download one calendar and return its events, soonest first.
 */
function hc_calendar_fetch( $cal ) {
	$url = sprintf( HC_CAL_FEED, $cal );

	// the old server is slow first thing in the morning, give it time
	$response = wp_remote_get( $url, array( 'timeout' => 20 ) );

	if ( is_wp_error( $response ) ) {
		error_log( 'hc-calendar: cal ' . $cal . ' failed: ' . $response->get_error_message() );
		return array();
	}

	// TODO: keep a copy so we don't download it on every page view
	return hc_calendar_parse( wp_remote_retrieve_body( $response ) );
}

/**
 * Turn iCal text into a list of events.
 */
function hc_calendar_parse( $ics ) {
	$ics    = preg_replace( "/\r?\n[ \t]/", '', $ics ); // unfold long lines
	$tz     = new DateTimeZone( 'America/New_York' );
	$events = array();
	$event  = null;

	foreach ( preg_split( "/\r?\n/", $ics ) as $line ) {
		if ( 'BEGIN:VEVENT' === $line ) {
			$event = array( 'title' => '', 'where' => '', 'start' => null, 'all_day' => false );
			continue;
		}
		if ( 'END:VEVENT' === $line ) {
			if ( $event && $event['start'] ) {
				$events[] = $event;
			}
			$event = null;
			continue;
		}
		if ( null === $event || false === strpos( $line, ':' ) ) {
			continue;
		}

		list( $name, $value ) = explode( ':', $line, 2 );
		$name = strtoupper( strtok( $name, ';' ) );

		if ( 'SUMMARY' === $name ) {
			$event['title'] = hc_calendar_text( $value );
		} elseif ( 'LOCATION' === $name ) {
			$event['where'] = hc_calendar_text( $value );
		} elseif ( 'DTSTART' === $name ) {
			$event['all_day'] = ( 8 === strlen( $value ) );
			$start            = new DateTime( $value, $tz );
			$event['start']   = $start->setTimezone( $tz );
		}
	}

	usort( $events, function ( $a, $b ) {
		return $a['start'] <=> $b['start'];
	} );

	return $events;
}

function hc_calendar_text( $value ) {
	return str_replace( array( '\\n', '\\N', '\\,', '\;', '\\\\' ), array( ' ', ' ', ',', ';', '\\' ), trim( $value ) );
}

/**
 * [hc_calendar cal="12" show="25"]
 */
function hc_calendar_shortcode( $atts ) {
	$atts   = shortcode_atts( array( 'cal' => 12, 'show' => 25 ), $atts, 'hc_calendar' );
	$events = hc_calendar_fetch( (int) $atts['cal'] );
	$today  = new DateTime( 'today', new DateTimeZone( 'America/New_York' ) );
	$out    = '<ul class="hc-calendar">';
	$shown  = 0;

	foreach ( $events as $event ) {
		if ( $event['start'] < $today ) {
			continue;
		}
		if ( $shown >= (int) $atts['show'] ) {
			break;
		}
		$when = $event['start']->format( $event['all_day'] ? 'D, M j' : 'D, M j, g:i a' );
		$out .= '<li><span class="hc-when">' . esc_html( $when ) . '</span> ';
		$out .= '<span class="hc-title">' . esc_html( $event['title'] ) . '</span>';
		if ( '' !== $event['where'] ) {
			$out .= ' <span class="hc-where">' . esc_html( $event['where'] ) . '</span>';
		}
		$out .= '</li>';
		$shown++;
	}

	return $out . '</ul>';
}
