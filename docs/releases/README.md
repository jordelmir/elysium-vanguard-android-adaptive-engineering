# Releases experimentales SBS/VR

Las APKs se distribuyen exclusivamente como artefactos de GitHub Release para mantener el historial Git libre de binarios. Ninguna Release contiene juegos, ROMFS, ISOs, ejecutables comerciales, claves ni partidas. Son prototipos comunitarios firmados con clave de depuración; verifica siempre el `SHA256SUMS.txt` y las notas propias de cada Release antes de instalar.

## Releases principales (no marcadas como pre-release)

| Título / build | Fecha | Tag | Artefactos clave | Estado de evidencia |
|---|---|---|---|---|
| Resident Evil 7 Recompiled v0.4.16 | 2026-12-25 | [`re7-sbs-v0.4.16-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/re7-sbs-v0.4.16-2026-12-25) | APK, `re7-sbs-v0.4.16-source.patch`, `GUIA-DE-USO.md`, `PROVENANCE.txt`, `SHA256SUMS.txt` | Sustituye a `v0.4.15`; confirmar pruebas en dispositivo en las notas de la Release |
| Gears of War 3 Recompiled v1.0.0-sbs.4 | 2026-12-26 | [`gears3-sbs-v1.0.0-sbs.4-2026-12-26`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/gears3-sbs-v1.0.0-sbs.4-2026-12-26) | APK, `SOURCE-DELTA.patch`, `BUILD-INFO.txt`, `SOURCE-BASE.txt`, `SHA256SUMS.txt` | Confirmar pruebas de runtime y fusión en visor en la propia Release |
| Halo 4 SBS visor build v1.2.0 | 2026-12-27 | [`halo4-sbs-v1.2.0-2026-12-26`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/halo4-sbs-v1.2.0-2026-12-26) | APK, `SOURCE-DELTA.patch`, `BUILD-INFO.txt`, `SOURCE-BASE.txt`, `SHA256SUMS.txt` | Ver [límites del prototipo Halo 4](../halo4-sbs-limites.md): no equivale a estéreo geométrico de dos cámaras |

## Pre-releases experimentales (2026-12-25)

| Título / build | Tag | Artefactos clave | Notas / límites |
|---|---|---|---|
| DOOM Mobile SBS VR v0.5.8 | [`doom-sbs-v0.5.8-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-sbs-v0.5.8-2026-12-25) | APK, `SOURCE-DELTA.patch`, `SOURCE-BASE.txt`, `SHA256SUMS.txt` | Revisar guía de la Release; no asume fusión universal |
| DOOM Eternal SBS 3D Max v0.1.1 | [`doom-eternal-sbs-v0.1.1-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-eternal-sbs-v0.1.1-2026-12-25) | APK (~22 MB), `SOURCE-DELTA.patch`, `SOURCE-BASE.txt`, `SHA256SUMS.txt` | Comparte cadena `v0.1.1` con la Release anterior (~13 MB); distinguir siempre por **tag y SHA-256** |
| Resident Evil 2 Shared Clone v0.3.8 | [`re2-sbs-v0.3.8-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/re2-sbs-v0.3.8-2026-12-25) | APK, `SOURCE-DELTA.patch`, `SOURCE-BASE.txt`, `THIRD-PARTY-NOTICES.txt`, `SHA256SUMS.txt` | Ver [piloto local RE2](../re2-piloto-local.md) para requisitos de datos y límites |
| God of War III Bionic SBS VR v3.0.0 | [`god-of-war-iii-vr-sbs-v3.0.0-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/god-of-war-iii-vr-sbs-v3.0.0-2026-12-25) | APK, `SOURCE-DELTA.patch`, `SOURCE-BASE.txt`, `THIRD-PARTY-NOTICES.txt`, `SHA256SUMS.txt` | Pre-release experimental; validar en dispositivo |
| Elden Native VR SBS v0.31-preview | [`elden-native-vr-sbs-v0.31-preview-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/elden-native-vr-sbs-v0.31-preview-2026-12-25) | APK, `SOURCE-BASE.txt`, `LICENSE.txt`, `SHA256SUMS.txt` | **Sin `SOURCE-DELTA.patch` ni `PROVENANCE.txt`** adjuntos en la Release |
| Cyberpunk 2077 CyPort VR SBS v0.1.261 | [`cyport-vr-sbs-v0.1.261-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/cyport-vr-sbs-v0.1.261-2026-12-25) | APK, `SOURCE-DELTA.patch`, `SOURCE-BASE.txt`, `THIRD-PARTY-NOTICES.txt`, `SHA256SUMS.txt` | Pre-release experimental; validar en dispositivo |
| Call of Duty: Ghosts VR SBS v0.1.8 | [`cod-ghosts-vr-sbs-v0.1.8-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/cod-ghosts-vr-sbs-v0.1.8-2026-12-25) | APK, `SOURCE-DELTA.patch`, `SOURCE-BASE.txt`, `SHA256SUMS.txt` | Pre-release experimental; validar shader activo y runtime |
| Call of Duty: Advanced Warfare VR SBS v0.1.9 | [`advanced-warfare-vr-sbs-v0.1.9-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/advanced-warfare-vr-sbs-v0.1.9-2026-12-25) | APK, `SOURCE-DELTA.patch`, `SOURCE-BASE.txt`, `SHA256SUMS.txt` | Pre-release experimental; validar en dispositivo |
| Asterwake VR SBS v0.1-bringup | [`asterwake-vr-sbs-v0.1-bringup-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/asterwake-vr-sbs-v0.1-bringup-2026-12-25) | APK, `SOURCE-DELTA.patch`, `SOURCE-BASE.txt`, `SHA256SUMS.txt` | Bring-up inicial experimental |
| YouTube VR SBS setup (solo documentación) | [`youtube-vr-sbs-setup-2026-12-25`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/youtube-vr-sbs-setup-2026-12-25) | `YouTube-VR-SBS-setup.md` | No incluye APK |

## Pre-releases históricas documentadas (2026-12-10 / 2026-12-11)

| Caso | Build | Tag | Ficha local | Estado de evidencia |
|---|---|---|---|---|
| DOOM (2016) / DOOM Mobile | v12, perfil SBS | [`doom-sbs-v12-2026-12-10`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-sbs-v12-2026-12-10) | [doom-2016-sbs-v12.md](doom-2016-sbs-v12.md) | Instalación y parámetros verificados; fusión física v12 y FPS sostenidos no verificados |
| DOOM Eternal Mobile | v0.1.1, perfil 3D MAX (~13 MB) | [`doom-eternal-sbs-3dmax-v0.1.1-2026-12-11`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-eternal-sbs-3dmax-v0.1.1-2026-12-11) | [doom-eternal-sbs-3dmax-v0.1.1.md](doom-eternal-sbs-3dmax-v0.1.1.md) | Relieve/fusión reportados por usuario; sin medición sostenida de FPS repetida para esta publicación |
| Resident Evil 7 Recompiled | v0.4.15, perfil SBS | [`re7-sbs-v0.4.15-2026-12-11`](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/re7-sbs-v0.4.15-2026-12-11) | [re7-sbs-v0.4.15.md](re7-sbs-v0.4.15.md) | Experiencia inmersiva reportada por usuario; sustituida por `v0.4.16` |

## Antes de instalar

1. Lee la guía incluida en la Release y `PROVENANCE.txt`/`BUILD-INFO.txt`; verifica el SHA-256 del APK.
2. Instala solo en Android ARM64 y conserva el APK original junto con una copia de datos y guardados antes de probar un clon.
3. Aporta tus propios archivos del juego obtenidos legalmente. Los APKs publicados no contienen datos comerciales.
4. Los paquetes usan firmas de depuración. Android puede bloquear actualizaciones encima de otra clave; no desinstales una app existente si necesitas sus datos.
5. Verifica la misma escena en el visor. Un log de compositor SBS no prueba por sí solo fusión binocular, comodidad, FPS sostenidos ni seguimiento 6DoF.

Consulta también el [método reproducible SBS/VR](../vr-sbs-shinecon-reproducible-method.md) y la [skill de publicación en GitHub Releases](../../skills/android-apk-github-release/SKILL.md).
