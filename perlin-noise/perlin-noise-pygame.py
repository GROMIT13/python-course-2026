from array import array
import sys

import numpy as np
import moderngl
import pygame
from pygame.locals import *

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.OPENGL | pygame.DOUBLEBUF)
display = pygame.Surface((WIDTH, HEIGHT))
ctx = moderngl.create_context()

clock = pygame .time.Clock()

quad_buffer = ctx.buffer(data=array('f', [
    # position (x,y), uv cordinates (x,y)
    -1.0,  1.0,  0.0,  1.0, 
     1.0,  1.0,  1.0,  1.0,
    -1.0, -1.0,  0.0,  0.0,
     1.0, -1.0,  1.0,  0.0,
]))

vert_shader = '''
#version 330 core

in vec2 vert;
in vec2 texcoord;
out vec2 uv;

void main() {
    uv = texcoord;
    gl_Position = vec4(vert, 0.0, 1.0);
}
'''

frag_shdaer = '''
#version 330 core

uniform float rotation;
uniform vec2 uv_offset;
uniform vec2 resolution;
uniform float chunk_size;

in vec2 uv;
out vec4 f_color;

//Source: https://www.shadertoy.com/view/XlGcRh
uvec2 pcg2d(uvec2 v)
{
    v = v * 1664525u + 1013904223u;
    v.x += v.y * 1664525u;
    v.y += v.x * 1664525u;
    v = v ^ (v>>16u);
    v.x += v.y * 1664525u;
    v.y += v.x * 1664525u;
    v = v ^ (v>>16u);
    return v;
}

vec2 rotate(vec2 v, float a) {
	float s = sin(a);
	float c = cos(a);
	mat2 m = mat2(c, s, -s, c);
	return m * v;
}

vec2 uvec2_to_vec2(uvec2 v) {
    return vec2(v) / vec2(float(0xFFFFFFFFu),float(0xFFFFFFFFu));
}

vec2 get_gradient_vector(uvec2 uv){
    //vec2 v = uvec2_to_vec2(pcg2d(uv)) * 2.0 - 1.0;
    //v = normalize(v);
    //return rotate(v, 0.0);
    vec2 v = vec2(1.0,0.0);
    return rotate(v,6.28318530718 * uvec2_to_vec2(pcg2d(uv)).x + rotation);
}

//Source: https://iquilezles.org/articles/smoothsteps/
float interpolator(float x)
{
    //Quartic polynomial
    //return x*x*(3.0-2.0*x);
    //Quintic polynomial
    return x*x*x*(x*(x*6.0-15.0)+10.0);
}

void main() {
    vec2 uv = (uv * resolution + uv_offset) / chunk_size;
    uvec2 uv_int = uvec2(ivec2(floor(uv)));
    vec2 uv_frac = fract(uv);
    //gradient vectors
    vec2 gv00 = get_gradient_vector(uv_int);
    vec2 gv10 = get_gradient_vector(uv_int + uvec2(1u,0u));
    vec2 gv01 = get_gradient_vector(uv_int + uvec2(0u,1u));
    vec2 gv11 = get_gradient_vector(uv_int + uvec2(1u,1u));
    //point vectors
    vec2 pv00 = uv_frac;
    vec2 pv10 = uv_frac - vec2(1.0,0.0);
    vec2 pv01 = uv_frac - vec2(0.0,1.0);
    vec2 pv11 = uv_frac - vec2(1.0,1.0);

    float lerp1 = mix(dot(gv00,pv00),dot(gv10,pv10),interpolator(uv_frac.x));
    float lerp2 = mix(dot(gv01,pv01),dot(gv11,pv11),interpolator(uv_frac.x));
    float lerp3 = mix(lerp1,lerp2,interpolator(uv_frac.y));
    lerp3 = lerp3 * sqrt(2.0) + 1.0;
    lerp3 /= 2.0;    //lerp3 = fract(lerp3);

    f_color = vec4(lerp3, lerp3, lerp3, 1.0);
}
'''

program = ctx.program(vertex_shader=vert_shader, fragment_shader=frag_shdaer)
render_object = ctx.vertex_array(program, [(quad_buffer, '2f 2f', 'vert', 'texcoord')])

def drag_mouse(button_id, previous_pos):
    '''
    function checks if mouse button with given id is pressed
    if button with given id is pressed it returns the vector
    by how many pixels mouse moved in one frame
    if button is not pressed the function retturns [0,0] vector
    '''
    button_seq = pygame.mouse.get_pressed()
    if(button_seq[button_id]):
        mouse_pos = pygame.mouse.get_pos()
        return np.array([previous_pos[0] - mouse_pos[0], previous_pos[1] - mouse_pos[1]])
    return np.array([0,0])


BASE_CHUNK_SIZE = 100

time = 0
uv_offset = np.array([0.0,0.0])
chunk_size = BASE_CHUNK_SIZE
zoom_level = 0
rotation = 0

previous_mouse_pos = pygame.mouse.get_pos()

while True:
    time += 1
    mx, my = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEWHEEL:
            pos = np.array([mx,HEIGHT-my])
            old_chunk_size = BASE_CHUNK_SIZE * (1.1 ** zoom_level)
            zoom_level += event.y;
            chunk_size = BASE_CHUNK_SIZE * (1.1 ** zoom_level)
            uv_offset = (pos + uv_offset) * (chunk_size / old_chunk_size) - pos

    mouse_offset = drag_mouse(0,previous_mouse_pos)
    rotation += drag_mouse(2,previous_mouse_pos)[1]
   
    uv_offset[0] += mouse_offset[0];
    uv_offset[1] -= mouse_offset[1];

    # Load shader variables
    program['rotation'] = rotation/180*np.pi;
    program['resolution'] = [WIDTH,HEIGHT];
    program['chunk_size'] = chunk_size;
    program['uv_offset'] = uv_offset;
    

    render_object.render(mode=moderngl.TRIANGLE_STRIP)

    pygame.display.flip()

    clock.tick(60)
    
    # Set data for previous frame
    previous_mouse_pos = pygame.mouse.get_pos()

