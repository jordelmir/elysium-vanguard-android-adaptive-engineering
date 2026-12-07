# God of War Collection (VitaRT/Vulkan) en HONOR Magic V2

## Estado y alcance de la evidencia

Este informe conserva una observación de campo sobre el panel interior del Magic V2. El resultado no es una reproducción independiente: el repositorio no contiene el APK, la biblioteca nativa examinada, una suma SHA-256 de esa biblioteca, ni las capturas/logs privados de la sesión. Por ello, offsets y cifras de la sesión se presentan como datos del borrador local, no como una receta verificada para otras versiones.

El [repositorio oficial del port](https://github.com/luisxl15/GOD-OF-WAR-HD-COLLECTION-ANDROID-PORT) describe una recompilación estática de código PS Vita a C para Android ARM64, con traducción GXM a Vulkan. El port no incluye el juego; su procedimiento oficial requiere que cada usuario use su PKG y licencia propios. No subas esos archivos, datos de cuenta, APKs ni capturas del juego a este proyecto.

## Pregunta

¿Cómo evitar el recorte del encuadre que se observó con el ajuste automático y, a la vez, llenar el panel interior?

## Entorno reportado

| Variable | Observación histórica |
|---|---|
| Dispositivo | HONOR Magic V2, modelo reportado VER-N49 |
| Panel | Interior, desplegado, horizontal |
| Tamaño leído en la sesión | 2344 × 2156 píxeles |
| Paquete/actividad | com.luisxl.gowcollection / GameActivity |
| Renderizador | VitaRT, Vulkan |
| Configuración mencionada | vitart_options.ini |

Confirma estos datos en el dispositivo y en la versión instalada antes de reproducirlos. No son valores globales del fabricante ni una garantía para otro panel, orientación o build.

## Observación geométrica

La razón del panel es aproximadamente 1.0872:1; un cuadro 16:9 tiene razón 1.7778:1. Si se conserva el cuadro 16:9 completo y se ajusta a 2344 píxeles de ancho, su altura es aproximadamente 1319 píxeles y quedan cerca de 419 píxeles libres en cada borde vertical. Ese modo conserva proporciones, pero no llena la altura.

El borrador de la sesión afirma que aspect=auto redujo un render target de 1920 a 1182 píxeles de ancho y que aspect=16:9 produjo un rectángulo de presentación de 2344 × 1318, con unos 419 píxeles de margen superior e inferior. Esas cifras no se han vuelto a medir desde el binario original.

Llenar el panel entero con un blit 16:9 a 2344 × 2156 evita recortar el cuadro fuente, pero deforma la geometría: para una fuente 1920 × 1080, la escala X es aproximadamente 1.2208 y la escala Y aproximadamente 1.9963. El factor horizontal relativo al vertical es cerca de 0.6115. Rostros, círculos y proporciones del mundo pueden verse comprimidos horizontalmente. “Usa todos los píxeles” no significa “sin pérdida visual” ni “FOV nuevo”.

## Cambio de presentación descrito en el borrador

El borrador atribuye a una variante local un cambio en libvitart.so, función _ZN3gvk3vkb7presentEj, cerca del offset 0x1d48e0: sustitución del rectángulo centrado por el destino completo del swapchain. La secuencia de bytes propuesta allí fue:

f603082af703092af8031f2af9031f2a1f2003d51f2003d51f2003d5

Faltan la suma de la biblioteca de entrada y salida, la identidad inequívoca de la build y el diff binario verificable. No apliques este offset/bytes a otra biblioteca ni lo presentes como solución reproducible hasta identificar el binario exacto, desensamblar el bloque previo y posterior, comprobar alineación y llamadas, y probar el resultado en una copia aislada. Un mismo offset puede contener otra instrucción en una versión distinta.

## Procedimiento seguro para reproducir

1. Identifica paquete, versionName/versionCode, ABI y SHA-256 del APK y de libvitart.so. Anota versión del sistema, postura, orientación y display activo.
2. Usa el flujo oficial de instalación/importación del port con contenido y licencia propios. Conserva la instalación original y los datos privados; si una build clonada exige trasladar estado privado o licencia manualmente, detente y usa la ruta oficial del port.
3. Captura una escena reproducible y registra el modo de aspecto, dimensiones del render target, dimensiones de la superficie, rectángulo de blit y márgenes. Guarda la evidencia local; no la publiques si muestra contenido protegido.
4. Elige el objetivo con conocimiento del costo: Fit conserva geometría y puede dejar barras; Stretch llena el panel y deforma; un modo de aspecto nativo del renderer puede cambiar el FOV visible.
5. Si se parchea una copia propia, trabaja sobre un clon con identidad de paquete separada y rollback. No desinstales la app de origen para resolver un conflicto de firma.
6. Compara la misma escena y verifica imagen, controles táctiles, menú, gameplay, guardado y arranque frío. Registra la prueba del tacto como evidencia separada.
7. Anota resultados como reportados, medidos o reproducidos. Promueve el caso a reproducido solo cuando se conserve identidad del binario, configuración efectiva y evidencia runtime suficiente.

## Resultado histórico y límite

El borrador reportó filas/columnas activas hasta los cuatro bordes tras el cambio y ausencia de barras. Esa medición no se adjuntó al repositorio, así que queda como resultado reportado por la sesión, no como validación independiente. Aunque la escena fuente pudiera conservarse completa, la transformación no conserva la geometría original y no prueba que el usuario prefiera esa distorsión.

## Referencia

- [Repositorio oficial God of War Collection Android](https://github.com/luisxl15/GOD-OF-WAR-HD-COLLECTION-ANDROID-PORT)
- [Caso 19 y criterio de evidencia en la skill](../skills/android-foldable-game-media/references/case-study.md)
