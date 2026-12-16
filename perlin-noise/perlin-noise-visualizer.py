import sys

import numpy as np
import moderngl
import pygame
from PIL import Image
from perlin_shader import PerlinNoiseShader, Smoothstep, VectorDistribution

def can_texture_be_displayed(tex_width, tex_height):
    '''
    Check if texture is smaller or equal to screen size
    returns bool
    '''
    infoObject = pygame.display.Info()
    return infoObject.current_h >= tex_height and infoObject.current_w >= tex_width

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


WIDTH = 800
HEIGHT = 600

if(len(sys.argv) == 3):
    WIDTH = int(sys.argv[1])
    HEIGHT = int(sys.argv[2])

pygame.init()

if not can_texture_be_displayed(WIDTH, HEIGHT):
    print("screen size is too big for this monitor")
    sys.exit(1)

clock = pygame.time.Clock()
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.OPENGL | pygame.DOUBLEBUF)
ctx = moderngl.create_context()

perlin_1 = PerlinNoiseShader(ctx,vector_distribution=VectorDistribution.ORIGINAL, smoothstep_func=Smoothstep.CUBIC)
perlin_2 = PerlinNoiseShader(ctx,vector_distribution=VectorDistribution.ORIGINAL, smoothstep_func=Smoothstep.QUINTIC)
perlin_3 = PerlinNoiseShader(ctx,vector_distribution=VectorDistribution.EQUAL, smoothstep_func=Smoothstep.CUBIC)
perlin_4 = PerlinNoiseShader(ctx,vector_distribution=VectorDistribution.EQUAL, smoothstep_func=Smoothstep.QUINTIC)
perlinNoiseShaderList = [perlin_1, perlin_2, perlin_3, perlin_4]
active_perlin_ver = 3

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
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                img_data = Image.frombytes('RGB', (WIDTH, HEIGHT), ctx.screen.read())
                img_flipped = img_data.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                img_flipped.save('perlin-visualizer.png')
                print("saved texture as \"perlin-visualizer.png\"")
            if event.key == pygame.K_1:
                active_perlin_ver = 0
            if event.key == pygame.K_2:
                active_perlin_ver = 1
            if event.key == pygame.K_3:
                active_perlin_ver = 2
            if event.key == pygame.K_4:
                active_perlin_ver = 3

    
    mouse_offset = drag_mouse(0,previous_mouse_pos)
    rotation += drag_mouse(2,previous_mouse_pos)[1]
    #rotation += time/60
   
    uv_offset[0] += mouse_offset[0];
    uv_offset[1] -= mouse_offset[1];

    # update shader variables
    perlinNoiseShaderList[active_perlin_ver].rotation = rotation/180*np.pi;
    perlinNoiseShaderList[active_perlin_ver].resolution = [WIDTH,HEIGHT];
    perlinNoiseShaderList[active_perlin_ver].chunk_size = chunk_size;
    perlinNoiseShaderList[active_perlin_ver].uv_offset = uv_offset;

    perlinNoiseShaderList[active_perlin_ver].render()

    pygame.display.flip()

    clock.tick(60)
    
    # Set data for previous frame
    previous_mouse_pos = pygame.mouse.get_pos()

