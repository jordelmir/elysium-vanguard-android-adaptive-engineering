# Componentes y marcas de terceros

Los [parches locales](patches/README.md) contienen modificaciones de código de proyectos externos. Conservan el commit base y los avisos disponibles en cada carpeta. Sus licencias y avisos de componentes anidados siguen aplicando; la licencia MIT de los documentos originales no los sustituye. Revisa el diff y la licencia upstream antes de redistribuir.

- Resident Evil 7 / Capcom: marca, juego y activos pertenecen a sus titulares.
- APK base y capa de compatibilidad: no incluidos; cada port conserva su propia licencia.
- Turnip V38 parcheado: no incluido.
- LSFG-Android: proyecto independiente con licencia propia; no incluido.
- Lossless.dll y shaders extraídos de juegos comerciales: no incluidos. Los ejemplos GLSL de referencia son independientes; los diffs de ports tienen sus propias licencias.
- Xenia Canary y sus parches de juego: proyectos y componentes externos; este repo solo enlaza documentación pública y no copia código ni bibliotecas.
- Desm0nt/doom-port: se incluyen cambios de fuente seleccionados en su carpeta de parches y el aviso de licencia. AdrenoTools/libadrenotools y drivers no se incluyen como bibliotecas.
- Shirai91/nx2android: fuente upstream inspeccionada para documentar el presenter Vulkan de *Dark Souls: Remastered* y su rectángulo de entrada. Este repositorio solo enlaza un commit público; no copia ni redistribuye código, APK, bibliotecas, assets o datos del juego. Verifica licencia y condiciones upstream antes de reutilizar código.
- Khronos Vulkan Guide: referencia externa enlazada para describir los límites de `robustBufferAccess`; no se copia su documentación al repositorio.
- zFitness/gow3_android: port externo de *God of War III*; este repo no contiene su APK, assets ni código fuente.
- Apktool, Android SDK Build Tools, ADB, FFmpeg y REA: herramientas externas sujetas a sus licencias.

Consulte la licencia y términos del componente original antes de modificar o distribuir cualquier APK.
