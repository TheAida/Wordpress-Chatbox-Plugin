<?php
// Regression checks with a minimal WordPress boundary stub; not a full WP test.
define( 'ABSPATH', __DIR__ . '/' );
define( 'AIDA_CHATBOX_OPTION', 'aida_chatbox_settings' );
$options = array();
$allowed = true;
$nonce_valid = true;
$purges = 0;
function current_user_can( $cap ) { return $GLOBALS['allowed']; }
function check_admin_referer( $action, $field ) {
	if ( ! $GLOBALS['nonce_valid'] ) { throw new RuntimeException( 'Invalid nonce' ); }
}
function wp_unslash( $value ) {
	return is_array( $value ) ? array_map( 'wp_unslash', $value ) : stripslashes( $value );
}
function map_deep( $value, $callback ) {
	return is_array( $value ) ? array_map( function ( $item ) use ( $callback ) { return map_deep( $item, $callback ); }, $value ) : $callback( $value );
}
function sanitize_textarea_field( $value ) { return is_scalar( $value ) ? trim( strip_tags( (string) $value ) ) : ''; }
function sanitize_text_field( $value ) { return preg_replace( '/[\r\n\t ]+/', ' ', sanitize_textarea_field( $value ) ); }
function update_option( $key, $value, $autoload = null ) { $GLOBALS['options'][ $key ] = $value; }
function add_settings_error( ...$args ) {}
function __( $text, $domain ) { return $text; }
class Aida_Chatbox_Cache { public static function purge() { ++$GLOBALS['purges']; } }
require dirname( __DIR__ ) . '/includes/class-aida-chatbox-settings.php';
require dirname( __DIR__ ) . '/includes/class-aida-chatbox-admin.php';
function expect( $condition, $message ) { if ( ! $condition ) { throw new RuntimeException( $message ); } }
function slash_input( $value ) { return is_array( $value ) ? array_map( 'slash_input', $value ) : addslashes( (string) $value ); }
$prompt = "سلام O'Reilly\nPath C:\\Sales\\Aida";
$_POST = array(
	'aida_chatbox_save' => '1',
	'aida_chatbox' => slash_input( array(
		'api_key' => '<b>widget-key</b>',
		'enabled' => '1',
		'get_info_text' => '<b>' . $prompt . '</b>',
		'questions' => "First?\nSecond?\nThird?\nFourth?",
		'bottom' => '999',
		'position' => 'bad',
		'color' => '#abc',
	) ),
);
$allowed = false;
Aida_Chatbox_Admin::handle_save();
expect( empty( $options ) && 0 === $purges, 'Unauthorized submission changed settings' );
$allowed = true;
$nonce_valid = false;
try { Aida_Chatbox_Admin::handle_save(); throw new LogicException( 'Nonce was not checked' ); }
catch ( RuntimeException $error ) { expect( 'Invalid nonce' === $error->getMessage(), 'Unexpected nonce failure' ); }
expect( empty( $options ), 'Invalid nonce changed settings' );
$nonce_valid = true;
Aida_Chatbox_Admin::handle_save();
$saved = $options[ AIDA_CHATBOX_OPTION ];
expect( 'widget-key' === $saved['api_key'], 'API key markup was not removed' );
expect( $prompt === $saved['get_info_text'], 'Multiline Persian text, apostrophes or backslashes were corrupted' );
expect( array( 'First?', 'Second?', 'Third?' ) === $saved['questions'], 'Question lines or limit changed' );
expect( 5 === $saved['bottom'] && 'right' === $saved['position'], 'Offset or position validation failed' );
expect( 'aabbcc' === $saved['color'], 'Color normalization failed' );
expect( ! $saved['get_info'] && ! $saved['processing'], 'Missing checkboxes were not cleared' );
expect( 1 === $purges, 'Expected exactly one cache purge' );
echo "PASS: authorization, nonce, sanitization, multiline Persian, backslashes, questions, checkboxes and cache purge.\n";
