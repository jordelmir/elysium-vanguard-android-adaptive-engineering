# Componentes y marcas de terceros

Los [parches locales](patches/README.md) contienen modificaciones de texto sobre proyectos externos. Conservan el `base_commit`, el SHA-256 en `manifest.json` y los avisos de licencia disponibles en cada carpeta. La licencia MIT del material original de este repositorio **no sustituye** las licencias ni términos de componentes de terceros. Revisa siempre el diff y el repositorio upstream antes de redistribuir.

## Paquetes de parches incluidos (`patches/`)

| Carpeta | Upstream de referencia | Licencia / aviso incluido | Notas |
|---|---|---|---|
| `doom-2016` | `Desm0nt/doom-port` (`2729e0f`) | `patches/doom-2016/LICENSE` (GPL-3.0) | Diff seleccionado de Android, Vulkan y SGSR2; no incluye bibliotecas ni drivers AdrenoTools |
| `doom-eternal` | `Desm0nt/doom-eternal-port` (`a0ddd9f`) | `patches/doom-eternal/LICENSE` (GPL-3.0) y `LICENSE-MIT` | Diff seleccionado de captura de profundidad, presentador y shader compute |
| `halo4` | `Jauidev/halo4recomp` (`a21711a5`) | `patches/halo4/LICENSE` (GPL-3.0) | Diff seleccionado de presentador y traducción de shaders; revisar avisos anidados |
| `re2` | `zwaetschge/resident-evil-2-android` (`5dae050`) | `patches/re2/LICENSE` (MIT) y `THIRD_PARTY_NOTICES.md` | Diff seleccionado de DXVK, clon y puente de datos |
| `ghosts` | `yassinsolim/ghosts-recomp` (`96e50ad`) | `patches/ghosts/LICENSE` (GPL-3.0) | Diff seleccionado de Vulkan, profundidad y sharpen; conservar avisos AMD aplicables |

## Otros componentes y marcas referenciados

- Juegos, marcas y activos comerciales (Resident Evil, DOOM, Halo, Gears of War, God of War, Elden Ring, Cyberpunk 2077, Call of Duty, etc.): pertenecen a sus respectivos titulares y no se redistribuyen.
- APKs base, ejecutables de juego, datos/ROMFS/ISOs, partidas y claves de firma: no incluidos en el historial Git.
- Turnip V38 parcheado y bibliotecas/drivers AdrenoTools: no incluidos.
- LSFG-Android: proyecto independiente con licencia propia; no incluido.
- `Lossless.dll` y shaders extraídos de juegos comerciales: no incluidos. Los ejemplos en `examples/stereo/` son GLSL independiente de referencia.
- Xenia Canary y sus parches de juego: solo enlaces a documentación pública.
- `Shirai91/nx2android`: inspeccionado como referencia pública para *Dark Souls: Remastered*; no se copia código ni activos.
- `zFitness/gow3_android`: port externo referenciado en la documentación; sin APK ni código en el historial Git.
- `XHYN-PH/project-biohazard` y `0xm3trix/elden-native`: referencias documentadas; sin activos ni binarios en Git.
- Khronos Vulkan Guide: referencia externa enlazada; no se copia su documentación.
- Apktool, Android SDK Build Tools, ADB, `glslangValidator`, `spirv-val`, FFmpeg y REA: herramientas externas sujetas a sus propias licencias.

Consulta siempre la licencia y términos del componente original antes de modificar o distribuir cualquier APK o parche.
