<?php
/**
 * SEO y peso de página sin plugin: descripción de noticias y videos, Open Graph, datos estructurados y
 * recorte de lo que no se usa. Si se instala Yoast, se retira este archivo y el bloque de hd_seo_pagina().
 */

/* Las fuentes las carga el tema (solo 400 y 500); Elementor pedía además cuatro familias con todos los pesos. */
add_filter( 'elementor/frontend/print_google_fonts', '__return_false' );
add_action( 'init', function () {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
	remove_action( 'wp_head', 'wp_generator' );
} );

/** Datos para compartir de la página actual, o null donde no aplica (404, búsqueda, archivos). */
function hd_seo_datos() {
	$d = [ 'tipo' => 'website', 'imagen' => '', 'descripcion' => '', 'url' => '', 'titulo' => wp_get_document_title() ];
	if ( is_singular( [ 'post', 'video' ] ) ) {
		$p = get_queried_object();
		$texto = $p->post_excerpt ?: wp_strip_all_tags( $p->post_content );
		$d['tipo']        = 'post' === $p->post_type ? 'article' : 'video.other';
		$d['descripcion'] = wp_html_excerpt( trim( preg_replace( '/\s+/', ' ', $texto ) ) ?: get_the_title( $p ) . '. Video de Habla Deportes.', 155, '…' );
		$d['imagen']      = (string) get_the_post_thumbnail_url( $p, 'full' );
		$d['url']         = get_permalink( $p );
	} elseif ( is_page() ) {
		$s = hd_seo_pagina();
		$d['descripcion'] = $s['d'] ?? '';
		$d['url']         = get_permalink();
	} else {
		return null;
	}
	$d['imagen'] = $d['imagen'] ?: get_stylesheet_directory_uri() . '/data/compartir.jpg';
	return $d;
}

add_action( 'wp_head', function () {
	$d = hd_seo_datos();
	if ( ! $d ) { return; }
	if ( is_singular( [ 'post', 'video' ] ) ) {
		echo '<meta name="description" content="' . esc_attr( $d['descripcion'] ) . '">' . "\n";
	}
	$og = [ 'og:locale' => 'es_CO', 'og:site_name' => 'Habla Deportes', 'og:type' => $d['tipo'], 'og:title' => $d['titulo'], 'og:description' => $d['descripcion'], 'og:url' => $d['url'], 'og:image' => $d['imagen'] ];
	foreach ( $og as $k => $v ) {
		if ( $v ) { echo '<meta property="' . $k . '" content="' . esc_attr( $v ) . '">' . "\n"; }
	}
	echo '<meta name="twitter:card" content="summary_large_image">' . "\n";

	$org = [ '@type' => 'Organization', 'name' => 'Habla Deportes', 'url' => home_url( '/' ), 'sameAs' => [ 'https://www.youtube.com/@habladeportesradio' ] ];
	$ld  = null;
	$p   = get_queried_object();
	if ( is_front_page() ) {
		$ld = $org;
	} elseif ( is_singular( 'post' ) ) {
		$ld = [ '@type' => 'NewsArticle', 'headline' => get_the_title( $p ), 'image' => [ $d['imagen'] ], 'datePublished' => get_the_date( DATE_W3C, $p ), 'dateModified' => get_the_modified_date( DATE_W3C, $p ), 'author' => $org, 'publisher' => $org, 'mainEntityOfPage' => $d['url'] ];
	} elseif ( is_singular( 'video' ) && hd_yt( $p ) ) {
		$ld = [ '@type' => 'VideoObject', 'name' => get_the_title( $p ), 'description' => $d['descripcion'], 'thumbnailUrl' => [ $d['imagen'] ], 'uploadDate' => get_the_date( DATE_W3C, $p ), 'embedUrl' => 'https://www.youtube-nocookie.com/embed/' . hd_yt( $p ) ];
	}
	if ( $ld ) {
		echo '<script type="application/ld+json">' . wp_json_encode( [ '@context' => 'https://schema.org' ] + $ld, JSON_HEX_TAG | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . "</script>\n";
	}
}, 3 );

/* Hello añade su propia meta description desde el extracto: quedaría duplicada. */
add_filter( 'hello_elementor_description_meta_tag', '__return_false' );
