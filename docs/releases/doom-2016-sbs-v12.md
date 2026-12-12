# DOOM (2016): guía para la Release SBS v12

[Release y descarga](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-sbs-v12-2026-12-10) · [Método técnico y evidencia](../../skills/android-foldable-game-media/references/doom-2016-sbs-stereo-magic-v2.md)

## Qué es

Clon experimental de DOOM Mobile 0.5.8 para Android ARM64, orientado al panel interior del HONOR Magic V2 y a un visor Shinecon en formato side-by-side (SBS). El efecto de profundidad se obtiene reproyectando la imagen con depth disponible en el port; no es render geométrico con dos cámaras, no aporta 6DoF y puede producir artefactos en bordes u objetos con oclusiones.

## Archivos y procedencia

La Release v12 incluye la APK, el parche de fuente GPL, `PROVENANCE.txt`, `SHA256SUMS.txt` y esta guía. El APK contiene el runtime del port y no incluye ROMFS, partidas, claves de consola ni archivos del juego. El paquete es `org.doom.port.magicv2stereo`, versión `0.5.8-stereo`, ABI `arm64-v8a`; está firmado con clave Android Debug y se instala como clon separado.

## Requisitos y preparación

- Android ARM64, API 31 o posterior; el resultado observado se refiere al panel interior desplegado del HONOR Magic V2.
- Copia propia del juego de Nintendo Switch y su actualización v262144, preparada siguiendo la [guía de instalación upstream](https://github.com/Desm0nt/doom-port/blob/main/docs/INSTALL.md). La persona usuaria debe aportar sus propios archivos y claves; no se incluyen ni se enlazan dumps.
- Espacio para los datos extraídos del juego y las cachés generadas.

## Instalación y uso

1. Descarga `DOOM-Mobile-MagicV2-SBS-v12.apk` y los archivos de procedencia desde la Release enlazada arriba.
2. Verifica `SHA256SUMS.txt` con `shasum -a 256 DOOM-Mobile-MagicV2-SBS-v12.apk` (macOS/Linux) o una herramienta SHA-256 equivalente.
3. Instala el APK desde Android. Al usar un package ID distinto, conserva el port original instalado; no borres sus datos.
4. Prepara tus datos con las instrucciones upstream y colócalos donde el port pueda leerlos. Concede permisos de almacenamiento solo si Android los solicita y el uso coincide con importar esos datos.
5. En los ajustes del clon, activa **Experimental depth-based SBS stereo** y usa el teléfono en horizontal dentro del visor.
6. Para calibrar, activa **Show 3D fusion calibration pattern**. Con el visor puesto, la cruz blanca debe verse como una sola; el punto cian debe quedar delante y el ámbar detrás. Ajusta las ruedas de IPD/foco de Shinecon. Luego apaga el patrón desde los ajustes: la app indica que los cambios de pantalla se aplican al siguiente inicio.
7. Si las vistas del juego no se fusionan cómodamente, baja la intensidad de paralaje y vuelve a centrar las lentes; cambia una variable cada vez. Para diagnóstico, compara la misma escena en 2D y luego SBS con driver y calidad iguales.

## Validación y límites conocidos

El hash del APK local coincide con el asset de la Release y la instalación v12 en HONOR VER-N49 quedó registrada con parámetros de compositor y render en `PROVENANCE.txt`. El usuario confirmó fusión binocular para v11; no se confirmó de forma independiente la fusión física de v12. Una lectura de FPS instantánea no equivale a un benchmark sostenido. La APK es una build experimental de depuración, no una actualización oficial.

Si la instalación da conflicto, no desinstales la app anterior sin respaldo de datos. El APK se firmó con Android Debug; una app existente con el mismo package ID y otra firma no puede actualizarse con esta build.
