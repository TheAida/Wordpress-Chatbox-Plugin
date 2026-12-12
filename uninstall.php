<?php
/**
 * Uninstall cleanup for Aivandis Sales Chatbox for Aida.
 *
 * @package Aida_Chatbox
 */

if ( ! defined( 'WP_UNINSTALL_PLUGIN' ) ) {
	exit;
}

delete_option( 'aida_chatbox_settings' );
