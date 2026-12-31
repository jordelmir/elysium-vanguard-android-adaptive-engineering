# RE2: clon, datos y piloto SBS

En el árbol local inspeccionado hay cambios del launcher, proveedor/cliente de datos compartidos y presentador DXVK. El piloto propone muestrear profundidad y color en el presentador; sin depth válido cae a un plano. No es un render de dos cámaras ni un runtime OpenXR. El reporte local del proyecto señala un bloqueo de acceso a datos privados en la app original; una firma distinta no recibe permisos de firma del original.

Antes de construir, identifica ID, certificado, ubicación legible y autorización sobre los datos. Usa un selector de almacenamiento o una ubicación común permitida si el port lo soporta. Un enlace a una carpeta privada no cambia los permisos. No desinstales el original ni dupliques datos sin comprobar espacio. Revisa el documento y diff del checkout exacto antes de reutilizar la solución.

Para validar el piloto, compara normal y SBS en la misma escena; confirma depth del mismo frame, modo de fallback y orden de ojos en logs. Comprueba gameplay y fusión con el visor por separado. La inspección de código no demuestra que la build actual haya alcanzado gameplay. Consulta [la guía de creación](creacion-apk-y-estereo.md).
