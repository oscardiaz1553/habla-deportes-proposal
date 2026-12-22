<?php
/**
 * Resultados de EJEMPLO (los de la tira de la maqueta) como entradas `partido`, con escudos y siglas en la taxonomía
 * `equipo`. Meta _hd_demo=1. Idempotente por título. Uso: wp --user=1 eval-file 11-partidos-demo.php
 */
require_once ABSPATH . 'wp-admin/includes/file.php'; require_once ABSPATH . 'wp-admin/includes/media.php'; require_once ABSPATH . 'wp-admin/includes/image.php';
$proto = dirname( __DIR__, 3 ) . '/propuesta/html/nueva/';
$d = new DOMDocument();
libxml_use_internal_errors( true );
$d->loadHTML( '<?xml encoding="utf-8"?>' . file_get_contents( __DIR__ . '/portada-fuente.html' ) );
$x = new DOMXPath( $d );
$equipo = function ( $nombre, $sigla, $src ) use ( $proto ) {
	$slug = sanitize_title( $nombre );
	$t = get_term_by( 'slug', $slug, 'equipo' );
	$id = $t ? $t->term_id : wp_insert_term( $nombre, 'equipo', [ 'slug' => $slug ] )['term_id'];
	update_term_meta( $id, '_hd_sigla', $sigla );
	if ( ! get_term_meta( $id, '_hd_escudo', true ) && file_exists( $proto . $src ) ) {
		$q = get_posts( [ 'post_type' => 'attachment', 'post_status' => 'inherit', 'numberposts' => 1, 'fields' => 'ids', 'meta_key' => '_hd_src', 'meta_value' => $src ] );
		if ( $q ) { $a = $q[0]; } else {
			$tmp = wp_tempnam( basename( $src ) ); copy( $proto . $src, $tmp );
			$a = media_handle_sideload( [ 'name' => basename( $src ), 'tmp_name' => $tmp ], 0 );
			if ( is_wp_error( $a ) ) { return (int) $id; }
			update_post_meta( $a, '_hd_src', $src );
		}
		update_term_meta( $id, '_hd_escudo', $a );
	}
	return (int) $id;
};
$liga = get_term_by( 'slug', 'liga-betplay', 'torneo' )->term_id ?? 0;
$n = 0; $i = 0;
foreach ( $x->query( "//a[contains(concat(' ',normalize-space(@class),' '),' bd-m ')]" ) as $a ) {
	$txt = $x->query( './/span[@class="visually-hidden"]', $a )->item( 0 )->textContent;
	if ( ! preg_match( '/^(.+?) (\d+), (.+?) (\d+), final/u', $txt, $m ) ) { continue; }
	$imgs = $x->query( './/img', $a ); $sig = $x->query( './/span[@class="bd-m__c"]', $a );
	$l = $equipo( $m[1], $sig->item( 0 )->textContent, $imgs->item( 0 )->getAttribute( 'src' ) );
	$v = $equipo( $m[3], $sig->item( 1 )->textContent, $imgs->item( 1 )->getAttribute( 'src' ) );
	$titulo = "{$m[1]} vs {$m[3]}"; $i++;
	if ( get_posts( [ 'post_type' => 'partido', 'title' => $titulo, 'numberposts' => 1, 'fields' => 'ids', 'meta_key' => '_hd_demo' ] ) ) { continue; }
	wp_insert_post( [ 'post_type' => 'partido', 'post_status' => 'publish', 'post_title' => $titulo, 'meta_input' => [
		'_hd_demo' => 1, '_hd_local' => $l, '_hd_visitante' => $v, '_hd_torneo' => $liga, '_hd_fecha' => wp_date( 'Y-m-d', time() - ( 1 + intdiv( $i, 4 ) ) * DAY_IN_SECONDS ),
		'_hd_hora' => '20:00', '_hd_goles_local' => (int) $m[2], '_hd_goles_visitante' => (int) $m[4] ] ] );
	$n++;
}
echo "partidos nuevos: $n de $i\n";
