<?php
/** 02-kit.php: breakpoints (mobile 767, tablet 1023) y ajustes base del kit, por meta. Idempotente. */
use Elementor\Plugin;
$kit_id = (int) get_option( 'elementor_active_kit' );
$raw = get_post_meta( $kit_id, '_elementor_page_settings', true );
if ( ! is_array( $raw ) ) { $raw = []; }
$raw['active_breakpoints']   = [ 'viewport_mobile', 'viewport_tablet' ];
$raw['viewport_mobile']      = 767;
$raw['viewport_tablet']      = 1023;
$raw['container_width']      = [ 'unit' => 'px', 'size' => 1280, 'sizes' => [] ];
$raw['space_between_widgets'] = [ 'unit' => 'px', 'size' => 0, 'column' => '0', 'row' => '0', 'isLinked' => true ];
$raw['site_name']            = 'Habla Deportes';
update_post_meta( $kit_id, '_elementor_page_settings', $raw );
Plugin::$instance->breakpoints->refresh();
\Elementor\Core\Breakpoints\Manager::compile_stylesheet_templates();
Plugin::$instance->files_manager->clear_cache();
echo "kit #$kit_id escrito: " . wp_json_encode( array_intersect_key( $raw, array_flip( [ 'active_breakpoints', 'viewport_mobile', 'viewport_tablet', 'container_width' ] ) ) ) . "\n";
