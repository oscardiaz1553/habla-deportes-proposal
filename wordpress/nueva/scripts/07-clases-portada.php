<?php
/**
 * 07-clases-portada.php: crea, vacías, las clases globales V4 con los nombres de clase de la maqueta (portada-clases.json).
 * No llevan estilos: sirven para que los elementos de Elementor salgan con la misma clase y el CSS de la maqueta
 * (hd-child/assets/css/portada.css) los pinte. No toca las existentes. Idempotente.
 * Uso: wp --user=1 eval-file 07-clases-portada.php
 */
use Elementor\Modules\GlobalClasses\Global_Classes_Repository;
use Elementor\Modules\GlobalClasses\Global_Classes_Parser;
$E4_SEED = 'clasesp';
require __DIR__ . '/e4-helpers.php';

/* Uso: eval-file 07-clases-portada.php [slug ...]  (sin slug: la portada; acepta varios) */
$slugs = $args ?: [ 'index' ];
$nombres = [];
foreach ( $slugs as $sl ) {
	$f = __DIR__ . '/' . ( 'index' === $sl ? 'portada' : 'pag-' . $sl ) . '-clases.json';
	$nombres = array_merge( $nombres, json_decode( file_get_contents( $f ), true ) );
}
$nombres = array_values( array_unique( $nombres ) );
$repo  = Global_Classes_Repository::make();
$all   = $repo->all( true );
$items = $all->get_items()->all();
$order = $all->get_order()->all();
$antes = count( $items );
$nuevas = 0;
foreach ( $nombres as $n ) {
	if ( isset( $items[ $n ] ) ) { continue; }
	$items[ $n ] = [ 'id' => $n, 'type' => 'class', 'label' => $n, 'variants' => [ [ 'meta' => [ 'breakpoint' => 'desktop', 'state' => null ], 'props' => [] ] ] ];
	$order[] = $n; $nuevas++;
}
$order = array_values( array_unique( $order ) );
$parsed = Global_Classes_Parser::make()->parse( [ 'items' => $items, 'order' => $order ] );
if ( ! $parsed->is_valid() ) { foreach ( $parsed->errors()->all() as $e ) { echo "ERROR {$e['key']} -> {$e['error']}\n"; } WP_CLI::error( 'Validación fallida' ); }
$repo->put( $items, $order );
\Elementor\Plugin::$instance->files_manager->clear_cache();
echo "clases: antes $antes → después " . count( $items ) . " (nuevas $nuevas)\n";
require __DIR__ . '/e4-sync-preview.php';
