# Halo 4: distinguir salida SBS de estéreo real

El prototipo local observado de XNative mapea el cuadro de color completo a dos mitades. Sirve para estudiar cobertura y alineación, pero ambas mitades proceden de una cámara y pueden verse como una pantalla plana. La variante descrita no acredita profundidad, seguimiento ni una APK funcional de VR.

Si un planeta, material o geometría aparece en la versión normal y falta en SBS, compara la misma escena y el mismo checkpoint antes del presentador. Comprueba shaders y variantes HDR, recursos y caché cargada por cada build; después revisa el muestreo y las coordenadas de cada ojo. Un caché grande no repara un binding incorrecto. No mezcles cachés de otra versión.

Para avanzar, rastrea la cámara del motor y sus matrices para dos vistas, o expón el depth del mismo frame al presentador para un piloto 2.5D. Verifica oclusiones, HUD, sincronización, shader compilado y fusión física. Conserva el modo normal y registra las limitaciones de cada ruta. Sigue [el procedimiento común](vr-sbs-shinecon-reproducible-method.md).
