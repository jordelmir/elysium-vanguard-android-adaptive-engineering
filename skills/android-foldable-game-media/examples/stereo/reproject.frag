#version 450

// Reference compositor. Draw over the entire SBS output. Both inputs describe
// the same monoscopic frame. This is 2.5D reprojection, not a second camera.
layout(location = 0) in vec2 uv;
layout(location = 0) out vec4 out_color;
layout(set = 0, binding = 0) uniform sampler2D scene_color;
layout(set = 0, binding = 1) uniform sampler2D scene_depth;
layout(std140, set = 0, binding = 2) uniform Stereo {
    // x: focus in forward-Z [0,1]; y: gain in pixels per unit depth;
    // z: max shift per eye in pixels; w: alignment shift per eye in pixels.
    vec4 tuning;
    // x: depth valid (1); y: reverse-Z (1); z: output width; w: reserved.
    vec4 control;
} stereo;

void main() {
    bool right_eye = uv.x >= 0.5;
    vec2 eye_uv = vec2(fract(uv.x * 2.0), clamp(uv.y, 0.0, 1.0));
    float eye_width = max(stereo.control.z * 0.5, 1.0);
    float shift_px = 0.0;
    if (stereo.control.x > 0.5) {
        float depth = texture(scene_depth, eye_uv).r;
        if (stereo.control.y > 0.5) depth = 1.0 - depth;
        // Treat clear depth as background; invalid values get no depth shift.
        if (depth >= 0.0 && depth < 0.9999) {
            float cap = max(stereo.tuning.z, 0.0);
            shift_px = clamp((stereo.tuning.x - depth) * stereo.tuning.y, -cap, cap);
        }
    }
    // Positive shift moves a near feature toward the nose in each eye.
    shift_px += stereo.tuning.w;
    float sample_shift = (right_eye ? 1.0 : -1.0) * shift_px / eye_width;
    // Fade at the sampled edge to avoid stretching a single edge texel.
    float room = sample_shift > 0.0 ? 1.0 - eye_uv.x : eye_uv.x;
    float fade = smoothstep(0.0, max(2.0 * abs(sample_shift), 1.0 / eye_width), room);
    vec2 sample_uv = vec2(clamp(eye_uv.x + sample_shift * fade, 0.0, 1.0), eye_uv.y);
    out_color = texture(scene_color, sample_uv);
}
