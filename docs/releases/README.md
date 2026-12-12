# Releases experimentales SBS/VR

Las APK se distribuyen como artefactos de GitHub Release para no incluir binarios en el historial del repositorio. Cada Release incorpora guía, SHA-256, procedencia y el parche de fuente correspondiente cuando está disponible. Son prototipos comunitarios, no publicaciones oficiales de los ports ni de los titulares de los juegos.

| Caso | Build | Release | Base del efecto | Estado de evidencia |
|---|---|---|---|---|
| DOOM (2016) / DOOM Mobile | v12, perfil SBS | [Descargar](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-sbs-v12-2026-12-10) | Reproyección con depth a SBS | Instalación y parámetros de runtime verificados; fusión física v12 y FPS sostenidos no verificados |
| DOOM Eternal Mobile | v0.1.1, perfil 3D MAX | [Descargar](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-eternal-sbs-3dmax-v0.1.1-2026-12-11) | Compositor SBS experimental a partir de depth | El usuario reportó relieve/fusión con el perfil final; no hay medición sostenida de FPS ni una sesión de dispositivo repetida para esta publicación |
| Resident Evil 7 Recompiled | v0.4.15, perfil SBS | [Descargar](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/re7-sbs-v0.4.15-2026-12-11) | Reproyección SBS 2.5D desde una cámara | El usuario reportó una experiencia inmersiva; build de depuración no revalidada en el dispositivo para esta publicación |

## Antes de instalar

1. Lee la guía incluida en el release y `PROVENANCE.txt`; verifica el SHA-256 del APK.
2. Instala solo en ARM64 Android y conserva la APK original y una copia de los datos/guardados antes de probar un clon.
3. Instala el port/runtime, y aporta tú mismo los archivos del juego obtenidos legalmente. Los APK no contienen esos archivos.
4. Los paquetes usan firmas de depuración. Android puede impedir una actualización encima de una versión firmada por otra clave; no desinstales una app existente para saltarte el conflicto si necesitas sus datos.
5. Comprueba la misma escena en el visor. SBS y un log de compositor no prueban por sí solos la fusión binocular, la comodidad, FPS sostenidos ni seguimiento 6DoF.

El método técnico reproducible, sus controles de profundidad/alineación y sus límites están en [vr-sbs-shinecon-reproducible-method.md](../vr-sbs-shinecon-reproducible-method.md). Los resultados por juego están en las guías enlazadas desde cada Release.
