# DOOM Eternal Mobile: guía para la build SBS 3D MAX

[Release y descarga](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-eternal-sbs-3dmax-v0.1.1-2026-12-11) · [Caso técnico y perfil de código](../doom-eternal-magic-v2.md) · [Repositorio upstream](https://github.com/Desm0nt/doom-eternal-port)

## Qué es

Clon experimental del port nativo ARM64 de DOOM Eternal para Android. El perfil `3dmax` genera una salida SBS usando un compositor que reproyecta depth de una sola vista; es estéreo 2.5D, no dos cámaras geométricas, no seguimiento posicional 6DoF. La separación alta puede dar artefactos o fatiga; bájala si cuesta fusionar las vistas.

## Archivos y procedencia

La Release incluye `doom-eternal-3d-max.apk`, `doom-eternal-3d-max-source.patch`, procedencia, SHA-256, avisos de licencia y esta guía. El APK no contiene ROMFS, partidas, claves ni archivos del juego. Package ID `org.doometernal.port.magicv2stereo3dmax`, versión `0.1.1-3d-max`, ABI `arm64-v8a`, firma Android Debug. El cambio fuente está basado en el commit indicado en `PROVENANCE.txt` del port GPL-3.0/MIT.

## Requisitos y preparación

- Android ARM64 API 31 o posterior; se diseñó como perfil experimental para el panel interior del HONOR Magic V2.
- Copia propia de DOOM Eternal para Nintendo Switch, juego base, actualización v983040 y claves propias. Usa las instrucciones de preparación del [repositorio upstream](https://github.com/Desm0nt/doom-eternal-port/blob/main/docs/INSTALL.md); no se incluyen ni se enlazan archivos comerciales o claves.
- Datos preparados por el instalador upstream y espacio para el juego y cachés.

## Instalación y uso

1. Descarga el APK y los demás artefactos de esta Release. Verifica el APK contra `SHA256SUMS.txt`.
2. Instala la APK. Su package ID distinto la mantiene separada del port original y de los perfiles `sbs`/`3d`.
3. Prepara tus datos del juego según la guía upstream y cópialos a la ubicación indicada por esa guía. No copies `prod.keys` ni dumps desde terceros.
4. Concede el permiso de archivos si la app lo solicita para localizar los datos preparados.
5. Ejecuta el clon con el teléfono desplegado y en horizontal. El perfil de esta APK está compilado como `3D MAX`; calibra el visor primero con los ojos relajados. Si se ven dos imágenes, vuelve a la opción SBS normal del port original o usa una variante de menor separación.

El perfil compilado define baseline/cap de 180 px y focus de 120 unidades de juego, según el código de esta build. No eleves esos valores manualmente sin verificar la escena y el renderer.

## Evidencia y límites

El usuario reportó que el último perfil 3D generó el efecto de profundidad que buscaba. Los tres package IDs están documentados como perfiles; en esta publicación no se recuperó una captura/log que ate de manera independiente esa percepción al package ID 3D MAX. No se promete FPS estable, compatibilidad con todas las GPUs, confort visual ni funcionamiento en todas las escenas. Si falta un depth compatible, el código conserva el camino 2D. La APK es experimental y no oficial.
