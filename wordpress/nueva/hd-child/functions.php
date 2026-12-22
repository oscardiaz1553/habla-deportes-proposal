<?php
/** Habla Deportes (hijo): fuentes, hoja de cabecera/pie y comportamiento. El diseño de páginas vive en variables y clases globales de Elementor. */
add_filter( 'hello_elementor_page_title', '__return_false' );
add_action( 'after_setup_theme', function () { remove_theme_support( 'title-tag' ); add_theme_support( 'title-tag' ); } );

add_action( 'wp_enqueue_scripts', function () {
	$v = wp_get_theme()->get( 'Version' );
	wp_enqueue_style( 'hd-fuentes', get_theme_file_uri( 'assets/fonts/fuentes.css' ), [], filemtime( get_theme_file_path( 'assets/fonts/fuentes.css' ) ) );
	wp_enqueue_style( 'hd-cabecera-pie', get_theme_file_uri( 'assets/css/cabecera-pie.css' ), [ 'hello-elementor-theme-style' ], filemtime( get_theme_file_path( 'assets/css/cabecera-pie.css' ) ) );
	wp_enqueue_style( 'hd-tb-cabecera', get_theme_file_uri( 'assets/css/tb-cabecera.css' ), [ 'hd-cabecera-pie' ], filemtime( get_theme_file_path( 'assets/css/tb-cabecera.css' ) ) );
	wp_enqueue_style( 'hd-tb-pie', get_theme_file_uri( 'assets/css/tb-pie.css' ), [ 'hd-cabecera-pie' ], filemtime( get_theme_file_path( 'assets/css/tb-pie.css' ) ) );
	wp_enqueue_style( 'hd-base', get_stylesheet_uri(), [ 'hd-cabecera-pie' ], $v );
	wp_enqueue_script( 'hd-cabecera', get_theme_file_uri( 'assets/js/cabecera.js' ), [], filemtime( get_theme_file_path( 'assets/js/cabecera.js' ) ), [ 'in_footer' => true, 'strategy' => 'defer' ] );
	wp_enqueue_script( 'hd-tb-cabecera', get_theme_file_uri( 'assets/js/tb-cabecera.js' ), [], filemtime( get_theme_file_path( 'assets/js/tb-cabecera.js' ) ), [ 'in_footer' => true, 'strategy' => 'defer' ] );
}, 20 );
add_action( 'wp_head', function () { foreach ( [ 'archivo-latin', 'inter-latin' ] as $f ) { echo '<link rel="preload" as="font" type="font/woff2" crossorigin href="' . esc_url( get_theme_file_uri( "assets/fonts/$f.woff2" ) ) . '">' . "
"; } }, 1 );

/* Páginas con héroe a pantalla completa: la cápsula de la cabecera es transparente hasta que se encoge (como el prototipo). */
add_filter( 'body_class', function ( $c ) {
	$tiene = is_singular() && strlen( (string) get_post_meta( get_the_ID(), '_elementor_data', true ) ) > 5;
	if ( $tiene && ( is_front_page() || is_page( [ 'junior', 'videos', 'shorts', 'video', 'seleccion', 'en-vivo' ] ) ) ) { $c[] = 'hd-cab-heroe'; }
	if ( is_page( 'junior' ) ) { $c[] = 'hd-pag-junior'; }
	if ( is_singular( 'video' ) ) { $c[] = 'hd-cab-heroe'; }
	return $c;
} );

/* Portada: CSS de la maqueta (filtrado), estilos en línea y JS (carrusel, reproductor, tira, carriles). Atributo data-page para sus reglas html[data-page]. */
add_action( 'wp_enqueue_scripts', function () {
	if ( ! is_front_page() ) { return; }
	foreach ( [ 'portada' => [ 'hd-tb-pie' ], 'portada-ids' => [ 'hd-portada' ] ] as $n => $dep ) {
		wp_enqueue_style( 'hd-' . $n, get_theme_file_uri( "assets/css/$n.css" ), $dep, filemtime( get_theme_file_path( "assets/css/$n.css" ) ) );
	}
	wp_enqueue_script( 'hd-portada', get_theme_file_uri( 'assets/js/portada.js' ), [], filemtime( get_theme_file_path( 'assets/js/portada.js' ) ), [ 'in_footer' => true, 'strategy' => 'defer' ] );
}, 30 );
/* Páginas internas: CSS filtrado de la maqueta por página (pag-<slug>.css y sus estilos en línea) y un JS común (paginas.js). */
add_action( 'wp_enqueue_scripts', function () {
	if ( is_front_page() || ( ! is_page() && ! is_404() && ! is_singular( [ 'video', 'post' ] ) ) ) { return; }
	$slug = is_404() ? '404' : ( is_singular( 'video' ) ? 'video' : ( is_singular( 'post' ) ? 'articulo' : get_post_field( 'post_name', get_queried_object_id() ) ) );
	if ( ! $slug || ! file_exists( get_theme_file_path( "assets/css/pag-$slug.css" ) ) ) { return; }
	wp_enqueue_style( "hd-pag-$slug", get_theme_file_uri( "assets/css/pag-$slug.css" ), [ 'hd-tb-pie' ], filemtime( get_theme_file_path( "assets/css/pag-$slug.css" ) ) );
	if ( file_exists( get_theme_file_path( "assets/css/pag-$slug-ids.css" ) ) ) {
		wp_enqueue_style( "hd-pag-$slug-ids", get_theme_file_uri( "assets/css/pag-$slug-ids.css" ), [ "hd-pag-$slug" ], filemtime( get_theme_file_path( "assets/css/pag-$slug-ids.css" ) ) );
	}
	wp_enqueue_script( 'hd-paginas', get_theme_file_uri( 'assets/js/paginas.js' ), [], filemtime( get_theme_file_path( 'assets/js/paginas.js' ) ), [ 'in_footer' => true, 'strategy' => 'defer' ] );
}, 30 );
/* data-page como en la maqueta (html[data-page="x"] en su CSS). Temporada de humo es la página «mercado» de la maqueta. */
add_filter( 'language_attributes', function ( $o ) {
	if ( is_front_page() ) { return $o . ' data-page="index"'; }
	if ( is_404() ) { return $o . ' data-page="404"'; }
	if ( is_singular( 'video' ) ) { return $o . ' data-page="video"'; }
	if ( is_singular( 'post' ) ) { return $o . ' data-page="articulo"'; }
	if ( is_page() && file_exists( get_theme_file_path( 'assets/css/pag-' . get_post_field( 'post_name', get_queried_object_id() ) . '.css' ) ) ) {
		$slug = get_post_field( 'post_name', get_queried_object_id() );
		return $o . ' data-page="' . esc_attr( 'temporada-de-humo' === $slug ? 'mercado' : $slug ) . '"';
	}
	return $o;
} );

/**
 * Portada: la foto del primer destacado es la imagen principal de la página (LCP). Los widgets atómicos de imagen
 * no exponen loading, fetchpriority ni un alt distinto del de la biblioteca (vacío para este adjunto, por su uso
 * decorativo en el megamenú). Se corrige en el HTML final, solo en la portada y solo en la primera .ho__img.
 */
add_action( 'template_redirect', function () {
	if ( ! is_front_page() ) {
		return;
	}
	ob_start( function ( $html ) {
		return preg_replace_callback( '/<img\b[^>]*\bho__img\b[^>]*>/', function ( $m ) {
			$t = $m[0];
			$t = str_replace( 'loading="lazy"', 'loading="eager" fetchpriority="high"', $t );
			if ( false !== strpos( $t, 'alt=""' ) ) {
				$t = str_replace( 'alt=""', 'alt="Juan Salvador Bárcena, de camiseta negra y gafas, pensativo con la mano en la barbilla, sentado ante el micrófono de Habla Deportes"', $t );
			}
			return $t;
		}, $html, 1 );
	} );
} );

/**
 * Título y descripción de cada página, tomados de la maqueta (hd-child/data/seo.json). Si se instala Yoast, este
 * bloque se retira y se usan sus campos.
 */
function hd_seo_pagina() {
	static $d = null;
	if ( null === $d ) {
		$d = json_decode( (string) file_get_contents( get_stylesheet_directory() . '/data/seo.json' ), true ) ?: [];
	}
	if ( is_404() ) {
		return [ 't' => 'Página no encontrada · Habla Deportes', 'd' => '' ];
	}
	if ( ! is_page() ) {
		return null;
	}
	$k = is_front_page() ? 'inicio' : get_post_field( 'post_name', get_queried_object_id() );
	return $d[ $k ] ?? null;
}
add_filter( 'pre_get_document_title', function ( $t ) {
	$s = hd_seo_pagina();
	return $s ? $s['t'] : $t;
} );
add_action( 'wp_head', function () {
	$s = hd_seo_pagina();
	if ( $s && $s['d'] ) {
		echo '<meta name="description" content="' . esc_attr( $s['d'] ) . '">' . "\n";
	}
}, 1 );

/** Enlace «Saltar al contenido» (la maqueta lo tiene; la cabecera de Theme Builder no) y foco programático en main. */
add_action( 'wp_body_open', function () {
	echo '<a class="hd-skip" href="#content">Saltar al contenido</a>';
} );
add_action( 'wp_head', function () {
	echo '<style>.hd-skip{position:absolute;left:-9999px;top:0;z-index:100000;padding:12px 16px;background:#fff;color:#0b2540;font:500 16px/1.2 Inter,sans-serif}.hd-skip:focus{left:8px;top:8px}</style>' . "\n";
}, 2 );

/** Primera imagen de las páginas de artículo y de En vivo: carga prioritaria (el widget de imagen no lo expone). */
add_action( 'template_redirect', function () {
	if ( is_admin() || wp_doing_ajax() ) {
		return;
	}
	$clase = is_page( 'articulo' ) ? 'ar-ph__img' : ( is_page( 'en-vivo' ) ? 'media__img' : '' );
	ob_start( function ( $html ) use ( $clase ) {
		$html = preg_replace( '/<main\b(?![^>]*tabindex)/', '<main tabindex="-1"', $html, 1 );
		if ( $clase ) {
			$html = preg_replace_callback( '/<img\b[^>]*\b' . $clase . '\b[^>]*>/', function ( $m ) {
				return str_replace( 'loading="lazy"', 'loading="eager" fetchpriority="high"', $m[0] );
			}, $html, 1 );
		}
		return $html;
	} );
}, 20 );

require_once __DIR__ . '/inc/dinamico.php';

/** Las plantillas «single» del Theme Builder (noticia, video, 404) no traen <main>: se añade, con el id del enlace «Saltar al contenido». */
add_action( 'elementor/theme/before_do_single', function () { echo '<main id="content" class="site-main" tabindex="-1">'; } );
add_action( 'elementor/theme/after_do_single', function () { echo '</main>'; } );
require_once __DIR__ . '/inc/formularios.php';
require_once __DIR__ . '/inc/seo.php';
