# Resident Evil 7 Recompiled: SBS 2.5D en Magic V2 y Shinecon

Corte documental: 2026-12-11. Este caso registra el prototipo experimental de Resident Evil 7 Recompiled que el usuario probó con el HONOR Magic V2 y un visor Shinecon de segunda generación.

## Resultado y lenguaje de evidencia

El usuario informó que la experiencia final se veía hermosa, inmersiva y claramente diferente al juego normal, con separación de imagen que logró fusionar al usar el visor. La imagen se debe describir técnicamente como SBS por reproyección de profundidad 2.5D. El log muestra una fuente monocular y un compositor que escribe dos regiones; no demuestra dos cámaras de juego independientes, geometría oculta, 6DoF ni medición instrumental de comodidad.

El usuario pidió además un pequeño ajuste hacia fuera porque el recorrido mecánico de la perilla del visor llegó a un extremo. La build expone un ajuste de alignment horizontal por software. No trates el valor de pantalla como milímetros de IPD ni asumas que izquierda física equivale al signo negativo del shader.

## Implementación observada

Checkout local project-biohazard, rama experimental codex/re7-recomp-stereo-vr, con commit base b822ba4b680470fefb3efa787ab2ed18e1f4beaf. En el corte, los cambios SBS están locales y sin commit en ese checkout. No presentes el commit base como si incluyera esos cambios.

- El juego entrega un color de ancho completo y una textura de depth seleccionada.
- gfx/hp_d3d11.cpp prepara copia de color y depth, recursos de salida y parámetros; ejecuta el compositor al final de Present.
- gfx/dxvk/shaders/re7_stereo_sbs.ps.hlsl linealiza el depth, calcula inverse depth, aplica foco y limita la disparidad por ojo. Mapea el viewport de color y depth por separado para admitir recortes distintos.
- android/app/src/main/java/ch/plum/re7recomp/Launcher.java muestra controles persistentes de SBS, depth, sharpness y alignment.
- android/app/src/main/java/ch/plum/re7recomp/Re7Activity.java transmite los ajustes a la capa nativa como variables W64_RE7_VR_*.
- runtime/src/re7_stereo.c contiene instrumentación para descubrir la cadena de render; el resultado aceptado que se describe aquí usa el modo de entrada mono reproyectada, no el replay geométrico.

## Perfil confirmado en el log del proceso

La línea del runtime observada fue:

~~~text
[re7-vr] full-frame depth SBS active: output=1920x1080 depth=1280x720 baseline=38 focus=60 cap=23 align=-2.0px sharp=0.35 reverseZ=0 colorU=0.000+1.000*u colorV=0.000+1.000*v depthU=0.000+1.000*u depthV=0.000+1.000*v depthViewport=0
[re7-vr] SBS pair composed at final Present (... mode=mono, buffer=0 size=1920x1080)
~~~

Los valores dicen que el frame fuente era 1920×1080 y el depth 1280×720. Con el control de profundidad a 95%, los defaults del shader 40 px de baseline y 24 px de cap producen aproximadamente 38 y 23 px. El foco observado fue 60, alignment -2 px, sharpening 0.35 y reverse-Z apagado. La UI permite depth 90/95/100%, sharpness 0/20/35/50% y alignment -8..+8 px; negativo separa la distribución de las vistas hacia fuera. Estos números pertenecen a esa build y esa calibración del teléfono/visor.

El mismo log confirmó pares SBS en Present. En gameplay registró lecturas puntuales de 28–35 FPS durante ese tramo. No es un promedio de sesión ni una promesa de FPS estable; tampoco se debe confundir con los Hz del panel.

## Ajuste óptico con la perilla Shinecon

1. Conserva un perfil de software que ya fusiona.
2. Coloca el teléfono a la distancia normal del visor y ajusta primero la posición mecánica/IPD que permita el hardware.
3. Si la perilla llega al tope y la imagen solo necesita una corrección horizontal pequeña, cambia alignment en pasos de 1 px.
4. En esta build, alignment negativo desplaza los ojos hacia fuera. El rango permitido es -8 a +8 px; el valor logueado fue -2 px.
5. Repite con una escena fija que tenga un detalle cercano, uno medio y uno lejano. Cambia solo alignment; deja baseline, foco, eye order y máscara constantes.
6. Si aparecen dos imágenes separadas, vuelve al último alignment que fusionaba. No aumentes baseline para corregir un error de centro óptico.
7. Registra por separado la posición física de la perilla y el valor del slider. Ninguno revela una medida clínica o exacta del IPD.

La apertura de máscara puede reducir negro en esquinas, pero no debe usarse para corregir alineación. El sharpening puede dar una impresión de borde más nítido, pero no arregla disparity, depth incorrecto o una vista cruzada.

## Reproducción y evidencia

1. Revisa el [método SBS transversal](../../../docs/vr-sbs-shinecon-reproducible-method.md), el commit real y los diffs locales del checkout autorizado.
2. Guarda el APK original, datos, saves y preferencias. Instala el clon con su firma existente; no borres datos para cambiar el package.
3. Abre una escena 2D de control, guarda una captura y confirma que la app llega a gameplay antes de activar SBS.
4. Habilita SBS en el clon; confirma en el log del mismo PID full-frame depth SBS active y SBS pair composed at final Present. Comprueba dimensiones y el depth que realmente se usa.
5. Captura el ID de display activo y revisa la salida SBS en el teléfono. Esa captura verifica el empaquetado, no la fusión por sí sola.
6. Pide al usuario probar la misma escena dentro del visor. Registra el resultado como reporte perceptual, no como medida objetiva.
7. Mide FPS y frametime del juego por una ventana estable y conserva el renderer/driver en campos aparte.
8. Para rollback, desactiva SBS en los ajustes del clon o instala el último APK conocido; conserva los saves.

## Límites y procedencia

El código SBS examinado está en un árbol local modificado basado en XHYN-PH/project-biohazard, no en el commit público base. La documentación describe el comportamiento y los logs disponibles, pero no distribuye el patch ni afirma que clonar el upstream limpio reproduzca el APK experimental. No subas al repo la APK, recursos del juego, drivers, partidas, logs privados o capturas protegidas. Conserva la licencia upstream al preparar una futura publicación del código.
