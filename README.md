# Elysium Vanguard Android Adaptive Engineering

Métodos reproducibles, herramientas de diagnóstico y paquetes de skills para adaptar juegos, ports, emuladores y reproductores de video en Android plegables (referencia principal: HONOR Magic V2 y registros de sesión en Galaxy Z Fold6).

El repositorio separa explícitamente **configuración guardada**, **APK instalado**, **proceso iniciado**, **escena reproducida**, **evidencia de runtime del mismo proceso**, **FPS renderizados vs. generados** y **reportes del usuario**. Ningún ajuste de un caso se traslada a otro sin inspeccionar la build exacta.

---

## Empezar aquí

- **Agentes de IA:** lee [AGENTS.md](AGENTS.md), que enruta a las skills [android-foldable-game-media](skills/android-foldable-game-media/SKILL.md) y [android-apk-github-release](skills/android-apk-github-release/SKILL.md).
- **Crear o adaptar un APK y salida SBS/3D:** [guía de creación de APK y estéreo](docs/creacion-apk-y-estereo.md).
- **Defectos visuales o de shaders:** [diagnóstico de errores gráficos](docs/diagnostico-de-errores-graficos.md) y [reparación de shaders](docs/reparacion-shaders.md).
- **Estado de árboles locales y evidencia:** [inventario de proyectos](docs/estado-de-proyectos.md).
- **Calibración en visor Shinecon (SBS 2.5D):** [método SBS/VR reproducible](docs/vr-sbs-shinecon-reproducible-method.md).

## Releases activas (APKs fuera de Git)

Este repositorio **no guarda APKs, bibliotecas nativas, ISOs, datos de juego, saves, drivers, `Lossless.dll`, claves de firma ni capturas protegidas** en el historial Git. Los prototipos comunitarios se publican como [GitHub Releases](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases) con checksum `SHA256SUMS.txt`.

Consulta el índice completo de las **16 Releases** (3 principales y 13 pre-releases, incluidas `re7-sbs-v0.4.16`, `halo4-sbs-v1.2.0`, `gears3-sbs-v1.0.0-sbs.4`, `doom-sbs-v0.5.8`, `re2-sbs-v0.3.8`, `god-of-war-iii`, `elden-native`, `cyport`, `cod-ghosts`, `advanced-warfare`, `asterwake` y las históricas): **[docs/releases/README.md](docs/releases/README.md)**.

## Guías por capa y arquitectura

### Estéreo SBS/VR y shaders
- [Método transversal SBS/VR 2.5D para Shinecon](docs/vr-sbs-shinecon-reproducible-method.md)
- [DOOM (2016) SBS en Magic V2](skills/android-foldable-game-media/references/doom-2016-sbs-stereo-magic-v2.md)
- [DOOM Eternal: viewport (`DM_ETERNAL_ASPECT`) y prototipo SBS](docs/doom-eternal-magic-v2.md)
- [Resident Evil 7 Recompiled: SBS 2.5D y óptica Shinecon](skills/android-foldable-game-media/references/re7-stereo-vr-shinecon-magic-v2.md)
- [Resident Evil 2 Shared Clone: piloto local](docs/re2-piloto-local.md)
- [Halo 4 SBS: límites del prototipo actual](docs/halo4-sbs-limites.md)
- [Reparación reproducible de shaders](docs/reparacion-shaders.md)
- [Ejemplos GLSL independientes (`examples/stereo/`)](examples/stereo/README.md)

### Aspecto, letterbox y emuladores/ports
- [Matriz de decisión por arquitectura](skills/android-foldable-game-media/references/decision-matrix.md)
- [Informe técnico completo de casos](skills/android-foldable-game-media/references/case-study.md)
- [Letterbox en puertos recompilados Xenia/ReX](docs/ports-recompilados-letterbox.md)
- [Dark Souls: Remastered en presenter Vulkan nativo](docs/dark-souls-remastered-magic-v2.md)
- [DOOM Mobile v0.4.9: relación de aspecto dinámica](docs/doom-mobile-magic-v2.md)
- [God of War II en ARMSX2/Catonix](docs/god-of-war-ii-armsx2-magic-v2.md) y [runbook PS2](skills/android-foldable-game-media/references/ps2-emulator-aspect-ratio.md)
- [God of War Collection en VitaRT (costo de Stretch)](docs/god-of-war-collection-vitart-magic-v2.md)
- [Darkwatch Android (registro pendiente de verificar)](docs/darkwatch-android-magic-v2.md)

### Caso base RE7 (Winlator/container), rendimiento y sesión
- [Arquitectura y diagnóstico de RE7](docs/arquitectura-y-diagnostico.md)
- [Reproducción desde un APK propio](docs/reproduccion.md)
- [Experimentos y evidencia de RE7](docs/resultados-y-evidencia.md)
- [Evaluación de LSFG-Android (cuadros generados vs. reales)](docs/generacion-de-cuadros.md)
- [Ajustes de sesión y diagnóstico en Galaxy Z Fold6](docs/fold6-ajustes-de-sesion.md)

## Herramientas, parches y plantillas

| Recurso | Propósito |
|---|---|
| [tools/audit_android_renderer_apk.py](tools/audit_android_renderer_apk.py) | Auditor estático de ZIP, ABI ELF, hooks AdrenoTools y SHA-256 sin extraer el APK |
| [tools/patch_viewport.py](tools/patch_viewport.py) | Parche Smali acotado para el caso RE7 (`contain` → `cover` + toque); dry-run por defecto |
| [tools/build_android_variant.py](tools/build_android_variant.py) | Ejecuta Gradle y genera recibo JSON con tamaño y SHA-256 del APK |
| [tools/compile_shader.py](tools/compile_shader.py) | Compila GLSL → SPIR-V con `glslangValidator` y valida con `spirv-val` |
| [tools/capture_render_state.py](tools/capture_render_state.py) | Captura `dumpsys`, logcat del PID y screenshot opcional en carpeta local fuera de Git |
| [tools/android_session_settings.py](tools/android_session_settings.py) | Lee, aplica o restaura animaciones/refresco/timeout por ADB con snapshot reversible |
| [tools/fold6-doctor.sh](tools/fold6-doctor.sh) | Diagnóstico de solo lectura desde Termux/Linux sin root |
| [tools/export_graphics_patches.py](tools/export_graphics_patches.py) | Exporta diffs de texto revisables y `manifest.json` sin tocar los árboles fuente |
| [tools/sync_skill_assets.py](tools/sync_skill_assets.py) | Sincroniza docs, scripts, ejemplos y parches hacia `skills/android-foldable-game-media/` byte a byte |
| [tools/verify_repo.py](tools/verify_repo.py) | Verifica sintaxis, tests unitarios, paridad de `patches/`/`skills/`, SHA-256 y enlaces Markdown |
| [patches/README.md](patches/README.md) | Diffs seleccionados con commit base, `manifest.json` y licencias (`doom-2016`, `doom-eternal`, `halo4`, `re2`, `ghosts`) |
| [templates/](templates/) | Esquemas [evidence-record.yaml](templates/evidence-record.yaml), [stereo-evidence.yaml](templates/stereo-evidence.yaml) y [run-report.md](templates/run-report.md) |

## Flujo de adaptación

~~~mermaid
flowchart LR
    A[APK autorizado] --> B[Identificar actividad, superficie y viewport]
    B --> C[Elegir Fit, Cover o Stretch]
    C --> D[Aplicar cambio aislado en un clon]
    D --> E[Transformar entrada táctil de forma coherente]
    E --> F[Comparar la misma escena y revisar logs]
    F --> G[Registrar evidencia y límites]
~~~

## Verificación local y CI

```sh
python3 tools/verify_repo.py
```

El workflow [.github/workflows/verify.yml](.github/workflows/verify.yml) ejecuta la misma verificación en cada push y pull request a `main`.

## Derechos, fuentes y límites

- [Licencia MIT](LICENSE) — cubre solo el material original de este repositorio.
- [Componentes y marcas de terceros](THIRD_PARTY.md) — avisos de los ports y diffs referenciados.
- [Fuentes y herramientas](docs/fuentes-y-herramientas.md)
- [Distribución y límites](docs/distribucion-y-limites.md)

La adaptación de escala siempre tiene un costo cuando imagen y panel difieren: `Fit` conserva el cuadro y deja bandas; `Cover` llena y recorta; `Stretch` llena y deforma. Documenta siempre cuál se aplicó y prueba el tacto por separado.
