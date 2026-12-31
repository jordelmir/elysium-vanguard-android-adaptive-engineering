# Referencia de composición SBS 2.5D

`fullscreen.vert` genera un triángulo de pantalla sin vertex buffer. `reproject.frag` divide la salida en dos ojos y desplaza el muestreo del color según la profundidad. Es una referencia GLSL para Vulkan, no una integración de un juego ni un runtime VR.

## Contrato del host

- Dibuja tres vértices sobre un viewport de ancho par que cubra la salida. Comprueba la orientación de UV y el orden de ojos con marcadores. El shader espera UV de 0 a 1 sobre el cuadro visible.
- En set 0, binding 0 es un `sampler2D` de color y binding 1 un `sampler2D` de profundidad de la misma cámara y frame. Configura formatos y layouts compatibles; enlaza una textura válida en binding 1 incluso cuando no haya depth utilizable.
- Binding 2 es un UBO `std140` con dos `vec4` de 32 bits: `tuning=(foco, ganancia_px, limite_px, alineacion_px)` y `control=(depth_valido, reverse_z, ancho_salida_px, reservado)`. El foco usa profundidad normalizada tras invertir reverse-Z; no representa metros. Usa cero en `depth_valido` si no puedes asociar color y profundidad.
- Ajusta barreras, sincronización, espacio de color, recursos por frame y recreación del swapchain en el host. La referencia no corrige lentes, rellena oclusiones ni separa el HUD. Un fallback sin profundidad da dos imágenes planas; la alineación configurada aún se aplica.
- El shader desplaza muestras en píxeles de cada ojo. Valida signo y escala con objetos cercanos y lejanos antes de aumentar ganancia. La profundidad de un depth buffer no es lineal en distancia; la fórmula depende de la proyección y requiere calibración.

Compila cada etapa con `tools/compile_shader.py` desde la raíz del repo y el target Vulkan que use el host. La validación SPIR-V no comprueba la integración ni la fusión óptica. Consulta [la guía de integración](../../references/creacion-apk-y-estereo.md) y [el método de calibración](../../references/vr-sbs-shinecon-reproducible-method.md).
