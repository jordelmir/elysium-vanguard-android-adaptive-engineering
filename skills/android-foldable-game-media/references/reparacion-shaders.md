# Reparación reproducible de shaders y defectos gráficos

La fuente del shader, el bytecode que consume el renderer y el estado de la pipeline deben corresponder a la misma build. Una imagen negra o una línea blanca no identifica por sí sola un shader defectuoso. Usa una copia de prueba y conserva el original.

Los [parches de referencia](../patches/README.md) conservan cambios de fuente e includes seleccionados. Revisa el manifiesto y las instrucciones de regeneración de cada port. En la skill portátil, las herramientas de `tools/` están en `scripts/`.

## Localizar la causa

1. Fija escena, cámara, save, resolución, backend, GPU, versión y driver activo. Compara la versión normal con SBS en el mismo punto. Comprueba si el defecto existe antes del compositor.
2. Captura localmente una secuencia y logs del PID. Distingue errores de geometría, material, iluminación, presentación y pérdida de proceso. La actividad viva con audio y cuadro fijo requiere revisar presentación y progreso del render.
3. En el código sigue el draw o dispatch afectado: variante del shader, entradas y formatos de vértice, índices, skinning, matrices, descriptores, tamaño y alineación de buffers, samplers, estados de profundidad, culling y clipping. Para Vulkan revisa layout, barreras, ownership y vida útil de recursos por frame. No cambies robustez para ocultar lecturas fuera de rango.
4. Comprueba formato y espacio de color, alpha, mipmaps y carga de texturas. Para defectos temporales revisa TAA, vectores de movimiento, historial por ojo y recreación del swapchain. Compara el cuadro antes y después del postproceso.
5. Cambia una causa a la vez. Si el driver cambia, confirma la biblioteca y dispositivo Vulkan del mismo proceso. El nombre elegido en la UI no prueba que se cargó.

## Fuente y bytecode

Localiza la ruta que carga el shader: archivo externo, caché o array incluido en C/C++. Recompila todas las variantes usadas (por ejemplo, normal y HDR), con las mismas macros, etapa, optimización y versión objetivo que la build. No sustituyas un módulo SPIR-V sin mantener su interfaz de bindings, push constants y formatos.

Para una fuente propia, la herramienta de referencia genera un módulo validado:

~~~sh
python3 tools/compile_shader.py examples/stereo/reproject.frag \
  --stage frag --target vulkan1.1 --output /ruta/local/reproject.spv
~~~

Requiere `glslangValidator` y `spirv-val`. Usa el target del proyecto, no el valor del ejemplo por defecto. Si el motor incluye arrays `.spv.inc`, genera esos arrays con el generador de la build después de validar y antes de compilar la biblioteca. Comprueba qué variante incluye cada unidad y el hash del artefacto final. No basta con editar el `.frag` si la biblioteca sigue usando el array anterior.

## Casos y comparación

- DOOM Mobile: el árbol local de trabajo observado modifica `sgsr2_convert` y `sgsr2_upscale`; el helper de build regenera también `sgsr2_upscale_hdr.frag.spv.inc` antes de construir `libdm.so`. Esto describe ese checkout local, no una reparación universal de shaders.
- Halo 4: el checkout local contiene cambios sin confirmar en el presentador XNative, shader HDR, traducción y caché. El prototipo SBS separado duplica el color; no acredita profundidad ni que el planeta u otro objeto ausente esté reparado. Compara primero la build normal y la SBS con el mismo checkpoint y carga de caché. No atribuyas geometría ausente a la caché sin evidencia del draw.
- RE7 y RE2: inspecciona el paso DXVK/Vulkan y el depth realmente usado. Si la escena normal es correcta y SBS falla, revisa selección de depth, UV y composición antes de modificar el shader del juego. El caso RE2 local tiene un piloto de reproyección; falta validación física por escena.

Verifica el mismo punto y otra escena con materiales y animación distintos. Comprueba menú, cinemática, gameplay, HUD, tacto y tiempo de cuadro. Una caché nueva puede aumentar el tiempo inicial de compilación; no borres todas las cachés ni las partidas para diagnosticar. Si hay que invalidar caché, identifica la ruta específica, respáldala y compara arranque frío y caliente. Conserva la build anterior y documenta qué quedó sin comprobar.

Registra commit, diff, variantes, comandos, resultado de compilación, estado runtime y reporte físico por separado. Una validación SPIR-V comprueba estructura del módulo, no calidad visual ni compatibilidad del driver. Consulta también el [diagnóstico gráfico](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/docs/diagnostico-de-errores-graficos.md) y la [guía de creación de APK y estéreo](creacion-apk-y-estereo.md).

## Captura local de evidencia

`tools/capture_render_state.py --serial SERIAL --package PAQUETE --output /ruta/local/nueva` recoge estado de ventana, display y logcat del PID existente. Si conoces el ID de SurfaceFlinger correcto, añade `--display-id ID` para una captura. Los archivos pueden contener datos privados: revísalos antes de compartir. El script no inicia ni modifica la app y no determina automáticamente si un shader está reparado. Captura cada variante en un directorio nuevo, en la misma escena.
