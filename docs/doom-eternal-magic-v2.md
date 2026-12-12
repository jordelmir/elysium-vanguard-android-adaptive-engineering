# DOOM Eternal en HONOR Magic V2: aspecto nativo de la pantalla interior

## Resumen

Este caso registra cómo adaptar el gameplay de un clon de DOOM Eternal al panel interior desplegado del HONOR Magic V2 sin resolver las franjas con un recorte tipo `Cover` o un `Stretch` arbitrario. El método usa una capacidad que ya existe en el renderer del port: aceptar una relación de aspecto explícita mediante `DM_ETERNAL_ASPECT`. El cambio de esta prueba de aspecto fue exponer un perfil para el Magic V2 en la interfaz Android del clon; no se modificó la biblioteca nativa del juego. El prototipo SBS experimental, descrito en una sección separada más abajo, sí toca presenter y shaders nativos.

**Resultado observado:** el usuario confirmó que se había logrado y una captura local de gameplay midió `2344×2156`, con imagen del juego y HUD hasta los bordes y sin bandas negras visibles. Esa captura no se publica porque contiene imagen protegida del juego. El índice de la opción guardada no se leyó después del arranque; por tanto, se confirma el gameplay completo en el clon, pero la captura no aísla por sí sola qué preferencia produjo el encuadre. No se guardó una comparación calibrada de FOV entre cámaras ni se verificó la respuesta de cada control físico.

## Pregunta y alcance

¿Cómo adaptar el viewport de este port a la pantalla interior casi cuadrada del Magic V2 cuando `Auto` conserva una salida mínima 4:3?

El alcance fue únicamente el panel interior desplegado en horizontal. Se preparó e instaló un clon separado, `org.doometernal.port.magicv2`, junto al original `org.doometernal.port`. No se sustituyó ni desinstaló el original, no se modificó la resolución global de Android y no se incluyeron APK, bibliotecas, archivos del juego, saves ni capturas en Git.

## Plataforma y fuentes

| Dato | Observación de esta sesión |
|---|---|
| Dispositivo | HONOR Magic V2, modelo `VER-N49` |
| Android | 16 |
| Postura | Panel interior desplegado; app en horizontal |
| Superficie de captura | `2344×2156` píxeles; el tamaño físico informado por Android fue `2156×2344` en orientación vertical |
| App original | `org.doometernal.port`, port DOOM Eternal v0.1.1 |
| Clon de prueba | `org.doometernal.port.magicv2`, versión v0.1.1, firma de depuración distinta |
| Fuente del port | [`Desm0nt/doom-eternal-port`](https://github.com/Desm0nt/doom-eternal-port), checkout observado en `a0ddd9f` |
| Punto de extensión | `dm/android/app/src/main/java/com/xiaoboluo/d2r/EternalGear.java` |
| Configuración nativa | `dm/host/hle_etr_wide.c`, variable `DM_ETERNAL_ASPECT` |

La ruta pública al parser se puede inspeccionar en [`hle_etr_wide.c`](https://github.com/Desm0nt/doom-eternal-port/blob/a0ddd9f/dm/host/hle_etr_wide.c). En esa revisión acepta `auto`, `16:9`, `4:3`, `a:b` y un ancho fijo. El motor renderiza a altura base 720; el modo `auto` es Hor+ según el tamaño que recibe, y el tamaño de render se crea al iniciar, por lo que el cambio requiere un arranque en frío.

## Diagnóstico por capas

1. La actividad Android y la superficie cubrían el display interior; `wm size` global no era el problema.
2. Las bandas aparecían dentro del cuadro del port y persistían después de usar `Aspect ratio → Auto` en la build original.
3. El código nativo tenía un límite de ancho menor para `auto` en pantallas estrechas. En ese caso el resultado se quedaba en un cuadro 4:3 centrado.
4. El parser nativo ya aceptaba una proporción explícita; por eso la corrección adecuada era configurar el viewport desde el wrapper y reiniciar el juego, no cambiar WindowManager, densidad o driver.

La secuencia inicial de logos/créditos también mostró letterboxing. No se usa esa pantalla como evidencia de gameplay: la validación se hizo después, en una escena jugable.

## Cálculo del perfil

Usa los límites de la superficie de la sesión, no la resolución teórica de la hoja de especificaciones:

```text
ancho / alto = 2344 / 2156 = 586 / 539 ≈ 1.0872
altura base del renderer = 720
ancho sin alinear = 720 × 586 / 539 ≈ 783.1
ancho del renderer, alineado a 8 px = 784
objetivo aproximado = 784×720
```

La opción añadida al clon se llama `Honor Magic V2 (full inner screen)` y pasa `586:539` a `DM_ETERNAL_ASPECT`. El renderer conserva su altura/FOV vertical y genera un viewport para el aspecto medido; la cámara muestra el campo horizontal que corresponde a una pantalla 1.087:1. No se añadió `Cover` ni una transformación X/Y al wrapper. La alineación de 784×720 difiere del ratio exacto del panel en aproximadamente 0.16%; la captura confirma que no había barras visibles, pero no es una medición de distorsión por píxel. No debe afirmarse que conserva el encuadre horizontal de 16:9: la diferencia de campo visible es la consecuencia geométrica normal de usar una proporción más estrecha.

## Cambio y compilación

1. Se mantuvo el APK original instalado y se creó un package ID distinto para el clon, evitando el conflicto de firma y separando sus preferencias.
2. En `EternalGear.java` se añadió un cuarto radio de aspecto para Magic V2, su texto explicativo y el valor `586:539`. La selección se almacena en la preferencia existente `aspect` y se traduce a `DM_ETERNAL_ASPECT` para el siguiente inicio.
3. Se reutilizó la biblioteca nativa `libdm.so` de la misma build; la comparación local confirmó que el hash de esa biblioteca no cambió entre APK original y clon. No se publica ni se replica aquí ese hash.
4. Se compiló el clon con Gradle 9.6.0 y Android SDK 36. Se verificaron package ID, manifiesto y firma antes de instalarlo en paralelo. La APK resultante y la llave de depuración permanecen fuera del repositorio.
5. Los recursos existentes se leyeron desde la carpeta compartida del juego; no se duplicó la carpeta de datos. Android requiere habilitar el permiso de administración de archivos para cada package ID si el port accede directamente a `Download`. Otórgalo solo tras explicar su alcance; usa Storage Access Framework si la build lo permite.

No se debe actualizar el original con una APK firmada con una llave distinta ni borrar sus datos para instalar un clon. No se importó una partida al clon durante la verificación de pantalla, así que este caso no demuestra migración ni equivalencia de saves.

## Reproducción para otra IA

1. Lee la matriz de decisión y este informe. Confirma que la app es esta familia de port y que su código contiene el parser `DM_ETERNAL_ASPECT`; no copies el valor a otro juego o versión sin comprobar el código.
2. Ejecuta `adb devices -l`, elige el teléfono conectado con `adb -s`, y registra modelo, Android, postura, display activo, actividad, ventana, superficie y package/version. Captura la escena inicial y comprueba que el proceso siga vivo.
3. Separa las bandas del marco Android de las que genera el viewport del juego. No uses `wm size`, `wm density` ni un cambio de driver para corregir un ratio del renderer.
4. Lee los límites y reglas de alineación del parser. Calcula `ancho/alto` con las métricas de la superficie actual, fija la altura de render que usa esa build y aplica su alineación. No hardcodees `586:539` salvo en un perfil identificado para la pantalla interior del Magic V2.
5. Añade el perfil a los ajustes de un clon separado. Pasa la variable antes de que se cargue/inicialice el renderer. Mantén las opciones `Auto`, 16:9 y 4:3 para que el usuario pueda volver al comportamiento anterior.
6. Comprueba package ID, ABI, versión, certificado y bibliotecas; construye e instala el clon sin borrar el paquete original. Conserva la carpeta fuente de recursos y autoriza por separado el acceso externo solo si el port lo necesita.
7. Abre en frío, espera logos/cinemáticas sin confundirlas con gameplay, y llega a la misma escena jugable. Captura el display correcto y verifica los cuatro bordes, HUD, controles, proceso y orientación. Comprueba respuesta táctil por separado.
8. Anota el compromiso geométrico: el ratio nativo evita recortar la imagen renderizada y no deforma píxeles, pero cambia el FOV horizontal con respecto a 16:9. Si el requisito es conservar exactamente el mismo cuadro de origen, `Fit` dejará bandas; `Stretch` deforma; explica la elección.
9. Guarda logs, APK, saves y capturas localmente. Publica solo código original y evidencia redactada. Para rollback, vuelve a `Auto` en el clon o desinstala solo el package ID del clon; conserva el original y los datos fuente.

### Comandos de comprobación

```bash
adb devices -l
adb -s "$SERIAL" shell dumpsys activity activities
adb -s "$SERIAL" shell dumpsys window windows
adb -s "$SERIAL" shell dumpsys SurfaceFlinger --display-id
adb -s "$SERIAL" shell wm size
adb -s "$SERIAL" shell pidof org.doometernal.port.magicv2
adb -s "$SERIAL" exec-out screencap -p > /tmp/doometernal-magic-v2.png
```

Comprueba las dimensiones del PNG y el display activo antes de analizar los bordes. Evita publicar números de serie ADB, partidas, rutas personales, APK o capturas del juego.

## Evidencia y límites

| Afirmación | Evidencia de la sesión |
|---|---|
| Clon instalado junto al original | Package Manager mostró ambos package IDs |
| Clon pudo abrir el port | Actividad `DmActivity` y proceso activos; se observó el gameplay |
| Superficie completa | Captura local de gameplay de `2344×2156`; imagen y HUD hasta los bordes, sin franjas visibles |
| Resultado de pantalla | Confirmado por la captura y por el usuario |
| Perfil exacto persistido | La opción Magic V2 se incorporó al clon; no se conservó una lectura legible de su índice de preferencia después de la sesión |
| Tacto, FOV comparativo, cinemáticas, panel exterior y saves | No verificados como parte de esta prueba |
| FPS/driver/rendimiento | Fuera del alcance; no se afirma mejora |

El resultado debe volver a comprobarse en cada build y dispositivo. Una opción en la UI no prueba por sí sola que el renderer la haya leído; una captura de gameplay sí confirma el encuadre de esa escena, no el comportamiento de todas las cinemáticas ni la persistencia tras futuras actualizaciones.

## SBS estereoscópico experimental 2.5D

El ajuste de aspecto de este informe y el estéreo SBS son funciones separadas. En una rama experimental local basada en el checkout upstream a0ddd9f, se añadió un compositor compute Vulkan al presenter final. etr_vkn_rec_targets registra attachments de color/depth de los passes; antes de presentar, el port prefiere el depth de la imagen de color exacta y, si no existe, busca un candidato con error de aspecto logarítmico menor o igual a 0.10. Si no encuentra depth sampleable, conserva presentación 2D. El shader dm/android/shaders/stereo_sbs.comp calcula disparity desde depth y escribe las dos mitades SBS. Es reproyección 2.5D desde una sola cámara, no dos cámaras geométricas.

El código local ofrece estos perfiles de compilación:

| Perfil | Baseline | Focus | Cap | Package ID experimental |
|---|---:|---:|---:|---|
| SBS | 60 px | 60 unidades de juego | 60 px | org.doometernal.port.magicv2stereo |
| 3D | 120 px | 90 unidades de juego | 120 px | org.doometernal.port.magicv2stereo3d |
| 3D MAX | 180 px | 120 unidades de juego | 180 px | org.doometernal.port.magicv2stereo3dmax |

Son macros de compilación con límites propios del prototipo; no son perfiles certificados de comodidad ni presets para otros juegos. El eye swap y reverse-Z pueden configurarse por entorno. El shader aplica signos opuestos a cada ojo. El fallo de setup o la falta de depth debe continuar por el path 2D, no presentar memoria sin inicializar.

**Evidencia:** Package Manager mostró instaladas las variantes SBS, 3D y 3D MAX junto al original. El usuario comunicó que la salida se fusionaba en el visor y que el último perfil aumentó el relieve. En la revisión documental de 2026-12-11, el árbol source estaba en una rama experimental con cambios sin commit; no se recuperó un log runtime que identificara cuál de los tres package IDs correspondía a esa última observación. Por eso el resultado perceptual se clasifica como reportado por el usuario y los parámetros de la tabla como perfiles presentes en código, no como perfil final activo demostrado. La adaptación de aspecto 586:539 descrita arriba no acredita SBS.

Para reproducir el método común, calibrar el visor y llenar el registro, sigue el [runbook SBS/VR Shinecon](vr-sbs-shinecon-reproducible-method.md). Los cambios del compositor y el build helper observados en el árbol local no se incluyen en el commit upstream ni en este repositorio de documentación.

## Fuentes

- [Código del port, `hle_etr_wide.c` en el commit observado](https://github.com/Desm0nt/doom-eternal-port/blob/a0ddd9f/dm/host/hle_etr_wide.c)
- [Repositorio upstream DOOM Eternal Android](https://github.com/Desm0nt/doom-eternal-port)
- [Guía Android para aplicaciones adaptativas y plegables](https://developer.android.com/develop/adaptive-apps/guides/foldables/make-your-app-fold-aware)
- [Skill de adaptación de juegos Android plegables](../skills/android-foldable-game-media/SKILL.md)
