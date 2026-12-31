# Inventario de trabajos y límites de reproducción

Este inventario conecta las guías con los árboles de desarrollo observados en el Mac. No sustituye a los repositorios de cada port ni contiene sus binarios. Un checkout local puede tener cambios sin confirmar: guarda el diff y su procedencia antes de intentar reproducirlo. Los estados siguientes describen la inspección de esta sesión, no la disponibilidad de una Release nueva.

Los diffs seleccionados de DOOM, DOOM Eternal, Halo 4, RE2 y Ghosts están en [parches locales](../patches/README.md), con commit base, hash y avisos. Incluyen solo rutas seleccionadas; revisa los límites antes de construir.

| Proyecto local | Base Git observada | Trabajo y límite |
|---|---|---|
| DOOM Mobile | `Desm0nt/doom-port` `2729e0f` | Árbol con cambios en Android, Vulkan y variantes SGSR2 normal/HDR; helper de build SBS local. Sigue el [caso DOOM](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/skills/android-foldable-game-media/references/doom-2016-sbs-stereo-magic-v2.md) y recompila los includes antes de la biblioteca. |
| DOOM Eternal | `Desm0nt/doom-eternal-port` `a0ddd9f` | Cambios locales en presentador y captura de profundidad, shader compute y helper para perfiles SBS/3D/3D Max. Consulta [el caso](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/docs/doom-eternal-magic-v2.md). El árbol modificado no equivale al commit base. |
| RE7 | `XHYN-PH/project-biohazard` `b822ba4` | Checkout local identificado; para geometría, profundidad y calibración usa [la referencia RE7](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/skills/android-foldable-game-media/references/re7-stereo-vr-shinecon-magic-v2.md). Las Release documentadas tienen su propia procedencia; no infieras que ese checkout limpio reproduce por sí solo todos los parches. |
| RE2 | `zwaetschge/resident-evil-2-android` `5dae050` | Cambios locales de clon, puente de datos y presentador DXVK. [El piloto](re2-piloto-local.md) distingue profundidad, fallback y bloqueo de datos. |
| Halo 4 | `Jauidev/halo4recomp` `a21711a5` | Hay cambios locales en traducción, presentador y caché. El [prototipo SBS](halo4-sbs-limites.md) duplica color y no demuestra estéreo geométrico. |
| Call of Duty: Ghosts | `yassinsolim/ghosts-recomp` `96e50ad` | Cambios locales en presentador Vulkan, depth y sharpen; fuente e include generado deben coincidir. Este inventario no acredita gameplay o fusión. |
| Elden Native | `0xm3trix/elden-native` `75ea1b8` | Checkout de trabajo identificado; no se verificó aquí un resultado VR de gameplay. Identifica el renderer y su perfil antes de trasladar ajustes. |

Las referencias de DOOM, DOOM Eternal y RE7 tienen [fichas de publicación](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/docs/releases/README.md). Para otros casos como Call of Duty: Advanced Warfare, Zelda, Cyberpunk o un reproductor de video, este inventario no identifica un parche reproducible. Recupera el árbol exacto y su diff antes de atribuirles una implementación. Un reporte de fusión del usuario es evidencia perceptual, no prueba de dos cámaras o seguimiento.

## Transferir el trabajo a otra IA

1. Obtén el commit base y los parches autorizados de la build concreta. Revisa submódulos y licencias; no supongas que el remoto contiene cambios locales.
2. Sigue [creación de APK](creacion-apk-y-estereo.md), [reparación de shaders](reparacion-shaders.md) y [calibración SBS](vr-sbs-shinecon-reproducible-method.md). Conserva una build normal como referencia visual.
3. Registra en local la receta exacta, dependencias, diff, SHA-256 y configuración. No publiques datos del juego, claves ni logs privados. Usa [la plantilla](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/blob/main/templates/stereo-evidence.yaml) para cada iteración.
4. Comprueba instalación, proceso, escena, renderer, entrada y visor por separado. Si faltan código o evidencias, marca el caso pendiente en vez de inventar valores.
