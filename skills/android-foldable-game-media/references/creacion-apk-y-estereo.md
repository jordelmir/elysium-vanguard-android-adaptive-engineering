# Crear APK adaptada y salida estereoscópica

Esta guía conecta el diagnóstico con la modificación del proyecto. El código de referencia de este repo es independiente del motor: integrarlo exige localizar el presentador, los recursos de escena y el ciclo de vida de la build concreta. No contiene un motor VR universal ni una APK lista para todos los juegos.

Para los cambios locales disponibles, empieza por los [parches y manifiestos](../patches/README.md). En la skill portátil, los comandos de `tools/` de esta guía están en `scripts/`; los ejemplos están en `examples/`.

## Elegir la arquitectura

| Ruta | Implementación | Límite |
|---|---|---|
| SBS duplicado | Dibujar el mismo color en dos regiones | Pantalla virtual plana; no genera paralaje de escena |
| Reproyección 2.5D | Color y profundidad del mismo frame, desplazamiento por ojo | No recupera superficies ocultas; puede producir huecos y artefactos |
| Estéreo nativo | Dos vistas/proyecciones y render por ojo en el motor | Requiere acceso a cámaras, culling, HUD y recursos por ojo |
| VR con seguimiento | Estéreo nativo y poses temporizadas del sistema XR | Requiere runtime, calibración y hardware compatibles; 6DoF exige posición válida |

SBS describe la disposición de salida. La foto de dos regiones no demuestra fusión óptica ni seguimiento. La reproyección no equivale a dos cámaras. Para 3DoF se necesita orientación temporizada; para 6DoF también posición rastreada y una cámara capaz de consumirla.

## Flujo de una build

1. Identifica upstream, commit, licencia, ABI, renderer, toolchain y ubicación del último present. Conserva la app y los datos originales. Usa un ID de aplicación distinto para el clon y una firma local estable para sus actualizaciones.
2. Obtén primero una build 2D funcional. Localiza color, depth, formatos, viewport, orientación, convención Z y frame. No uses profundidad de otra cámara o frame sin demostrar la asociación.
3. Para un port con acceso al motor, implementa dos cámaras con separación configurada en unidades del mundo y proyecciones calibradas. Para un presenter con color y depth, integra una reproyección como la referencia de `examples/stereo/`. Si falta depth válido, elige explícitamente fallback mono o SBS plano y regístralo.
4. Compila el shader para la API real. Integra la creación de pipeline, descriptores, sincronización y liberación por swapchain en el motor. La referencia no crea un dispositivo Vulkan ni intercepta Present.
5. Ajusta viewport y entrada juntos. Decide entre Fit (cuadro completo y bandas), Cover (recorte) y Stretch (deformación). Para llenar sin recorte ni deformación, el motor debe producir un campo de visión compatible con la proporción de destino. No inventes contenido fuera del cuadro.
6. Construye la variante Android desde su proyecto. El script `tools/build_android_variant.py` invoca el wrapper Gradle indicado y registra el artefacto existente al terminar. Configura el ID y la firma en el proyecto antes de ejecutarlo; el script no modifica el manifiesto ni firma por su cuenta.
7. Verifica instalación paralela, arranque, menú, gameplay, otra escena, entrada y retorno al perfil anterior. No borres datos para resolver conflictos de firma. Guarda el hash local y el commit base; mantén claves, APK, datos y logs privados fuera de Git.

Ejemplo de construcción desde un checkout autorizado del port:

~~~sh
python3 tools/build_android_variant.py --project /ruta/al/port/android \
  --task :app:assembleDebug --apk app/build/outputs/apk/debug/app-debug.apk \
  --receipt /ruta/local/build-receipt.json
~~~

El recibo contiene tamaño y SHA-256; no prueba que Android lo haya instalado ni que el compositor funcione. La tarea y ruta de salida dependen del proyecto. El wrapper debe existir en el proyecto. Revisa el diff antes de construir.

## Integración de la referencia

El fragment shader de referencia recibe color y depth normalizados de la misma cámara, y parámetros explícitos de convergencia y límite de disparidad. El host debe verificar formato, layout y sincronización; activar `depth_valid` solo si esa asociación se confirmó. Usa la salida en una superficie de ancho par con dos regiones iguales. El shader no aplica distorsión de lentes ni head tracking. Si depth no es válido muestra color plano en ambas mitades. Los bordes se limitan al cuadro fuente; esto no reconstruye oclusiones.

Compilación independiente con herramientas Vulkan disponibles:

~~~sh
glslangValidator -V --target-env vulkan1.1 -S frag examples/stereo/reproject.frag -o /ruta/local/reproject.spv
spirv-val --target-env vulkan1.1 /ruta/local/reproject.spv
~~~

El host debe suministrar UV de 0 a 1 sobre toda la salida y un viewport de tamaño exacto. El shader usa coordenadas de cada ojo; comprueba la orientación vertical y el espacio de color con el presentador real. Si el motor usa reverse-Z, configura el indicador y valida near/far y cielo. La disparidad de esta referencia usa diferencia de depth crudo normalizado, no metros.

## Calibración y aceptación

Confirma orden de ojos con marcadores, valida profundidad y signo con objetos cercanos/lejanos, y después ajusta foco, disparidad, alineación y máscara por separado. Registra los cambios y conserva el último perfil que la persona pudo fusionar. La pantalla del teléfono debe mostrar SBS; la fusión solo se confirma con el visor puesto a distancia normal. Detén la prueba si causa molestia. Registra por separado FPS del juego, refresco y cuadros interpolados. Usa [el registro SBS](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/templates/stereo-evidence.yaml) y el [método Shinecon](vr-sbs-shinecon-reproducible-method.md).
