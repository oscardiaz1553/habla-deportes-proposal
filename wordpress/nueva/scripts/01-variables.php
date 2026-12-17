<?php
/** 01-variables.php: variables V4 del sistema de diseño Habla Deportes (tokens.css). Idempotente. */
use Elementor\Plugin;
use Elementor\Modules\Variables\Storage\Variables_Repository;
use Elementor\Modules\Variables\Services\Variables_Service;
use Elementor\Modules\Variables\Services\Batch_Operations\Batch_Processor;

$C = 'global-color-variable'; $F = 'global-font-variable'; $S = 'global-size-variable';
$VARS = [
	[ $C, 'brand-50',  '#EDF2F7' ], [ $C, 'brand-100', '#D8E3ED' ], [ $C, 'brand-300', '#9FBAD3' ],
	[ $C, 'brand-600', '#294D6E' ], [ $C, 'brand-700', '#203E5A' ], [ $C, 'brand-800', '#183148' ], [ $C, 'brand-900', '#0F2133' ],
	[ $C, 'blanco',    '#FFFFFF' ],
	[ $C, 'gris-50',  '#F4F6F8' ], [ $C, 'gris-100', '#EBEFF3' ], [ $C, 'gris-200', '#DCE2E8' ], [ $C, 'gris-400', '#8794A1' ],
	[ $C, 'gris-600', '#52606D' ], [ $C, 'gris-700', '#3B4856' ], [ $C, 'tinta', '#111C27' ],
	[ $C, 'junior-600', '#C8202F' ], [ $C, 'junior-700', '#A5192A' ],
	[ $C, 'sel-300', '#FCD116' ], [ $C, 'sel-500', '#E0B400' ],
	[ $C, 'vivo-600', '#D42318' ], [ $C, 'vivo-700', '#B81D14' ], [ $C, 'error-700', '#A8261C' ],
	[ $C, 'pk-marino', '#09233C' ], [ $C, 'pk-hondo', '#041934' ], [ $C, 'pk-azul', '#1B5A83' ], [ $C, 'pk-celeste', '#2B94CE' ],
	[ $F, 'fuente-titulos', 'Archivo' ], [ $F, 'fuente-texto', 'Inter' ],
	[ $S, 'contenedor', '1280px' ], [ $S, 'radio-card', '24px' ], [ $S, 'radio-media', '16px' ],
	[ $S, 'seccion-y', '64px' ], [ $S, 'seccion-y-movil', '48px' ],
];
$svc = new Variables_Service( new Variables_Repository( Plugin::$instance->kits_manager->get_active_kit() ), new Batch_Processor() );
$lista = $svc->get_variables_list(); $data = $lista['data'] ?? $lista; $hay = [];
foreach ( $data as $v ) { if ( is_array( $v ) && isset( $v['label'] ) ) { $hay[ $v['label'] ] = $v; } }
$ok = $sal = $fail = 0;
foreach ( $VARS as [ $t, $l, $v ] ) {
	if ( isset( $hay[ $l ] ) ) { $sal++; continue; }
	try { $svc->create( [ 'type' => $t, 'label' => $l, 'value' => $v ] ); $ok++; }
	catch ( \Throwable $e ) { printf( "ERROR %s %s -> %s\n", $l, $v, $e->getMessage() ); $fail++; }
}
echo "creadas: $ok · ya existían: $sal · fallidas: $fail\n";
Plugin::$instance->files_manager->clear_cache();
