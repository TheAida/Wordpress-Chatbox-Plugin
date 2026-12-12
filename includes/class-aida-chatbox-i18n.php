<?php
/**
 * Locale helpers and translated plugin metadata.
 *
 * @package Aida_Chatbox
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

class Aida_Chatbox_I18n {

	/**
	 * Register metadata translation filters. WordPress loads language packs on demand.
	 */
	public static function init() {
		add_filter( 'all_plugins', array( __CLASS__, 'translate_plugin_meta' ) );
	}

	/**
	 * Resolve UI locale from WordPress site / user language.
	 *
	 * @return string Locale code (e.g. en_US, fa_IR).
	 */
	public static function get_ui_locale() {
		$locale = function_exists( 'determine_locale' ) ? determine_locale() : get_locale();
		if ( 0 === strpos( (string) $locale, 'fa' ) ) {
			return 'fa_IR';
		}

		return $locale ? $locale : 'en_US';
	}

	/**
	 * Whether the plugin UI should render RTL.
	 *
	 * @return bool
	 */
	public static function is_rtl() {
		return 'fa_IR' === self::get_ui_locale() || ( function_exists( 'is_rtl' ) && is_rtl() );
	}

	/**
	 * Translate plugin name/description on the Plugins screen when UI is Persian.
	 *
	 * @param array $plugins Installed plugins list.
	 * @return array
	 */
	public static function translate_plugin_meta( $plugins ) {
		if ( ! self::is_rtl() ) {
			return $plugins;
		}

		$basename = plugin_basename( AIDA_CHATBOX_FILE );
		if ( ! isset( $plugins[ $basename ] ) ) {
			return $plugins;
		}

		$plugins[ $basename ]['Name']        = __( 'Aivandis Sales Chatbox for Aida', 'aivandis-sales-chatbox-for-aida' );
		$plugins[ $basename ]['Description'] = __(
			'Connect your WordPress site to the Aida Sales service at aidasales.ir with Aivandis Sales Chatbox for Aida.',
			'aivandis-sales-chatbox-for-aida'
		);

		return $plugins;
	}
}
