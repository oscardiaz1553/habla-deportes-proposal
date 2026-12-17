<?php
/**
 * 06-pie.php: plantilla «Pie» del Theme Builder (Pro). Columnas de enlaces y texto en widgets V4
 * editables; aliados (marquesina) y redes como widget HTML de Pro. Estilo: hd-child/assets/css/tb-pie.css.
 * Idempotente. Uso: wp --user=1 eval-file 06-pie.php
 */
use Elementor\Plugin;
$E4_SEED = 'pie';
require __DIR__ . '/e4-helpers.php';

$DATA  = json_decode( file_get_contents( __DIR__ . '/menu-data.json' ), true );
$tema  = dirname( __DIR__ ) . '/hd-child/footer.php';
$php   = file_get_contents( $tema );
$tpl   = fn( $u ) => esc_url_raw( get_stylesheet_directory_uri() . '/' . $u );
$limpia = function ( $html ) use ( $tpl ) {
	return preg_replace_callback( "/<\?php echo esc_url\( get_theme_file_uri\( '([^']+)' \) \); \?>/", fn( $m ) => $tpl( $m[1] ), $html );
};
$at = fn( $v, array $extra = [] ) => array_merge( [ 'attrs' => [ 'data-hd' => $v ] ], $extra );

/* marquesina de aliados y redes: se extraen del pie de respaldo para no duplicar la fuente */
preg_match( '#<div class="mq" data-mq>.*?</p></div>#s', $php, $mq );
preg_match( '#<ul class="site-footer__social".*?</ul>#s', $php, $soc );
if ( empty( $mq[0] ) || empty( $soc[0] ) ) { WP_CLI::error( 'No encuentro aliados o redes en footer.php' ); }
$mq_html  = $limpia( $mq[0] );
$soc_html = $limpia( $soc[0] );
$logo = $limpia( "<?php echo esc_url( get_theme_file_uri( 'assets/img/logo-habla-azul.webp' ) ); ?>" );

/* el logo es un medio importado: se reutiliza el de la cabecera por _hd_src o se importa */
require_once ABSPATH . 'wp-admin/includes/file.php'; require_once ABSPATH . 'wp-admin/includes/media.php'; require_once ABSPATH . 'wp-admin/includes/image.php';
$src = dirname( __DIR__ ) . '/hd-child/assets/img/logo-habla-azul.webp';
$q = get_posts( [ 'post_type' => 'attachment', 'post_status' => 'inherit', 'numberposts' => 1, 'fields' => 'ids', 'meta_key' => '_hd_src', 'meta_value' => 'pie/logo-habla-azul.webp' ] );
if ( $q ) { $mid = (int) $q[0]; } else {
	$tmp = wp_tempnam( 'logo-habla-azul.webp' ); copy( $src, $tmp );
	$mid = media_handle_sideload( [ 'name' => 'logo-habla-azul.webp', 'tmp_name' => $tmp ], 0 );
	if ( is_wp_error( $mid ) ) { WP_CLI::error( $mid->get_error_message() ); }
	update_post_meta( $mid, '_hd_src', 'pie/logo-habla-azul.webp' ); update_post_meta( $mid, '_wp_attachment_image_alt', 'Habla Deportes' );
}

$cols = [];
foreach ( $DATA['pie']['columnas'] as $c ) {
	$ls = [ $h( 'h2', [], esc_html( $c['titulo'] ), $at( 'pie-titulo' ) ) ];
	foreach ( $c['links'] as $l ) { $ls[] = $btn( [], esc_html( $l['t'] ), $at( 'pie-link', [ 'link' => $l['u'] ] ) ); }
	$cols[] = $flex( [], $ls, $at( 'pie-col', [ 'title' => $c['titulo'] ] ) );
}
$aliados = $flex( [], [ $v3( 'aliado1', 'html', [ 'html' => $mq_html ] ) ], $at( 'pie-aliados', [ 'title' => 'Aliados' ] ) );
$marca = $flex( [], [
	$img( [], $mid, 'Habla Deportes', $at( 'pie-logo' ) ),
	$p( [], esc_html( 'Fútbol colombiano desde Barranquilla, con Junior y la Selección en el centro. El show de las mañanas, de lunes a viernes de 10:00 a. m. a 12:00 m.' ), $at( 'pie-sobre' ) ),
	$v3( 'redes01', 'html', [ 'html' => $soc_html ] ),
], $at( 'pie-marca', [ 'title' => 'Marca y redes' ] ) );
$base = $p( [], esc_html( '© 2026 Habla Deportes · Barranquilla, Colombia. Sitio de ejemplo para la propuesta de rediseño: datos, nombres y cifras son ilustrativos.' ), $at( 'pie-base' ) );

$arbol = $flex( [], [ $flex( [], [
	$aliados,
	$flex( [], [ $marca, $flex( [], $cols, $at( 'pie-nav', [ 'title' => 'Enlaces' ] ) ) ], $at( 'pie-split' ) ),
	$base,
], $at( 'pie-in' ) ) ], $at( 'pie', [ 'tag' => 'div', 'title' => 'Pie' ] ) );

$id = $e4_plantilla( 'footer', 'Pie Habla Deportes' );
$e4_guardar( $id, [ $arbol ] );
$e4_condiciones( $id, [ [ 'type' => 'include', 'name' => 'general' ] ] );
Plugin::$instance->files_manager->clear_cache();
echo "pie #$id listo (logo #$mid)\n";
