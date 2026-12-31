# Método reproducible: estéreo SBS 2.5D en Android y visor Shinecon

Para integrar una variante en código, consulta [creación de APK y estéreo](creacion-apk-y-estereo.md) y [reparación de shaders](reparacion-shaders.md). La referencia GLSL no sustituye el presentador del juego.

Fecha de consolidación: 2026-12-11. Dispositivo de referencia: HONOR Magic V2, panel interior y visor Shinecon de segunda generación. Esta guía reúne tres implementaciones distintas: DOOM Mobile basado en DOOM (2016), DOOM Eternal Android y Resident Evil 7 Recompiled. Los perfiles son históricos de sus propias builds; no los copies entre juegos.

## Resultado que sí describe el trabajo

Los tres prototipos observados empaquetan dos vistas SBS y derivan disparidad desde profundidad en un compositor final. Son técnicas estereoscópicas 2.5D: reproyectan el color de una cámara según el depth buffer. No renderizan el mundo desde dos cámaras independientes. No reconstruyen superficies ocultas, no proporcionan paralaje posicional 6DoF y pueden dejar huecos o bordes en disoclusiones.

El usuario confirmó que consiguió fusionar la imagen y describió la experiencia final de RE7 como 3D, VR e inmersiva. Esa valoración perceptual se registra como reporte del usuario. Los logs prueban que el compositor produjo pares SBS; no pueden probar por sí solos que la persona fusione las dos mitades ni medir comodidad visual. Mantén separadas estas afirmaciones.

La adaptación de aspecto y el SBS son trabajos diferentes. Un viewport que llena el panel no crea profundidad. Una captura plana con dos mitades es la salida esperada del teléfono y no permite evaluar la fusión binocular; la comprobación final requiere el visor.

## Matriz de implementaciones

| Juego y build | Punto de integración | Método | Estado y límites |
|---|---|---|---|
| DOOM Mobile 0.5.8, derivado de DOOM (2016) | Ruta SGSR2 B1 al componer la salida final Vulkan | Depth real transportado por alpha del recurso motion/depth; reproyección por ojo; historial temporal remapeado a coordenadas locales de cada ojo | El usuario confirmó fusión con v11: baseline/tope 60/60 px, foco 60, corrección de lente 25%, inset 3% y apertura 100%. v12 80/80 quedó activo en runtime; la referencia previa no conserva una confirmación física independiente de v12. Consulta el caso detallado antes de actualizar ese estado. |
| DOOM Eternal Android, base upstream a0ddd9f | Asociación de depth/color en el registro de render targets NVN y compute shader en el presenter Vulkan | Selecciona depth del mismo color cuando es posible, o el candidato de aspecto más próximo; calcula disparity y escribe el frame SBS en el present final | El usuario reportó fusión y mayor relieve. El checkout de implementación observado era una rama local con cambios sin commit; Package Manager mostró variantes SBS/3D/3D MAX instaladas, pero en esta revisión no se recuperó un log que ate la última observación perceptual a un package/profile específico. Los perfiles compilados no son universales. |
| Resident Evil 7 Recompiled, base b822ba4 | Pixel shader D3D11 en el compositor de Present final | Conserva el color monocular de ancho completo, muestrea depth capturado y reproyecta las dos mitades SBS | Log del proceso confirma compositor activo: salida 1920×1080, depth 1280×720, baseline 38 px, foco 60, cap 23 px, alignment -2 px, sharpness 0.35 y modo de fuente mono. El usuario reportó después un resultado VR inmersivo. Lecturas de gameplay de ese log estuvieron aproximadamente entre 28 y 35 FPS; no son una garantía actual ni una media certificada. Los cambios de código eran locales y no estaban publicados en el checkout upstream. |

### Valores históricos: qué significan

- **Baseline y cap** se expresan en píxeles de disparity del compositor, no en FPS ni milímetros de separación pupilar.
- **Focus/convergence** usa unidades de profundidad propias de esa implementación. Un valor 60 en un juego no equivale a 60 en otro.
- **Alignment** desplaza la distribución horizontal de las vistas para ajuste óptico fino. En el control de RE7, valores negativos separan las vistas hacia fuera; el rango de UI es -8 a +8 px y el punto guardado/default observado era -2 px. La dirección física de la perilla depende de la orientación del teléfono en el visor; calibra con una imagen de prueba y cambia en pasos de 1 px.
- **Aperture/mask** determina cuánto negro se ve en las esquinas. No cambia la profundidad, la convergencia ni el centro óptico.
- **IPD físico** de la persona y posición del teléfono/lentes son variables ópticas aparte. No infieras una medida anatómica a partir de un slider.
- No persigas el mayor número. La meta funcional es fusionar las imágenes sin duplicación molesta. Aumentar disparity cuando ya se ven dos imágenes separadas suele empeorar la fusión.

## Modelo común de reproyección

Con depth linealizado y válido, las implementaciones usan una variante de:

~~~text
inverseDepth = min(1 / max(linearDepth, epsilon), upperBound)
disparity = clamp((inverseDepth - 1 / focus) * baselinePx,
                  -maxDisparityPx, +maxDisparityPx)
leftSampleU  = eyeLocalU - disparity / eyeWidth
rightSampleU = eyeLocalU + disparity / eyeWidth
~~~

El shader concreto puede invertir signos u orden de ojos; confirma el código y la convención del visor antes de cambiarlo. Nunca asumas si el depth es normal-Z o reverse-Z. Comprueba near/far, clear value y valores inválidos en escenas reales.

La fórmula no basta. El color y el depth deben describir la misma cámara, región de viewport y frame. En SBS cada mitad debe muestrear su UV local y mantenerse dentro de su propia región. Si la ruta temporal usa TAA, motion vectors o history, vuelve a mapear history por ojo o demuestra que el compositor no lee píxeles del ojo opuesto. Una historia cruzada produce ghosting y la percepción de dos imágenes que no se unen.

## Flujo de reproducción para otra IA

### 1. Identifica el resultado y fija el baseline

1. Lee AGENTS.md, la skill y el caso del juego. Identifica port, commit, APK, package ID, firma, ABI, renderer y pantalla activa. La misma marca del juego no garantiza la misma arquitectura.
2. Ejecuta adb devices -l; vuelve a resolver el serial y el display en cada sesión. Anota postura desplegada, orientación, dimensiones reales de la superficie, relación de aspecto y escena.
3. Conserva APK original, saves, preferencias y datos. Usa un clon si la firma o la experimentación puede afectar la instalación normal. No limpies datos para que un parche funcione.
4. Guarda una captura local de la misma escena y el log del proceso. En teléfonos con varios displays, identifica el display activo con SurfaceFlinger y captura ese ID explícitamente.
5. Antes de estereoscopía, confirma que la versión 2D carga menú y gameplay correctamente. Registra FPS de juego, escala interna y frametime sin mezclarlo con refresco del panel.

### 2. Encuentra el depth que llega al compositor

1. Traza el frame desde el attachment depth del pase de juego hasta el presenter final. Revisa formato, sample count, resolución, layout/estado, aspecto, recorte y frame sequence.
2. Prioriza una asociación exacta del depth con la imagen de color presentada. Si el port tiene varias imágenes por frame, registra por qué el candidato elegido corresponde a la escena. No uses un depth de un frame anterior sin sincronización medida.
3. Valida normal-Z frente a reverse-Z y lineariza con near/far reales del juego. Comprueba clear-depth, cielo, transparencia, HUD y formatos no sampleables.
4. Si el depth no existe, no se puede muestrear o no corresponde al color, conserva salida 2D y loguea el fallback. No fabriques depth ni dejes un framebuffer sin inicializar.
5. Inspecciona la ruta de composición. En DOOM Mobile la ruta B1 conserva el depth necesario; la ruta replay observada no lo entregaba. Esa decisión es específica de esa revisión.

### 3. Forma SBS en el punto final apropiado

1. Dibuja la salida completa con mitad izquierda y mitad derecha de ancho conocido. Verifica la paridad del ancho y los bordes para no crear una costura inesperada.
2. Aplica disparity con signos opuestos por ojo y UV locales; no muestres la misma imagen duplicada esperando que aparezca relieve.
3. Deja HUD, menú y textos en una profundidad estable o 2D cuando el port los componga separadamente. Define qué pantallas no reciben reproyección.
4. Administra layout transitions, barriers, ownership de queue y recursos por frame conforme a Vulkan/D3D11. Evita esperas globales en el camino de Present y conserva un fallback mono. Si el compositor corre después de TAA, revisa history; si corre antes, prueba ghosting temporal.
5. Crea los recursos de salida con formatos/sample counts que el dispositivo soporte y destrúyelos al cambiar swapchain. Nunca mantengas referencias a imágenes liberadas por resize/orientation.
6. Añade logs con nombre del perfil, dimensiones de color/depth/output, depth convention, baseline, focus, cap y fallback. Limita logs por frame para no afectar al juego.

### 4. Calibra en este orden, una variable por iteración

1. **Layout y eye order:** usa una imagen estática con dos marcadores, confirma qué mitad llega a cada lente y que no estén intercambiadas.
2. **Signo:** usa un objeto cercano y otro lejano. Si ambos parecen cruzados o la profundidad va hacia dentro, revisa el signo de disparity antes de subirla.
3. **Depth y focus:** valida que objetos a distinta distancia produzcan disparidad distinta y que el plano de convergencia resulte razonable.
4. **Baseline/cap:** parte del último perfil fusionado de esa misma build. Sube o baja un paso pequeño; no cambies focus, alignment, máscara ni driver en el mismo intento.
5. **Alignment óptico:** ajusta el pequeño desplazamiento de la vista con el visor puesto. Para el slider RE7, prueba -1 o +1 px a la vez dentro de -8..+8; negativo significa separar hacia fuera en esa build. No iguala ni sustituye la perilla Shinecon.
6. **Mask/aperture:** solo después de conseguir fusión, reduce esquinas negras sin tocar baseline ni centers. Una máscara más abierta puede revelar bordes de reproyección.
7. **Nitidez:** añade sharpening suave al final y comprueba halos, aliasing y estabilidad. No uses sharpen para tapar desalineación o ghosting.

Si el usuario ve dos imágenes independientes, comprueba en este orden: package/perfil activo, eye order, signo, corte 50/50, asociación color-depth, viewport/UV, TAA history, alineación de lente y magnitud. No subas disparidad a ciegas. Si el centro se alinea pero las esquinas se duplican, revisa distorsión de lente y bordes de reproyección antes de tocar el centro.

### 5. Construye e instala sin perder el estado

1. Compila shader y valida el bytecode correspondiente a la API/versión objetivo. Confirma ABI ARM64, configuración Release/Debug, package ID y firma del clon.
2. Conserva el original y actualiza solo el clon con su misma firma. Archiva saves, preferencias y configuración estereoscópica antes de una iteración que pueda sobrescribirlos.
3. No borres datos, no sustituyas archivos del juego y no agregues APKs, assets, drivers o saves al repositorio documental.
4. Tras instalar, comprueba package/version/firma y reinicia desde frío. Si el proceso cae o la imagen queda negra, toma logcat/tombstone y conserva la salida antes de reinstalar o cambiar driver.

### 6. Verifica por separado render y percepción

**Prueba técnica**
- Log del mismo PID confirma que el compositor SBS está activo, dimensiones correctas y depth válido.
- Captura del display correcto muestra dos regiones SBS distintas, no una copia duplicada ni una mitad negra.
- Menú, transición a gameplay y dos escenas jugables sobreviven sin crash, flicker ni cambio accidental de eye order.
- FPS real y frametime se miden en una ventana estable; refresco del panel y cuadros generados van en campos separados.
- Controles táctiles se comprueban aparte. Un parche de render no prueba que el mapeo de entrada funcione.

**Prueba del visor**
- La persona prueba el visor físicamente y confirma si fusiona, cuál plano parece enfocado, si los bordes se duplican y si el ajuste de la perilla aún tiene recorrido.
- Registra literalmente el resultado como reporte del usuario, con escena y perfil. Sin eye tracker, target de calibración medido o medición óptica, no afirmes IPD exacto, comodidad clínica ni fusión instrumental.
- Si la persona debe alejar el teléfono para fusionar, no declares terminada la calibración. Ajusta solo el offset óptico pequeño y vuelve a la distancia de uso normal.

### 7. Rollback y registro

Guarda un perfil conocido que fusionó, el hash/version del APK local, commit base, diff de código, valores del compositor, log redactado y resultado físico. Para rollback, desactiva SBS o reinstala la última variante fusionada del clon, conservando saves. No reemplaces un resultado fusionado con un perfil “más fuerte” sin mantener la vuelta atrás.

El reporte debe separar configuración guardada, variante instalada, proceso/renderer iniciados, compositor confirmado por log, escena de gameplay, captura SBS, FPS/frametime medidos, fusión informada por la persona y estabilidad aún sin medir.

## Casos técnicos

- [DOOM Mobile / DOOM (2016): SBS desde SGSR2 y perfiles v11/v12](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/skills/android-foldable-game-media/references/doom-2016-sbs-stereo-magic-v2.md)
- [DOOM Eternal: viewport del panel y prototipo SBS 2.5D](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/docs/doom-eternal-magic-v2.md)
- [Resident Evil 7 Recompiled: depth SBS y ajuste fino Shinecon](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/skills/android-foldable-game-media/references/re7-stereo-vr-shinecon-magic-v2.md)
- [Informe consolidado de casos y evidencia](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/skills/android-foldable-game-media/references/case-study.md)
- [Plantilla de captura de un ensayo SBS](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/templates/stereo-evidence.yaml)

Los parches locales de DOOM Eternal y RE7 no forman parte de este paquete de documentación ni del upstream mencionado; revisa la procedencia y las licencias antes de intentar reconstruirlos. El repositorio de la skill no distribuye código derivado, APK, runtime de juego, bibliotecas, assets, partidas ni capturas protegidas.
