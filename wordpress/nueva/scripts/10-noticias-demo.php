<?php
/**
 * Crea noticias de EJEMPLO con los titulares de la maqueta (portada, Junior y Selección) para que los listados dinámicos
 * tengan contenido. Cada una lleva el meta _hd_demo=1 para borrarlas cuando haya noticias reales. Idempotente por título.
 * Uso: wp --user=1 eval-file 10-noticias-demo.php
 */
$x = function ( $archivo ) {
	$d = new DOMDocument();
	libxml_use_internal_errors( true );
	$d->loadHTML( '<?xml encoding="utf-8"?>' . file_get_contents( __DIR__ . '/' . $archivo ) );
	libxml_clear_errors();
	return new DOMXPath( $d );
};
$tiene = fn( $c ) => "contains(concat(' ',normalize-space(@class),' '),' $c ')";
$adjunto = function ( $src ) {
	$q = get_posts( [ 'post_type' => 'attachment', 'post_status' => 'inherit', 'numberposts' => 1, 'fields' => 'ids', 'meta_key' => '_hd_src', 'meta_value' => $src ] );
	if ( $q ) { return (int) $q[0]; }
	$f = dirname( __DIR__, 3 ) . '/propuesta/html/nueva/' . $src;
	if ( ! file_exists( $f ) ) { return 0; }
	require_once ABSPATH . 'wp-admin/includes/file.php'; require_once ABSPATH . 'wp-admin/includes/media.php'; require_once ABSPATH . 'wp-admin/includes/image.php';
	$tmp = wp_tempnam( basename( $f ) ); copy( $f, $tmp );
	$id = media_handle_sideload( [ 'name' => basename( $f ), 'tmp_name' => $tmp ], 0 );
	if ( is_wp_error( $id ) ) { return 0; }
	update_post_meta( $id, '_hd_src', $src );
	return (int) $id;
};
$items = [];
$lee = function ( $q, $defecto, $equipo ) use ( &$items, $tiene, $adjunto ) {
	foreach ( $q->query( "//*[{$tiene('nw-lead')} or {$tiene('nw-row')} or {$tiene('tm-cv')} or {$tiene('tm-i')}]" ) as $n ) {
		$t = $q->query( ".//*[self::h3 or self::h4]", $n )->item( 0 );
		if ( ! $t ) { continue; }
		$titulo = trim( $t->textContent );
		if ( isset( $items[ $titulo ] ) ) { continue; }
		$img = $q->query( './/img', $n )->item( 0 );
		$cat = $q->query( ".//*[{$tiene('nw-c')} or {$tiene('hm-tag')}]", $n )->item( 0 );
		$sec = $q->query( 'ancestor::section[@aria-labelledby][1]', $n )->item( 0 );
		$s   = $sec ? $sec->getAttribute( 'aria-labelledby' ) : '';
		$seccion = [ 't-fc' => 'Fútbol colombiano', 't-eu' => 'Europa', 't-ex' => 'Colombianos en el exterior' ][ $s ] ?? '';
		$items[ $titulo ] = [ 'img' => $img ? $adjunto( $img->getAttribute( 'src' ) ) : 0, 'cat' => $seccion ?: ( $cat ? trim( $cat->textContent ) : $defecto ), 'equipo' => $equipo, 'sec' => $s ];
	}
};
$lee( $x( 'portada-fuente.html' ), 'Fútbol colombiano', '' );
$lee( $x( 'pag-junior-fuente.html' ), 'Junior', 'junior' );
$lee( $x( 'pag-seleccion-fuente.html' ), 'Selección', 'seleccion-colombia' );

/* cuerpo de la noticia: el del artículo de la maqueta, sin los módulos propios */
$q = $x( 'pag-articulo-fuente.html' );
$cuerpo = '';
foreach ( $q->query( "//*[{$tiene('article__body')}]/*[self::p or self::h2]" ) as $n ) {
	$cuerpo .= '<' . $n->nodeName . '>' . esc_html( trim( $n->textContent ) ) . '</' . $n->nodeName . ">\n";
}
$nuevas = 0; $h = 1;
foreach ( $items as $titulo => $i ) {
	$h += 3;
	$ya = get_posts( [ 'post_type' => 'post', 'post_status' => 'any', 'title' => $titulo, 'numberposts' => 1, 'fields' => 'ids' ] );
	if ( $ya ) { if ( $i['img'] && ! has_post_thumbnail( $ya[0] ) ) { set_post_thumbnail( $ya[0], $i['img'] ); } continue; }
	$cat = term_exists( $i['cat'], 'category' ) ?: wp_insert_term( $i['cat'], 'category' );
	$id = wp_insert_post( [ 'post_type' => 'post', 'post_status' => 'publish', 'post_title' => $titulo, 'post_content' => $cuerpo,
		'post_excerpt' => 'Noticia de ejemplo para la propuesta de rediseño: los datos y las cifras son ilustrativos.',
		'post_date' => wp_date( 'Y-m-d H:i:s', time() - $h * HOUR_IN_SECONDS ), 'post_category' => [ (int) $cat['term_id'] ], 'meta_input' => [ '_hd_demo' => 1 ] ] );
	if ( $i['img'] ) { set_post_thumbnail( $id, $i['img'] ); }
	if ( $i['equipo'] ) { wp_set_object_terms( $id, $i['equipo'], 'equipo' ); }
	$nuevas++;
}
foreach ( get_posts( [ 'post_type' => 'post', 'numberposts' => -1, 'meta_key' => '_hd_demo', 'category_name' => 'junior,fichajes' ] ) as $p ) { wp_set_object_terms( $p->ID, 'junior', 'equipo' ); }
echo 'noticias nuevas: ' . $nuevas . ' de ' . count( $items ) . "\n";
foreach ( $items as $t => $i ) { echo "  [{$i['cat']} {$i['equipo']} {$i['sec']} img={$i['img']}] " . mb_substr( $t, 0, 50 ) . "\n"; }
