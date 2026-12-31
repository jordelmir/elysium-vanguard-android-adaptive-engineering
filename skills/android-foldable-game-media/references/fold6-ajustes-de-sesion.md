# Ajustes de sesión en Galaxy Z Fold6

En una sesión se observaron las tres escalas de animación en `1.0` después de haberlas configurado a `0.1`. Se restablecieron y se leyeron como `0.1`. También se observaron `min_refresh_rate=120.0`, `peak_refresh_rate=120.0`, `screen_off_timeout=86400000` y ahorro de batería apagado. Son valores guardados; una actualización o política del sistema puede cambiarlos. No se verificó persistencia tras reiniciar.

La pantalla exterior activa reportó 120 Hz en una lectura; la interior estaba apagada. Los límites guardados no garantizan 120 Hz activos en cada app ni 120 FPS de juego. El temporizador de 24 horas no impide apagar manualmente la pantalla y puede aumentar consumo y desgaste del panel.

Termux instalado desde F-Droid ejecutaba como UID de aplicación. El dispositivo tenía arranque verificado y bootloader bloqueado; no había `su` y los controles de frecuencia no eran escribibles. Bash solo mostraba un estado al iniciar. No se desbloquearon ni fijaron relojes CPU/GPU. El modo fijo de rendimiento de Android está destinado a pruebas y no significa frecuencia máxima permanente.

## Aplicar y restaurar

`tools/android_session_settings.py` trabaja sobre un serial ADB explícito. Sin `--apply` solo lee. Con `--apply` guarda primero los valores en un JSON local nuevo y aplica los ajustes solicitados; con `--restore` recupera los valores guardados. No incluye escalas de tamaño/densidad, políticas térmicas ni cambios de red. La opción de 120 Hz y 24 horas es explícita porque aumenta consumo.

~~~sh
adb devices -l
python3 tools/android_session_settings.py --serial SERIAL
python3 tools/android_session_settings.py --serial SERIAL --apply --animations 0.1 --refresh-120 --screen-hours 24 --snapshot /ruta/local/antes.json
python3 tools/android_session_settings.py --serial SERIAL --restore /ruta/local/antes.json
~~~

Usa el serial actual; el puerto inalámbrico puede cambiar. El script verifica modelo y número de serie de hardware al restaurar. Guarda el JSON fuera de Git. Comprueba el modo activo con `dumpsys display` y la pantalla correcta, y vuelve a leer los ajustes después de reiniciar si necesitas probar persistencia. No instala Termux ni concede permisos adicionales.

## Diagnóstico desde Termux

El script [fold6-doctor.sh](../scripts/fold6-doctor.sh) lee las métricas disponibles sin cambiar el sistema. En Termux ejecútalo con `bash fold6-doctor.sh` después de copiarlo a una carpeta accesible. Los permisos de una app pueden impedir lecturas disponibles desde ADB. El hook de inicio puede invocarlo desde `.bashrc` si el usuario lo desea; no aplica ajustes ni necesita root. En la sesión anterior solo se verificó el mensaje de estado del hook, no la instalación de este nuevo script.
