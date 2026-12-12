# DOOM (2016) SBS estéreo en HONOR Magic V2 + Shinecon

| Campo | Registro |
|---|---|
| Corte de evidencia | 2026-12-10 |
| Base observada | DOOM Mobile 0.5.8, fuente upstream `Desm0nt/doom-port`, commit `2729e0f59dc3be338e9f42493720e95305fb7b92` |
| Clon experimental | `org.doom.port.magicv2stereo`, `0.5.8-stereo`, versionCode `600508` |
| Dispositivo | HONOR `VER-N49`, Android 16; conexión ADB inalámbrica |
| Salida registrada | SBS en una captura `2376×1060`; la postura interior/exterior no quedó anotada de forma independiente |
| Estado | El usuario confirmó fusión con v11; v12 80/80 está activo en runtime y espera evaluación física |
| Límite | La confirmación visual es del usuario. No se midieron IPD, distancia lente-pantalla, agudeza, fatiga ocular ni disparidad por objeto con instrumental |
| Artefactos | [Release experimental v12](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-sbs-v12-2026-12-10), APK, parche fuente y procedencia |

Este caso documenta una adaptación experimental por reproyección 2.5D desde el depth buffer real del juego. No es render estéreo nativo con dos cámaras, no es 6DoF, no es DLSS/IA y no interpola cuadros. No reutilices sus valores como perfil universal para otros visores o ports.

## Pregunta y resultado

¿Se puede lograr que el visor de cartón reciba dos vistas distintas que el usuario pueda fusionar, manteniendo la escena del port sin un hueco negro excesivo? Sí, en este dispositivo/build el usuario confirmó el resultado después de varias iteraciones. El cambio final para reducir negro subió la apertura de máscara a 100%; no modificó la profundidad, el centro de cada ojo ni el límite de disparidad.

La pantalla del teléfono debe seguir mostrando dos mitades SBS. Que una captura contenga dos imágenes separadas es lo esperado; una mitad alimenta cada ojo del visor. La prueba correcta de fusión es con el visor puesto. No decidas si existe 3D mirando solo la captura plana, ni llames “unida” a una imagen monoscópica duplicada.

## Arquitectura observada

- Port nativo ARM64/Vulkan del juego de Switch; compositor experimental integrado en el camino SGSR2 B1 de la salida final.
- `tu/sgsr2_convert.frag` conserva profundidad linealizada e inversa acotada en el alpha del recurso motion/depth. El cielo o profundidad inválida usan cero.
- `tu/sgsr2_upscale.frag` mapea cada mitad del framebuffer a UV propias del ojo, calcula desplazamiento dependiente de la profundidad y componen las vistas en SBS.
- `xbg_tu.h` pasa separación, convergencia, tope de disparidad y óptica por push constants. La historia temporal se vuelve a mapear al ojo correcto antes de muestrear.
- El clon guarda ajustes en `files/doom-stereo.env`; el loader nativo aplica esa configuración después del entorno de la carpeta común del juego. Así el perfil no se comparte con los APK de referencia.
- El compositor usa la ruta B1 porque la ruta replay existente no conserva la profundidad necesaria hasta la composición final. Menús, vídeos y algunas pantallas no interactivas permanecen 2D.

Modelo simplificado usado por el shader:

```text
disparidad = clamp((inverseDepth - 1 / focusDistance) * baselinePx,
                   -maxDisparityPx, +maxDisparityPx)
```

La disparidad se aplica con signos opuestos por ojo. La historia temporal también debe seguir la mitad correcta; si se consulta una historia SBS completa con coordenadas locales sin repaquetar, un ojo puede leer el otro, debilitando o emborronando la fusión.

## Cronología de perfiles y aprendizajes

Los números de `baseline`/`max disparity` son píxeles de disparidad, y `focus` son unidades del juego. No representan FPS.

| Perfil | Cambio | Resultado/aprendizaje |
|---|---|---|
| v1 | baseline 6 px, tope 12 px | La disparidad resultó demasiado débil para el visor; el usuario seguía percibiendo dos imágenes independientes. |
| v2 | baseline 28 px, tope 48 px | Aumentó profundidad, pero todavía costaba fusionar las vistas y el divisor central parecía ancho. |
| v4 | baseline inicial 48 px, tope 64 px; se corrigieron el signo de disparidad cruzada y el mapeo de historia eye-local | La dirección inicial estaba invertida y la historia temporal cruzaba entre ojos. El usuario indicó que la fusión mejoró, aunque aún no era cómoda. |
| v7 | baseline/tope 64 px, foco 60, corrección óptica 25%, inset IPD 3%; patrón de calibración habilitado | El patrón ayuda a alinear cruces y objetivos, pero reemplaza deliberadamente la escena de juego. No es una pantalla de gameplay ni un crash. |
| v8 | añade apertura superelíptica; valor 35% | Reduce el blackout circular de esquinas, sin abrir una mitad hacia la otra. |
| v9 | calibración apagada por defecto | Recupera gameplay normal después de que el patrón de prueba interfiriera con jugar. |
| v10 | baseline y tope de disparidad bajan a 60 px; foco 60 | El usuario reportó que fue el encuadre más cercano a la fusión; el juego volvió al checkpoint. |
| v11 | apertura cambia a 100%; todos los valores de profundidad y alineación se preservan | La máscara se acerca a un rectángulo redondeado y reduce negro en las esquinas. El usuario confirmó que logró el 3D. No se cambió el ancho de la costura central ni se aumentó la disparidad. |
| v12 | baseline y tope suben de 60 a 80 px (+33%); foco, óptica, inset y máscara se mantienen | Compila e instala; log confirma 80/80 y SBS SGSR2 activo. La fusión de v12 aún requiere confirmación del usuario dentro del visor. |

El patrón v7 y el modo normal de juego son estados excluyentes por diseño. Si reaparece una cuadrícula/cruz y no se ve el juego, lee `DM_GFX_STEREO_CALIBRATION` antes de cambiar código. Para depurar una falta de fusión, separa tres variables: dirección/magnitud de disparidad, centro de lentes/IPD, y forma de la máscara. No aumentes las tres a la vez.

## Perfil v11: reversión con fusión confirmada

```text
DM_GFX_STEREO_PROFILE=11
DM_GFX_STEREO_SBS=1
DM_GFX_STEREO_BASELINE_PX=60
DM_GFX_STEREO_FOCUS=60
DM_GFX_STEREO_MAX_PX=60
DM_GFX_STEREO_LENS=1
DM_GFX_STEREO_LENS_STRENGTH=0.25
DM_GFX_STEREO_IPD_INSET=0.03
DM_GFX_STEREO_APERTURE=1.0
DM_GFX_STEREO_SWAP=0
DM_GFX_STEREO_CALIBRATION=0
DM_GFX_TU_ROUTE=b1
DM_GFX_TU=sgsr2
DM_GFX_TU_INPUT=full
```

El v11 conserva el borde central para separar ojos. La apertura 100% no puede borrar una costura creada por el empaquetado SBS, y tampoco reproduce la forma física de las lentes. Si las esquinas se estiran o la fusión se pierde, reduce el slider desde Gear y prueba la misma escena. La corrección óptica 25% y el inset 3% son valores de este ensayo, no mediciones del modelo Shinecon.

## Perfil v12: prueba de mayor profundidad

El usuario pidió priorizar el relieve máximo y dijo que la fatiga visual no era una limitación para esta prueba. El ajuste de v12 cambia únicamente baseline y tope a 80 px; la convergencia sigue en 60 unidades de juego, y lente 25%, inset 3%, apertura 100%, eye order normal y calibración apagada se preservan. El v11 fusionado queda respaldado para rollback. El APK `0.5.8-stereo` (versionCode `600508`, SHA-256 `81eaced532a29abf2746db4c4378d144032054ac19700c2f3bf692189bc85b27`) está en la [Release experimental v12](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-sbs-v12-2026-12-10) junto con un parche fuente y la procedencia. Tiene firma Android Debug; no es un release oficial. La condición de éxito sigue siendo que las dos vistas se fusionen; una disparidad que se percibe como doble imagen no es más 3D útil.

```text
DM_GFX_STEREO_PROFILE=12
DM_GFX_STEREO_SBS=1
DM_GFX_STEREO_BASELINE_PX=80
DM_GFX_STEREO_FOCUS=60
DM_GFX_STEREO_MAX_PX=80
DM_GFX_STEREO_LENS=1
DM_GFX_STEREO_LENS_STRENGTH=0.25
DM_GFX_STEREO_IPD_INSET=0.03
DM_GFX_STEREO_APERTURE=1.0
DM_GFX_STEREO_SWAP=0
DM_GFX_STEREO_CALIBRATION=0
DM_GFX_TU_ROUTE=b1
DM_GFX_TU=sgsr2
DM_GFX_TU_INPUT=full
```

La captura del display landscape `2376×1060` mostró el ajuste de brillo del juego, no gameplay comparativo. El primer `screencap -p` sin ID eligió otro display y resultó negro; el ID activo se obtuvo de `dumpsys SurfaceFlinger --display-id` y se capturó explícitamente. No diagnostiques renderer negro a partir de la captura del display incorrecto. El log del proceso confirma SGSR2 `1616×720 -> 2376×1059` y baseline/tope 80. Aproximadamente 45 FPS apareció en el overlay de esa captura; es una lectura puntual. La percepción de profundidad de v12 todavía no se ha informado.

## Procedimiento reproducible para otro agente

### 1. Fija dispositivo, display, build y escena

1. Ejecuta `adb devices -l`; usa `adb -s "$SERIAL"` en cada comando y vuelve a descubrirlo si la conexión cambia. Nunca reutilices un serial guardado.
2. Lee versión/package con Package Manager, actividad/PID, `dumpsys display` y `dumpsys SurfaceFlinger --display-id`. Pregunta o confirma con el usuario si está usando panel interior o exterior; el modelo de teléfono por sí solo no identifica la pantalla activa.
3. Guarda una captura del mismo gameplay antes de tocar ajustes. Si hay varios displays, toma el ID válido con SurfaceFlinger y captura explícitamente:

   ```bash
   adb -s "$SERIAL" exec-out screencap -p -d "$SF_DISPLAY_ID" > before.png
   ```

   `exec-out` invoca `screencap` directamente: no añadas otra palabra `shell` después de `exec-out`. Verifica que el PNG se decodifique y anota sus dimensiones.
4. Confirma renderer, driver cargado, escala interna, modo SBS actual y un checkpoint repetible. No mezcles cambio de driver con el tuning estereoscópico.

### 2. Protege el estado y aísla el APK

1. Conserva las APK de referencia y el directorio compartido de datos del juego. No dupliques los ~22 GiB de datos cuando el port ya puede reutilizarlos.
2. Antes de actualizar, respalda `files/save`, `files/save.work`, preferencias y perfil. En una build de debug, `run-as` permite archivar el almacenamiento privado; adapta el listado si un archivo no existe:

   ```bash
   adb -s "$SERIAL" exec-out run-as org.doom.port.magicv2stereo \
     tar -cf - files/save files/save.work files/save.drs files/doom-stereo.env shared_prefs \
     > doom-saves-before-update.tar
   tar -tf doom-saves-before-update.tar
   ```

3. Usa un `applicationId` separado si el original debe permanecer intacto. Si el clon ya existe y se conserva su firma, instala las siguientes iteraciones con `adb install -r`; nunca `pm clear` ni desinstales si los datos deben mantenerse.

### 3. Comprueba el código antes de editar

1. Fija la revisión del port y busca el punto exacto donde se escribe el depth target, la textura de velocidad, el TAA y el último compositor/presenter.
2. Confirma en shader que el depth pertenece al mismo frame, su linealización, rango de invalidez y eje vertical. No interpretes una profundidad sin validar si cerca/far está invertido.
3. Encuentra si el camino que llega al compositor aún conserva depth. En este caso, B1 lo conservaba y replay no; esa es una propiedad del código inspeccionado, no una regla para todos los ports.
4. Implementa el empaquetado de ojos en la salida final: un source eye por mitad; disparity opuesta por ojo; UI/HUD a profundidad común; historia temporal eye-local; fallbacks 2D seguros.
5. Añade un perfil por paquete con límites/clamps, migración versionada y una forma rápida de apagar SBS. No edites el `dm/env` compartido para cambiar solo el clon.

### 4. Ajusta una variable por iteración

1. Empieza con convergencia y baseline moderados, calibración apagada. Registra el valor y unidades.
2. Si ambas mitades son casi iguales, verifica primero que el depth llegue al compositor y que la disparidad sea distinta en near/far; después sube la baseline un paso pequeño.
3. Si las vistas parecen cruzadas, comprueba el signo por ojo y eye order. No lo corrijas aumentando más la magnitud.
4. Si se duplican, emborronan o no se fusionan, revisa la historia temporal, coordenadas UV propias de cada mitad y centro de lente. Usa el patrón de calibración temporal solo en un intento aparte.
5. Si la profundidad está alineada pero hay mucho negro en las esquinas, modifica la máscara/apertura sin tocar baseline, focus o centros. Aumenta gradualmente hasta el mayor valor que no produzca estiramiento/artefactos. El v11 probado fue 100%.
6. Tras cada cambio, reproduce el mismo checkpoint y registra captura, log, FPS/frametime e input. Prueba luego una escena diferente para detectar huecos de desocclusion, halos o regresiones.

### 5. Compila, instala y demuestra el runtime

1. Compila shader, valida SPIR-V, compila ARM64 y empaqueta el clon. Para el checkout experimental de esta sesión se usó NDK `29.0.14206865`, CMake/Ninja, `spirv-val` y Gradle `9.6.0`; su helper fue `dm/android/tools/build_doom_stereo_clone.sh`.
2. Verifica package, `versionCode`, firma y ABI con `aapt`, `apksigner` y `unzip -l`. Guarda SHA-256 del APK para identificar el artefacto.
3. Actualiza en sitio solo tras crear el backup; verifica que `firstInstallTime` no cambie y que el package original permanezca intacto.
4. Abre el clon, carga el mismo checkpoint y recupera `files/doom-stereo.env` más `files/dm/boot.log`. En v12, las líneas decisivas son `aperture=100%`, `baseline=80`, `focus=60`, `disparity cap=80`, `calibration=0` y SGSR2 `1616×720 -> 2376×1059`.
5. Captura explícitamente el display activo. La captura v12 fue `2376×1060`; la postura exacta interior/exterior no quedó registrada, así que otro agente debe volver a medirla.
6. Pídele al usuario que compruebe físicamente el visor y registre resultado como reportado por usuario. Una captura ADB solo prueba el SBS renderizado. Conserva la distinción entre perfil configurado, renderer activo, FPS y experiencia perceptual.

## Evidencia conservada y límites

- Build `0.5.8-stereo`, versionCode `600508`; APK v11 rollback SHA-256 `74f4feb4641489fc5012381f513561d733cd051ab3a4671c30f5a07078a7038f`; v12 SHA-256 `81eaced532a29abf2746db4c4378d144032054ac19700c2f3bf692189bc85b27`. Ambos usan la misma firma local de debug.
- Instalación v12 en sitio mantuvo `firstInstallTime` (`2026-12-09 22:37:03`). Antes de actualizar se respaldó APK v11, partidas, preferencias y perfil. No se limpió almacenamiento privado.
- El usuario confirmó fusión física en v11. El perfil/log v12 confirman SBS, apertura 100%, baseline/tope 80, calibración apagada y SGSR2 activo; la captura de pantalla de brillo no valida fusión ni calidad de gameplay en v12.
- Un contador del overlay mostró aproximadamente 45 FPS en una captura; no es un promedio ni una garantía sostenida. Los 60 de la configuración son unidades de estéreo, no FPS.
- La imagen es reproyección 2.5D de una sola cámara. Puede tener huecos en disoclusiones y no reconstruye geometría oculta, movimiento de cabeza ni 6DoF.
- No se hizo medición instrumental de disparidad o confort; el ajuste v11 refleja el dispositivo/visor usado y el reporte del usuario.
- Los cambios del source checkout no están publicados por el upstream. Para repetir el binario exacto se requiere la revisión experimental y sus diffs locales; el repo de skill entrega el método y datos, no un APK, librerías ni assets del juego.

## Fuente y documentos relacionados

- [Repositorio upstream DOOM Mobile](https://github.com/Desm0nt/doom-port).
- El source checkout experimental conserva el diario de implementación local; sus diffs no se incluyen en este repo ni se publicaron en upstream. No se ofrece una URL falsa al artefacto privado.
- [Caso anterior DOOM Mobile v0.4.9 y ratio del panel](../../../docs/doom-mobile-magic-v2.md) — adaptación de aspecto, distinta del compositor SBS.
- [Skill de adaptación Android plegable](../SKILL.md).
- [Método SBS/VR reproducible transversal para DOOM (2016), DOOM Eternal y RE7](../../../docs/vr-sbs-shinecon-reproducible-method.md)
