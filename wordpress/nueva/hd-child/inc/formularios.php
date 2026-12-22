<?php
/**
 * Formularios de Contacto y En vivo: validan en el servidor, guardan el mensaje en WordPress (menú «Mensajes»)
 * y avisan por correo a la dirección de administración (filtro `hd_correo_mensajes` para cambiarla).
 * Protección: nonce, campo trampa y límite de envíos por visitante. Y la búsqueda de la página Buscar.
 */

add_action( 'init', function () {
	register_post_type( 'hd_mensaje', [
		'labels'       => [ 'name' => 'Mensajes', 'singular_name' => 'Mensaje', 'all_items' => 'Todos los mensajes' ],
		'public'       => false,
		'show_ui'      => true,
		'menu_icon'    => 'dashicons-email',
		'supports'     => [ 'title', 'editor' ],
		'capabilities' => [ 'create_posts' => 'do_not_allow' ],
		'map_meta_cap' => true,
		// Solo quien administra el sitio ve datos personales.
		'capability_type' => 'hd_mensaje',
	] );
} );
add_filter( 'user_has_cap', function ( $caps ) {
	if ( ! empty( $caps['manage_options'] ) ) {
		foreach ( [ 'edit_hd_mensajes', 'edit_others_hd_mensajes', 'edit_published_hd_mensajes', 'edit_private_hd_mensajes', 'read_private_hd_mensajes', 'delete_hd_mensajes', 'delete_others_hd_mensajes', 'delete_published_hd_mensajes', 'delete_private_hd_mensajes', 'publish_hd_mensajes' ] as $c ) {
			$caps[ $c ] = true;
		}
	}
	return $caps;
} );

/** Devuelve true si guardó; si no, el texto del error. */
function hd_guardar_mensaje( array $in ) {
	$in = wp_unslash( $in );
	$v  = fn( $k ) => isset( $in[ $k ] ) && is_string( $in[ $k ] ) ? trim( $in[ $k ] ) : '';
	if ( ! wp_verify_nonce( $v( 'hd_nonce' ), 'hd_mensaje' ) ) { return 'La página caducó. Vuelve a cargarla e inténtalo de nuevo.'; }
	if ( '' !== $v( 'web' ) ) { return true; } // campo trampa: se descarta sin avisar al robot
	$origen  = 'vivo' === $v( 'origen' ) ? 'vivo' : 'contacto';
	$nombre  = mb_substr( sanitize_text_field( $v( 'nombre' ) ), 0, 120 );
	$correo  = sanitize_email( $v( 'correo' ) );
	$mensaje = mb_substr( sanitize_textarea_field( $v( 'mensaje' ) ), 0, 4000 );
	$tipo    = in_array( $v( 'tipo' ), [ 'Pregunta', 'Opinión', 'Saludo' ], true ) ? $v( 'tipo' ) : '';
	if ( '' === $nombre || '' === $mensaje ) { return 'Escribe tu nombre y tu mensaje.'; }
	if ( 'contacto' === $origen && ! is_email( $correo ) ) { return 'Escribe un correo válido para poder responderte.'; }

	$clave = 'hd_env_' . md5( ( $_SERVER['REMOTE_ADDR'] ?? '' ) . wp_salt() );
	$n     = (int) get_transient( $clave );
	if ( $n >= 5 ) { return 'Recibimos varios mensajes seguidos. Inténtalo en unos minutos.'; }

	$titulo = ( 'vivo' === $origen ? 'En vivo' . ( $tipo ? ", $tipo" : '' ) : 'Contacto' ) . ": $nombre";
	$cuerpo = $mensaje . ( $correo ? "\n\nCorreo: $correo" : '' );
	$id     = wp_insert_post( [ 'post_type' => 'hd_mensaje', 'post_status' => 'private', 'post_title' => $titulo, 'post_content' => $cuerpo ] );
	if ( ! $id || is_wp_error( $id ) ) { return 'No pudimos guardar el mensaje. Inténtalo de nuevo.'; }
	set_transient( $clave, $n + 1, 10 * MINUTE_IN_SECONDS );
	// El mensaje ya quedó guardado: un fallo del correo no se le muestra al visitante.
	wp_mail( apply_filters( 'hd_correo_mensajes', get_option( 'admin_email' ) ), '[Habla Deportes] ' . $titulo, $cuerpo, $correo ? [ "Reply-To: $correo" ] : [] );
	return true;
}

function hd_procesar_formulario() {
	$r    = hd_guardar_mensaje( $_POST );
	$json = false !== strpos( $_SERVER['HTTP_ACCEPT'] ?? '', 'application/json' );
	if ( $json ) { true === $r ? wp_send_json_success() : wp_send_json_error( $r, 400 ); }
	wp_safe_redirect( add_query_arg( 'envio', true === $r ? 'ok' : 'error', wp_get_referer() ?: home_url( '/contacto/' ) ) . '#hd-form' );
	exit;
}
add_action( 'admin_post_hd_mensaje', 'hd_procesar_formulario' );
add_action( 'admin_post_nopriv_hd_mensaje', 'hd_procesar_formulario' );

function hd_ocultos( $origen ) {
	return '<input type="hidden" name="action" value="hd_mensaje"><input type="hidden" name="origen" value="' . $origen . '">' . wp_nonce_field( 'hd_mensaje', 'hd_nonce', false, false )
		. '<p hidden><label>No llenar <input type="text" name="web" tabindex="-1" autocomplete="off"></label></p>';
}
function hd_campo( $id, $etiqueta, $control, $error ) {
	return '<div class="field"><label class="field__label" for="' . $id . '">' . $etiqueta . '</label>' . $control . '<p class="form-error" id="' . $id . '-error" data-error hidden>' . hd_icono( 'warning-circle' ) . '<span>' . $error . '</span></p></div>';
}
function hd_estado_envio() {
	$e   = isset( $_GET['envio'] ) ? sanitize_key( $_GET['envio'] ) : '';
	$ok  = '<p class="form-success" data-success role="status"' . ( 'ok' === $e ? '' : ' hidden' ) . '>' . hd_icono( 'check' ) . '<span>Recibimos tu mensaje. Gracias por escribir.</span></p>';
	$mal = '<p class="form-error" data-fail role="alert"' . ( 'error' === $e ? '' : ' hidden' ) . '>' . hd_icono( 'warning-circle' ) . '<span>No se pudo enviar. Revisa los campos e inténtalo de nuevo.</span></p>';
	return $ok . $mal;
}

$GLOBALS['hd_bloques'] += [
	'form-contacto' => fn() => '<form class="pg-form" id="hd-form" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '" method="post" data-validate novalidate>' . hd_ocultos( 'contacto' )
		. hd_campo( 'c-nombre', 'Nombre', '<input class="field__input" id="c-nombre" name="nombre" type="text" autocomplete="name" maxlength="120" required aria-describedby="c-nombre-error">', 'Escribe tu nombre.' )
		. hd_campo( 'c-correo', 'Correo electrónico', '<input class="field__input" id="c-correo" name="correo" type="email" autocomplete="email" required aria-describedby="c-correo-error">', 'Escribe un correo válido.' )
		. hd_campo( 'c-msg', 'Mensaje', '<textarea class="field__input pg-ta" id="c-msg" name="mensaje" rows="5" maxlength="4000" required aria-describedby="c-msg-error"></textarea>', 'Escribe tu mensaje.' )
		. '<div><button class="btn btn--primary" type="submit">Enviar mensaje</button></div>' . hd_estado_envio() . '</form>',
	'form-vivo' => function () {
		$op = '';
		foreach ( [ 'Pregunta', 'Opinión', 'Saludo' ] as $i => $t ) {
			$op .= '<label class="choice"><input type="radio" name="tipo" value="' . $t . '"' . ( $i ? '' : ' checked' ) . '><span>' . $t . '</span></label>';
		}
		return '<form class="contact-form" id="hd-form" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '" method="post" data-validate novalidate>' . hd_ocultos( 'vivo' )
			. hd_campo( 'p-nombre', 'Tu nombre y ciudad', '<input class="field__input" id="p-nombre" name="nombre" autocomplete="name" maxlength="120" required aria-describedby="p-nombre-error">', 'Escribe tu nombre y tu ciudad.' )
			. '<fieldset class="field"><legend class="field__label">Tipo de mensaje</legend><div class="choice-row">' . $op . '</div></fieldset>'
			. hd_campo( 'p-mensaje', 'Tu mensaje', '<textarea class="field__input field__input--area" id="p-mensaje" name="mensaje" rows="4" maxlength="4000" required aria-describedby="p-mensaje-error"></textarea>', 'Escribe tu mensaje antes de enviarlo.' )
			. '<button class="btn btn--primary" type="submit">Enviar al programa</button>' . hd_estado_envio() . '</form>';
	},

	/* ---------- Búsqueda (página Buscar) ---------- */
	'buscador' => fn() => '<form class="pg-search" action="' . esc_url( home_url( '/buscar/' ) ) . '" method="get" role="search" aria-label="Buscar en el sitio"><label class="visually-hidden" for="bq-q">Buscar en Habla Deportes</label><input class="pg-search__in" id="bq-q" name="q" type="search" value="' . esc_attr( hd_consulta() ) . '" placeholder="Equipo, jugador o tema" enterkeyhint="search"><button class="btn btn--secondary btn--on-dark" type="submit"><span class="btn__txt">Buscar</span>' . hd_icono( 'magnifying-glass' ) . '</button></form>',
	'resultados-cuenta' => function () {
		$q = hd_consulta();
		if ( '' === $q ) { return '<p class="pg-count">Escribe qué quieres buscar.</p>'; }
		$n = count( hd_resultados( $q ) );
		return '<p class="pg-count">' . esc_html( $n ? $n . ( 1 === $n ? ' resultado' : ' resultados' ) . " para «{$q}»" : "No encontramos nada para «{$q}». Prueba con otra palabra." ) . '</p>';
	},
	'resultados' => function () {
		$h = '';
		foreach ( hd_resultados( hd_consulta() ) as $p ) {
			$video = 'video' === $p->post_type;
			$h .= '<div role="listitem"><a class="pg-res" href="' . esc_url( get_permalink( $p ) ) . '"><span class="pg-res__tag">' . esc_html( $video ? 'Video' : hd_cat( $p ) ) . '</span><span class="pg-res__t">' . esc_html( get_the_title( $p ) ) . '</span><span class="pg-res__m">' . hd_fecha( $p ) . ( $video ? '' : ' · ' . hd_minutos( $p ) . ' min de lectura' ) . '</span></a></div>';
		}
		return '<div class="pg-ress" role="list">' . $h . '</div>';
	},
	'nada' => fn() => '',
];

function hd_consulta() { return isset( $_GET['q'] ) && is_string( $_GET['q'] ) ? mb_substr( sanitize_text_field( wp_unslash( $_GET['q'] ) ), 0, 80 ) : ''; }
function hd_resultados( $q ) {
	static $c = [];
	if ( '' === $q ) { return []; }
	return $c[ $q ] ??= get_posts( [ 'post_type' => [ 'post', 'video' ], 's' => $q, 'numberposts' => 20, 'orderby' => 'date' ] );
}

/* La búsqueda de la cabecera (/?s=) usa la misma página. */
add_action( 'template_redirect', function () {
	if ( is_search() && ! is_admin() ) {
		wp_safe_redirect( add_query_arg( 'q', rawurlencode( get_search_query( false ) ), home_url( '/buscar/' ) ) );
		exit;
	}
}, 1 );
