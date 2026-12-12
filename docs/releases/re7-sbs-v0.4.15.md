# Resident Evil 7 Recompiled: guía para la build SBS v0.4.15

[Release y descarga](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/re7-sbs-v0.4.15-2026-12-11) · [Caso técnico y límites 2.5D](../../skills/android-foldable-game-media/references/re7-stereo-vr-shinecon-magic-v2.md) · [Repositorio upstream](https://github.com/XHYN-PH/project-biohazard)

## Qué es

Build experimental del runtime Android de Project Biohazard con un compositor SBS por reproyección de depth. La APK tiene el paquete `ch.plum.re7recomp.shared`, versión `0.4.15`, ABI `arm64-v8a`. Es una composición 2.5D derivada de una cámara; no es estéreo geométrico nativo, no tiene 6DoF y puede mostrar halos/oclusiones en objetos en movimiento.

## Archivos y procedencia

La Release incluye APK, parche de fuentes, `THIRD-PARTY-NOTICES.txt`, `PROVENANCE.txt`, `SHA256SUMS.txt` y esta guía. La aplicación no contiene `re7.exe`, `re_chunk_000.pak`, partidas ni archivos comerciales del juego. La APK incluye runtimes y bibliotecas de terceros descritos en los avisos. Su firma es Android Debug; no es una publicación oficial del upstream.

Para publicar esta copia se reemplazaron 176 rutas de compilación absolutas dentro de cadenas de diagnóstico en `.rodata`; las secciones ELF ejecutables se verificaron byte por byte sin cambios. Se alineó y volvió a firmar con el mismo certificado de depuración. Esta limpieza se validó estáticamente; no hubo una prueba nueva en el teléfono después de empaquetarla.

## Requisitos y preparación

- Android ARM64 10 o posterior y una GPU con Vulkan. El funcionamiento del driver depende del dispositivo.
- Copia propia de Resident Evil 7 para PC en la rama DirectX 11 sin ray tracing, incluyendo `re7.exe`, `re_chunk_000.pak` y los archivos/actualizaciones correspondientes. Consulta las [instrucciones upstream](https://github.com/XHYN-PH/project-biohazard#readme).
- Espacio para los datos importados y las cachés.

## Instalación y configuración

1. Descarga la APK y los archivos de la Release y comprueba su SHA-256.
2. Instala en un dispositivo donde no exista una app con el mismo package ID, o actualiza solo si Android acepta la firma y ya tienes respaldo de los datos. Esta build usa package ID `ch.plum.re7recomp.shared`; una firma distinta provoca conflicto. No desinstales la app anterior para forzar la instalación si necesitas sus datos.
3. Si Android solicita **Administrar todos los archivos**, revisa el permiso: da acceso amplio al almacenamiento y se requiere para que esta build lea los archivos que tú aportas. No concedas el permiso a APKs de origen desconocido.
4. En el launcher selecciona tu carpeta o ZIP de juego, espera que termine la importación y pulsa **Play**.
5. Activa SBS en los ajustes. Ajusta el IPD virtual en pasos de 2 mm (58–74 mm), el depth (90/95/100 %) y la alineación (-8…+8; negativo separa más las vistas), un control a la vez. Recomendación inicial: 64 mm, 95 % y alineación 0; cambia en pasos pequeños hasta que el centro de la imagen se fusione sin esfuerzo. El ajuste físico del visor controla distancia/foco de lentes y complementa, pero no reemplaza, la calibración digital.
6. Si aparecen dos imágenes separadas o bordes con artefactos, reduce depth o vuelve a 2D. No fuerces una separación que cause dolor de cabeza, visión borrosa o mareo.

## Estado y límites

El código SBS usa un camino de depth estable porque el replay de la vista derecha del guest causaba un cierre en esta build. En el dispositivo de referencia hubo logs de compositor/depth y salida SBS; la persona usuaria reportó una imagen inmersiva. La APK 0.4.15 no se volvió a probar en el dispositivo durante la preparación de este release; no se afirma que el FPS sea estable ni que todas las escenas/GPUs funcionen. En el juego puede haber reproyección imperfecta, oclusiones y parpadeo.

El permiso de almacenamiento y el certificado requieren especial cuidado. Haz respaldo de partidas y datos antes de actualizar cualquier instalación existente.
