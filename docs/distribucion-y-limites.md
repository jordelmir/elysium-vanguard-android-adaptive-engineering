# Distribución, derechos y límites

Los ejemplos nuevos de GLSL son código de referencia independiente. No contienen shaders extraídos de juegos ni sustituyen las licencias de los ports. Los scripts de sesión guardan identidades de dispositivo en el recibo local; mantenlo fuera de Git.

Este repositorio contiene documentación original, herramientas, ejemplos GLSL independientes y [diffs seleccionados de ports](../patches/README.md) con sus avisos de licencia. Incluye un script acotado para dos anclajes de Smali y un auditor estático de renderer/hooks, ABI ELF y hashes. No distribuye APK ni bibliotecas nativas de los ports, juegos, OBB/PCK, partidas, drivers, `Lossless.dll`, claves de firma, logs completos ni capturas del juego. Los diffs pueden incluir fuentes de shader e includes de texto del port; comprueba sus licencias por separado.

Los juegos, ports y sus marcas pertenecen a sus respectivos titulares. Este repositorio no afirma afiliación ni autorización comercial. Cada usuario es responsable de usar un APK y datos que tenga derecho a modificar, y de cumplir las licencias del port, del juego, de las herramientas y del generador de cuadros. La licencia MIT de este repositorio cubre el material original; los diffs de terceros conservan sus propios términos.

La app LSFG-Android y su release mantienen sus propios términos. Lossless.dll es un componente de terceros que debe obtenerse legítimamente; no se copia a este proyecto. El driver V38 parcheado también permanece fuera del repo.

Al encuadrar una imagen en una pantalla con otra proporción hay tres opciones: conservar proporción y aceptar bandas (`Fit`), conservar proporción y recortar (`Cover`), o llenar sin recortar deformando (`Stretch`). Un viewport y FOV adaptados pueden mostrar otra porción del mundo si el motor lo admite, pero requieren un patch específico y verificación del juego. No describas un estiramiento como adaptación sin pérdida.

La publicación describe casos de un dispositivo y versiones concretas de ports y aplicaciones. No garantiza compatibilidad con otras versiones de APK, GPU, pantallas plegables, drivers, firmantes ni capas de compatibilidad. Los valores de entorno y cvars del caso Xenia/ReX dependen de su wrapper; los valores binarios no se deben trasladar sin el hash exacto de la biblioteca. Los resultados reportados por el usuario no se convierten en mediciones hasta contar con capturas/logs de runtime comparables.

El auditor de APK no ejecuta el contenido y su resultado no prueba selección, carga ni uso de un driver; esa evidencia debe proceder del mismo proceso del juego.

La skill importable mantiene copias portables de la guía gráfica, el auditor, plantillas y guías relevantes dentro de `skills/android-foldable-game-media/`. Al modificar sus fuentes canónicas en `docs/`, `tools/` o `templates/`, actualiza también esas copias antes de publicar una versión nueva del paquete.
