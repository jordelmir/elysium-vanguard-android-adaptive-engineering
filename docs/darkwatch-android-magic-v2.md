# Darkwatch Android en HONOR Magic V2: registro de caso por verificar

## Estado

Este documento sustituye un borrador que afirmaba un parche funcional de pantalla completa sin conservar el APK parcheado, una comparación reproducible, el script de modificación ni evidencia runtime. La afirmación no se puede verificar con los artefactos locales disponibles. El caso queda **incompleto y no verificado**; no uses sus conclusiones como una receta.

## Arquitectura identificada en la fuente pública

El [repositorio upstream de Darkwatch Android](https://github.com/CowKillers/darkwatch-android) describe una app Android nativa basada en recompilación estática del juego Xbox original, dibujada con Vulkan y basada en XboxXBERecomp. No es XQEmu ni un emulador Xbox genérico. El upstream indica que no incluye XBE, ISO, archivos del juego ni APK; requiere que cada usuario provea su propio disco/ISO. La versión/build instalada durante la observación local no está identificada, así que no se debe transferir automáticamente el estado actual de upstream a ese APK.

## Registro de la observación local

| Campo | Dato reportado en el borrador |
|---|---|
| Dispositivo | HONOR Magic V2, interior desplegado |
| Display | 2344 × 2156 |
| Paquete | com.cowkillers.darkwatch |
| Biblioteca nombrada | libmain.so |
| Síntoma | Letterbox dentro de una superficie que aparentemente ocupaba el panel |
| Resultado alegado | Un cambio al rectángulo de destino habría eliminado las bandas |

La ruta de almacenamiento, tamaño del ISO, build exacta, hash del APK y hash de la biblioteca no cuentan con evidencia reproducible incorporada. Los árboles de descompilación locales son datos de trabajo y están excluidos de Git. Las dos copias locales de libmain.so dieron el mismo SHA-256; eso solo indica que esas dos copias son iguales entre sí y no demuestra que una incluya un parche. No hay una APK parcheada ni un registro del proceso que permita probar el resultado.

## Cómo cerrar el caso sin afectar datos

1. Registra la versión instalada y obtiene el APK de la fuente legítima usada para instalarlo. Calcula SHA-256 del APK y de libmain.so.
2. Confirma la arquitectura con README/código de esa misma revisión; revisa actividad, ventana, superficie Vulkan y rectángulo final del blit antes de buscar un parche.
3. Conserva original, progreso y archivos de juego. Usa el importador/selector de archivos del port o el acceso de almacenamiento documentado por la app; no cambies permisos de forma global ni muevas datos privados fuera del contenedor de la app.
4. Compara una escena fija antes/después. Registra display y orientación, márgenes de píxeles, viewport, resolución del cuadro fuente, estado del proceso y build. Comprueba menús y gameplay, además del tacto.
5. Implementa cambios únicamente para la revisión cuya biblioteca se inspeccionó. Si no se cuenta con una fuente de build reproducible, usa un clon independiente con rollback; nunca sustituyas ni borres la instalación original para saltar una incompatibilidad de firma.
6. Publica solo análisis y código original que la licencia permita. Mantén ISO, XBE, APK, bibliotecas extraídas, certificados, saves, capturas del juego y logs privados fuera del repositorio.
7. Marca el arreglo como verificado solo al enlazar una comparación de hashes, parche/diff reproducible y verificación runtime. Hasta entonces, deja el resultado como hipótesis pendiente.

## Próxima evidencia necesaria

- Identidad de la APK y revisión upstream correspondiente.
- Hash del APK base y de la biblioteca analizada; hash distinto o diff que pruebe qué cambió.
- Cambios de viewport/blit revisados contra el código de esa revisión.
- Captura local de la misma escena antes/después con dimensiones verificadas.
- Evidencia de cold start, menú, gameplay y tacto.
- Confirmación de que los datos de juego y guardado permanecen accesibles.

## Fuentes

- [Darkwatch Android upstream](https://github.com/CowKillers/darkwatch-android)
- [Caso 20 y registro de evidencia](../skills/android-foldable-game-media/references/case-study.md)
