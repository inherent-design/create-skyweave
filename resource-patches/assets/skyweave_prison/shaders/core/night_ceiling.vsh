#version 150

in vec3 Position;
uniform mat4 SkyView;
uniform mat4 SkyProjection;
uniform vec2 SkyPixel;
out vec3 skyRay;

void main() {
    // Vertices are camera-relative in world axes. Perspective interpolation
    // gives the same ray on either side of every chunk and triangle edge.
    skyRay = Position;
    mat4 clip = SkyProjection * SkyView;
    gl_Position = clip * vec4(Position, 1.0);

    // Allow half a pixel of temporal jitter in the backing depth. Transform
    // the horizontal plane into clip space to get its NDC depth gradient.
    // Keep the same bias across a whole plane and never expand its outline.
    vec4 plane = transpose(inverse(clip)) * vec4(0.0, 1.0, 0.0, -Position.y);
    float slope = dot(abs(plane.xy), SkyPixel) / max(abs(plane.z), 0.000001);
    gl_Position.z -= (0.00000024 + min(slope, 0.000002)) * gl_Position.w;
}
