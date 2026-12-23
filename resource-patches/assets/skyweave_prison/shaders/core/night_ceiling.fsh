#version 150

in vec3 skyRay;
out vec4 fragColor;

float sampleCell(vec2 cell) {
    vec3 p = fract(vec3(cell.xyx) * vec3(0.1031, 0.11369, 0.13787));
    p += dot(p, p.yzx + 19.19);
    return fract((p.x + p.y) * p.z);
}

float stars(vec2 plane, float scale) {
    vec2 p = plane * scale;
    vec2 cell = floor(p);
    float seed = sampleCell(cell);
    vec2 offset = vec2(sampleCell(cell + 23.0), sampleCell(cell - 17.0)) * 0.60 + 0.20;
    vec2 d = abs(fract(p) - offset);
    float radius = 0.028 + 0.044 * seed;
    float pixel = max(0.002, length(fwidth(p)) * 0.4);
    float shine = 1.0 - smoothstep(radius - pixel, radius + pixel, max(d.x, d.y));
    return shine * smoothstep(0.82, 1.0, seed) * min(1.0, radius / pixel);
}

void main() {
    vec3 ray = normalize(skyRay);
    vec2 plane = ray.xz / (1.0 + max(ray.y, 0.0));
    vec3 night = mix(vec3(0.095, 0.135, 0.225), vec3(0.014, 0.024, 0.067),
                     smoothstep(0.0, 0.88, ray.y));
    night += vec3(0.009, 0.012, 0.023) * exp(-9.0 * abs(plane.x + plane.y * 0.55 - 0.07));
    night += vec3(0.60, 0.73, 1.0) * stars(plane, 94.0);
    night += vec3(0.92, 0.90, 0.82) * stars(plane + 0.5, 47.0);

    // Fixed midnight, with a small square moon directly overhead.
    float edge = max(abs(plane.x), abs(plane.y));
    float pixel = max(fwidth(edge), 0.00001);
    float moon = 1.0 - smoothstep(0.034 - pixel, 0.034 + pixel, edge);
    float detail = sampleCell(floor(plane * 118.0));
    night += vec3(0.10, 0.15, 0.24) * exp(-21.0 * length(plane));
    fragColor = vec4(mix(night, vec3(0.88, 0.92, 1.0) * (0.82 + 0.18 * detail), moon), 1.0);
}
