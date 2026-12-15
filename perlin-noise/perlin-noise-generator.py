from perlin_shader import PerlinNoiseShader, Smoothstep, VectorDistribution
from PIL import Image
import moderngl
import sys

width = 512
height = 512
chunk_size = 32
uv_offset = (0.0, 0.0)
rotation = 0
file_name = "perlin-generator-out.png"

if len(sys.argv) >= 4:
    width = int(sys.argv[1])
    height = int(sys.argv[2])
    chunk_size = float(sys.argv[3])

if len(sys.argv) >= 6:
    uv_offset = (float(sys.argv[4]), float(sys.argv[5]))

if len(sys.argv) >= 7:
    rotation = float(sys.argv[6])

if len(sys.argv) >= 8:
    file_name = sys.argv[7]

ctx = moderngl.create_context(standalone=True)
perlin_noise = PerlinNoiseShader(
    ctx,
    vector_distribution=VectorDistribution.EQUAL,
    smoothstep_func=Smoothstep.QUINTIC,
)

image = ctx.texture((width, height), 4)
framebuffer = ctx.framebuffer(color_attachments=[image])

perlin_noise.resolution = (width, height)
perlin_noise.chunk_size = chunk_size
perlin_noise.uv_offset = uv_offset
perlin_noise.rotation = rotation

framebuffer.use()
framebuffer.clear(0.0,0.0,0.0,1.0)
perlin_noise.render()

img_data = Image.frombytes('RGBA', (width, height), image.read())
img_flipped = img_data.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
img_flipped.save(file_name)
