# Elysium Vanguard Android Adaptive Engineering

Métodos reproducibles para diagnosticar y adaptar juegos, ports y reproductores de video en Android plegables. El equipo de referencia es el HONOR Magic V2, con prioridad en el panel interior desplegado.

El repositorio reúne casos de *Resident Evil 7*, *Halo 2*, *Sekiro*, *Left 4 Dead 2*, *Need for Speed: Most Wanted* (2012), *Just Cause 2*, *PES 6*, *Gears of War* en un port Android derivado de Xenia, *God of War II* en un wrapper ARMSX2/Catonix, *God of War III*, *Zelda: Breath of the Wild Recompiled*, DOOM Mobile (*DOOM* 2016) con SBS por reproyección de profundidad, *DOOM Eternal* con ajuste nativo de viewport y un prototipo SBS separado, y *Resident Evil 7 Recompiled* con composición SBS 2.5D. La guía distingue la fusión reportada por el usuario del log de SBS activo, y no presenta estos métodos como render estéreo nativo ni como 6DoF. También cubre *Dark Souls: Remastered* en un presenter Vulkan nativo, clones de YouTube, un análisis no verificado de una publicación sobre *The Last of Us Remastered* para Android y tareas de USB/almacenamiento. Distingue entre cambios configurados, APKs instalados, comportamiento medido y resultados reportados por el usuario. También registra una observación de *God of War Collection* en VitaRT, con el costo geométrico de Stretch explícito, y un caso de *Darkwatch Android* cuya arquitectura se corrigió y cuya afirmación de pantalla completa sigue pendiente de verificación.

## Crear y reproducir una adaptación

Empieza por la [guía de creación de APK y estéreo](docs/creacion-apk-y-estereo.md). Incluye decisiones de arquitectura, compilación, firma, salida SBS, límites de profundidad y aceptación en el visor. Para defectos de render consulta [reparación de shaders](docs/reparacion-shaders.md); para ajustes globales del Fold6, [configuración y reversión](docs/fold6-ajustes-de-sesion.md).

El código de referencia está en [examples/stereo](examples/stereo/). Las herramientas [build_android_variant.py](tools/build_android_variant.py), [compile_shader.py](tools/compile_shader.py) y [android_session_settings.py](tools/android_session_settings.py) registran o aplican operaciones acotadas. La captura local está en [capture_render_state.py](tools/capture_render_state.py) y el diagnóstico de Termux en [fold6-doctor.sh](tools/fold6-doctor.sh). El shader es una referencia de reproyección 2.5D: necesita integración en el presentador del port.

Para recuperar cambios locales concretos, consulta los [parches de referencia y sus commits base](patches/README.md). Incluyen manifiestos de integridad y avisos de licencia; no equivalen a builds verificadas.

## Qué contiene

- Un método de diagnóstico por capas para actividad, ventana, superficie, viewport, controles y contenido.
- Un enrutador para agentes de IA que selecciona el flujo correcto según arquitectura y síntoma, con un registro estructurado de evidencia y puertas explícitas para considerar un caso terminado.
- Una guía específica para puertos recompilados que colocan el letterbox dentro del presentador nativo, incluido el significado real de `present_letterbox=false`.
- Un procedimiento versionado para diagnosticar barras en emuladores PS2 Android y elegir el ajuste de aspecto con su alcance, persistencia y costo geométrico.
- Un caso de presenter Vulkan nativo que limita `Stretch` a un title ID, sincroniza el rectángulo táctil con el blit y distingue la pantalla completa de FOV, driver activo y FPS sostenidos.
- Procedimientos para crear clones Android firmados por separado, importar datos propios y preservar la app original.
- Guías para mapear entrada táctil después de un cambio de escala o recorte.
- Separación entre FPS del juego, límite configurado, refresco del panel y cuadros generados.
- Una guía de diagnóstico gráfico reproducible para modelos negros, geometría ausente, texturas erróneas, flicker y fallos de renderer; incluye evidencia A/B y límites para comprobar drivers.
- Un auditor estático en Python estándar para revisar renderer/hooks, ABI ELF y SHA-256 dentro de APKs sin extraerlos. La salida no afirma que un driver se haya cargado.
- Casos de estudio en formato técnico con resultados, límites y evidencia disponible.
- Una receta específica de DOOM Mobile v0.4.9: ratio dinámico desde `WindowMetrics` para quitar el letterbox 4:3 en el panel interior, con límite de prueba del driver y de FPS.
- Un caso separado de DOOM Eternal: extender el selector Android para enviar al renderer un ratio calculado desde la superficie interior del Magic V2, sin alterar el motor nativo ni el APK original.
- Un parche Smali acotado para el caso concreto de RE7; no es un adaptador universal.
- Un procedimiento de laboratorio transversal para SBS 2.5D en DOOM (2016), DOOM Eternal y RE7: asociación color-depth, signo por ojo, temporalidad, máscara, alineación óptica, log de runtime y prueba física con Shinecon. No lo confunde con estéreo geométrico de dos cámaras.

Los agentes que trabajen en este checkout deben comenzar por [AGENTS.md](AGENTS.md), que enruta automáticamente a la skill y a la matriz apropiadas.

La carpeta [`skills/android-foldable-game-media/`](skills/android-foldable-game-media/) también es un paquete importable de skill: incluye su `SKILL.md`, referencias, guía de errores gráficos, plantillas y auditor APK dentro de la misma carpeta. Sus referencias externas usan enlaces públicos al repo.

## Alcance y derechos

Este repositorio no guarda APKs ni ejecutables en el historial Git. **No contiene ISOs, datos del juego, saves, drivers, `Lossless.dll`, claves de firma ni capturas con contenido protegido.** Para reproducir el caso DOOM SBS, el APK experimental v12 se distribuye como artefacto de una [Release](https://github.com/jordelmir/elysium-vanguard-android-adaptive-engineering/releases/tag/doom-sbs-v12-2026-12-10), junto con su SHA-256, procedencia y parche de código fuente aplicable al commit upstream indicado. No incluye archivos del juego. Cada persona debe usar copias que tenga derecho a modificar y respetar las licencias del juego, el port y las herramientas.

Los tres prototipos SBS/VR descritos en esta guía tienen una ficha de uso y evidencia en [`docs/releases/`](docs/releases/). Sus APKs están adjuntas a Releases de GitHub, separadas del historial del repositorio. Son builds experimentales firmadas con clave de depuración; revisa los avisos de firma, compatibilidad, datos propios y límites antes de instalar. Ninguna Release distribuye juegos, ROMFS, ejecutables de PC, claves, partidas ni archivos de instalación comerciales.

La adaptación de escala siempre tiene un costo cuando la imagen y el panel tienen relaciones distintas: `Fit` conserva el cuadro completo y deja espacio libre; `Cover` ocupa el área pero recorta; `Stretch` ocupa el área y deforma. El método registra cuál se usó y verifica la entrada táctil por separado.

## Documentación

- [Inventario de proyectos y estado de evidencia](docs/estado-de-proyectos.md)
- [Informe técnico de casos y método reproducible](skills/android-foldable-game-media/references/case-study.md)
- [Skill para agentes de IA](skills/android-foldable-game-media/SKILL.md)
- [Matriz de decisión por arquitectura](skills/android-foldable-game-media/references/decision-matrix.md)
- [Registro YAML de evidencia](templates/evidence-record.yaml)
- [Plantilla de informe de sesión](templates/run-report.md)
- [Plantilla de evidencia de estéreo SBS/VR](templates/stereo-evidence.yaml)
- [Guía de letterbox en ports Xenia/ReX](docs/ports-recompilados-letterbox.md)
- [Caso de Dark Souls Remastered en el presenter Vulkan del Magic V2](docs/dark-souls-remastered-magic-v2.md)
- [Caso de God of War II en ARMSX2/Catonix](docs/god-of-war-ii-armsx2-magic-v2.md)
- [Runbook de aspecto para emuladores PS2 Android](skills/android-foldable-game-media/references/ps2-emulator-aspect-ratio.md)
- [Caso técnico DOOM Mobile en Magic V2](docs/doom-mobile-magic-v2.md)
- [DOOM 2016 SBS en Magic V2 y visor Shinecon: método, perfiles y evidencia](skills/android-foldable-game-media/references/doom-2016-sbs-stereo-magic-v2.md)
- [Método SBS/VR reproducible para DOOM (2016), DOOM Eternal y RE7](docs/vr-sbs-shinecon-reproducible-method.md)
- [Guías de usuario y Releases experimentales SBS/VR](docs/releases/README.md)
- [Publicar y verificar APKs en GitHub Releases](skills/android-apk-github-release/SKILL.md)
- [Caso RE7 SBS 2.5D y ajuste óptico Shinecon](skills/android-foldable-game-media/references/re7-stereo-vr-shinecon-magic-v2.md)
- [Plantilla de evidencia para ensayos SBS/VR](templates/stereo-evidence.yaml)
- [Caso técnico DOOM Eternal en Magic V2: viewport y SBS](docs/doom-eternal-magic-v2.md)
- [God of War Collection en VitaRT: observación de Stretch y límites](docs/god-of-war-collection-vitart-magic-v2.md)
- [Darkwatch Android: registro técnico pendiente de verificar](docs/darkwatch-android-magic-v2.md)
- [Diagnóstico reproducible de errores gráficos](docs/diagnostico-de-errores-graficos.md)
- [Auditor estático de renderer/hooks en APK](tools/audit_android_renderer_apk.py)
- [Arquitectura y diagnóstico de RE7](docs/arquitectura-y-diagnostico.md)
- [Reproducción desde un APK propio](docs/reproduccion.md)
- [Experimentos y evidencia de RE7](docs/resultados-y-evidencia.md)
- [Evaluación de LSFG-Android](docs/generacion-de-cuadros.md)
- [Fuentes y herramientas](docs/fuentes-y-herramientas.md)
- [Distribución y límites](docs/distribucion-y-limites.md)

## Caso de RE7

El parche de RE7 cambia una transformación de vista de `contain` a `cover` y alinea el mapeo táctil de esa versión del port. El script [tools/patch_viewport.py](tools/patch_viewport.py) comprueba sus anclajes y se detiene si no encuentra la estructura esperada.

~~~mermaid
flowchart LR
    A[APK autorizado] --> B[Identificar actividad, superficie y viewport]
    B --> C[Elegir Fit, Cover o Stretch]
    C --> D[Aplicar cambio aislado en un clon]
    D --> E[Transformar entrada táctil de forma coherente]
    E --> F[Comparar la misma escena y revisar logs]
    F --> G[Registrar evidencia y límites]
~~~

Para reproducir el caso RE7, sigue [la guía específica](docs/reproduccion.md). Para los demás títulos, primero lee el informe de casos: sus loaders, datos, drivers y límites no son intercambiables.
