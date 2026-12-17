<?php
/**
 * 05-cabecera.php: plantilla «Cabecera» del Theme Builder (Pro): cápsula con logo, mega-menu y buscador.
 * Datos: menu-data.json (extraer-menu.py). Estilo: hd-child/assets/css/tb-cabecera.css por atributos data-hd.
 * Idempotente: reutiliza la plantilla por título y reescribe su árbol. Uso: wp --user=1 eval-file 05-cabecera.php
 */
use Elementor\Plugin;
use Elementor\Modules\AtomicWidgets\PropTypes\Primitives\String_Prop_Type;
$E4_SEED = 'cabecera';
require __DIR__ . '/e4-helpers.php';

$DATA = json_decode( file_get_contents( __DIR__ . '/menu-data.json' ), true );
$IMG  = dirname( __DIR__, 3 ) . '/propuesta/html/nueva/';

/* medios: se importan una vez (clave = ruta de origen) y se reutilizan */
require_once ABSPATH . 'wp-admin/includes/file.php';
require_once ABSPATH . 'wp-admin/includes/media.php';
require_once ABSPATH . 'wp-admin/includes/image.php';
$media = function ( $rel, $alt = '' ) use ( $IMG ) {
	$q = get_posts( [ 'post_type' => 'attachment', 'post_status' => 'inherit', 'numberposts' => 1, 'fields' => 'ids', 'meta_key' => '_hd_src', 'meta_value' => $rel ] );
	if ( $q ) { return (int) $q[0]; }
	$src = $IMG . $rel;
	if ( ! file_exists( $src ) ) { WP_CLI::error( "No existe $src" ); }
	$tmp = wp_tempnam( basename( $src ) ); copy( $src, $tmp );
	$id = media_handle_sideload( [ 'name' => basename( $src ), 'tmp_name' => $tmp ], 0 );
	if ( is_wp_error( $id ) ) { WP_CLI::error( $id->get_error_message() ); }
	update_post_meta( $id, '_hd_src', $rel );
	update_post_meta( $id, '_wp_attachment_image_alt', $alt );
	echo "medio importado $rel #$id\n";
	return (int) $id;
};
$at = fn( $v, array $extra = [] ) => array_merge( [ 'attrs' => [ 'data-hd' => $v ] ], $extra );

/* ---- panel de cada ítem (contenedor V3 hijo del mega-menu) ---- */
$panel = function ( array $it ) use ( $flex, $h, $btn, $img, $p, $at, $media, $uid ) {
	$p0 = $it['panel'];
	$hijos = [];
	if ( $p0 && $p0['destacado'] ) {
		$z1 = [];
		if ( $p0['z0'] ) { $z1[] = $h( 'h3', [], esc_html( $p0['z0']['t'] ), $at( 'mega-titulo', [ 'link' => $p0['z0']['u'] ] ) ); }
		$links = [];
		foreach ( $p0['grupos'][0]['links'] as $l ) { $links[] = $btn( [], esc_html( $l['t'] ), $at( 'mega-link', [ 'link' => $l['u'] ] ) ); }
		$z1[] = $flex( [], $links, $at( 'mega-links' ) );
		$d = $p0['destacado'];
		$z2 = $flex( [], [
			$img( [], $media( $d['img'] ), $d['alt'], $at( 'mega-foto', [] ) ),
			$p( [], esc_html( $d['etiqueta'] ), $at( 'mega-etiqueta' ) ),
			$h( 'h4', [], esc_html( $d['titulo'] ), $at( 'mega-titular' ) ),
			$p( [], esc_html( $d['meta'] ), $at( 'mega-meta' ) ),
		], $at( 'mega-z2', [ 'link' => $d['url'], 'title' => 'Tarjeta destacada' ] ) );
		$hijos[] = $flex( [], [ $flex( [], $z1, $at( 'mega-z1' ) ), $z2 ], $at( 'mega-grid', [ 'title' => 'Panel' ] ) );
	} elseif ( $p0 ) {
		$cols = [];
		foreach ( $p0['grupos'] as $g ) {
			$ls = [ $p( [], esc_html( $g['rotulo'] ), $at( 'mega-rotulo' ) ) ];
			foreach ( $g['links'] as $l ) { $ls[] = $btn( [], esc_html( $l['t'] ), $at( 'mega-link', [ 'link' => $l['u'] ] ) ); }
			$cols[] = $flex( [], $ls, $at( 'mega-col' ) );
		}
		$hijos[] = $flex( [], $cols, $at( 'mega-grid-mas', [ 'title' => 'Panel' ] ) );
	}
	return [ 'id' => $uid(), 'elType' => 'container', 'isInner' => true, 'settings' => [ '_title' => $it['titulo'], 'content_width' => 'full' ], 'elements' => $hijos ];
};

/* ---- mega-menu ---- */
$items = []; $paneles = [];
foreach ( $DATA['items'] as $i => $it ) {
	$items[]   = [ '_id' => substr( md5( 'mm-item-' . $i ), 0, 7 ), 'item_title' => $it['titulo'],
		'item_link' => [ 'url' => str_starts_with( $it['url'], '/' ) ? home_url( $it['url'] ) : $it['url'], 'is_external' => '', 'nofollow' => '' ],
		'item_dropdown_content' => $it['panel'] ? 'yes' : 'no' ];
	$paneles[] = $panel( $it );
}
$mm = [ 'id' => 'mmenu01', 'elType' => 'widget', 'widgetType' => 'mega-menu', 'settings' => [
	'menu_name' => 'Principal', 'menu_items' => $items, 'open_on' => 'hover', 'breakpoint_selector' => 'tablet', 'content_width' => 'fit_to_content',
	'_css_classes' => 'hd-mm' ], 'elements' => $paneles ];
$form = '<form class="hd-busca" role="search" aria-label="Buscar en la cabecera" method="get" action="' . esc_url( home_url( '/' ) ) . '"><label class="screen-reader-text" for="hd-q">Buscar en Habla Deportes</label><span class="hd-busca__campo"><svg class="hd-busca__ico" aria-hidden="true" focusable="false" viewBox="0 0 256 256"><path fill="currentColor" d="M229.66,218.34l-50.07-50.06a88.11,88.11,0,1,0-11.31,11.31l50.06,50.07a8,8,0,0,0,11.32-11.32ZM40,112a72,72,0,1,1,72,72A72.08,72.08,0,0,1,40,112Z"/></svg><input class="hd-busca__in" id="hd-q" name="s" type="search" placeholder="Buscar" autocomplete="off" enterkeyhint="search"><kbd class="hd-busca__tecla" aria-hidden="true">/</kbd></span></form>';
$buscar = [ 'id' => 'busca01', 'elType' => 'widget', 'widgetType' => 'html', 'settings' => [ 'html' => $form, '_css_classes' => 'hd-buscar' ], 'elements' => [] ];

$logo = $img( [], $media( 'assets/img/logo-habla-blanco.webp', 'Habla Deportes' ), 'Habla Deportes, ir a la portada', $at( 'logo', [ 'link' => '/' ] ) );
$arbol = $flex( [], [ $flex( [], [ $logo, $mm, $flex( [], [ $buscar ], $at( 'tools' ) ) ], $at( 'capsula' ) ) ], $at( 'cab', [ 'tag' => 'header', 'title' => 'Cabecera' ] ) );

$id = $e4_plantilla( 'header', 'Cabecera Habla Deportes' );
$e4_guardar( $id, [ $arbol ] );
$e4_condiciones( $id, [ [ 'type' => 'include', 'name' => 'general' ] ] );
Plugin::$instance->files_manager->clear_cache();
echo "cabecera #$id lista\n";
