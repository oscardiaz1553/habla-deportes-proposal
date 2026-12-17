<?php
/** 04-paginas.php: crea (si faltan) las 14 páginas del sitio y fija Inicio como portada. Idempotente; no borra nada. */
$P = [ 'inicio' => 'Inicio', 'junior' => 'Junior', 'seleccion' => 'Selección', 'videos' => 'Videos', 'shorts' => 'Shorts', 'video' => 'Video',
	'articulo' => 'Artículo', 'en-vivo' => 'En vivo', 'temporada-de-humo' => 'Temporada de humo', 'datos' => 'Datos',
	'contacto' => 'Contacto', 'legales' => 'Legales', 'buscar' => 'Buscar' ];
$ids = [];
foreach ( $P as $slug => $titulo ) {
	$ex = get_page_by_path( $slug );
	if ( $ex ) { $ids[ $slug ] = $ex->ID; echo "existe $slug #{$ex->ID}\n"; continue; }
	$id = wp_insert_post( [ 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => $titulo, 'post_name' => $slug ], true );
	if ( is_wp_error( $id ) ) { echo "ERROR $slug: " . $id->get_error_message() . "\n"; continue; }
	$ids[ $slug ] = $id; echo "creada $slug #$id\n";
}
update_option( 'show_on_front', 'page' );
update_option( 'page_on_front', $ids['inicio'] );
echo "portada: #{$ids['inicio']}\n";
