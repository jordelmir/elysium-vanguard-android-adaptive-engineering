# Parches locales de referencia

Cada carpeta contiene `graphics.patch`, su SHA-256 y commit base en `manifest.json`, y los avisos de licencia disponibles. Son diffs de rutas seleccionadas de los árboles locales inspeccionados; no representan todo el checkout ni una release validada. No incluyen archivos del juego, APK, claves ni todos los cambios de cada árbol. Revisa la licencia de cada componente antes de redistribuir.

| Carpeta | Alcance | Trabajo pendiente |
|---|---|---|
| `doom-2016` | Perfil Android, SGSR2 y helper de clon | Regenerar includes de shader normales/HDR y construir con el toolchain del port |
| `doom-eternal` | Captura de depth, presentador y shader compute | Regenerar SPIR-V/include y usar el helper de perfil; comprobar runtime |
| `halo4` | Presentador y traducción de shaders | Regenerar include HDR; el parche no añade dos cámaras por sí solo |
| `re2` | Preparación DXVK, shader y arranque Android | Reconstruir DXVK y resolver acceso legítimo a datos; validar profundidad |
| `ghosts` | Captura de depth y presentación con sharpen | Regenerar `sharpen_shaders.inc` según el proyecto y comprobar el shader activo |

## Aplicación local

1. Obtén el upstream y submódulos autorizados. Comprueba que `git rev-parse HEAD` coincida con `base_commit` y que el árbol de destino esté limpio. Conserva cualquier trabajo existente en otro checkout.
2. Compara el SHA-256 de `graphics.patch` con el manifiesto. Desde la raíz del upstream ejecuta `git apply --check /ruta/al/graphics.patch`; si no coincide, revisa las diferencias, no fuerces el parche.
3. Si el chequeo pasa y aceptas el diff, aplica con `git apply /ruta/al/graphics.patch`. Comprueba o regenera los includes de texto con la receta del port antes de compilar. Los binarios generados están omitidos deliberadamente; el parche solo no produce una APK.
4. Sigue la [guía de build](../references/creacion-apk-y-estereo.md) y [reparación de shaders](../references/reparacion-shaders.md). Registra dependencias, firma, hash y evidencia del dispositivo. No compartas datos del juego.

`tools/export_graphics_patches.py` permite exportar otra revisión desde árboles locales a un directorio nuevo. No modifica los árboles. Revisa el contenido y avisos antes de compartirlo. Los parches incluidos reflejan cambios locales observados; no se ha verificado en esta sesión una compilación completa ni su aplicación a un checkout limpio.
