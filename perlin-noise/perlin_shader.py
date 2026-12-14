from array import array
from enum import IntEnum

import moderngl

class Smoothstep(IntEnum):
    CUBIC = 0
    QUINTIC = 1

class VectorDistribution(IntEnum):
    ORIGINAL = 0
    EQUAL = 1

class PerlinNoiseShader():
    
    def __init__(self, ctx, vector_distribution = VectorDistribution.EQUAL, smoothstep_func = Smoothstep.QUINTIC, uv_offset = [0,0], resolution = [50,50], chunk_size = 10, rotation = 0):
        self.ctx = ctx
        self._vector_distribution_type = vector_distribution
        self._smoothstep_function_type = smoothstep_func
        self.vert_shader = self.generate_vertex_shader()
        self.frag_shader = self.generate_fragment_shader()
        self.program = self.ctx.program(vertex_shader=self.vert_shader, fragment_shader=self.frag_shader)
        self.quad_buffer = self.ctx.buffer(data=PerlinNoiseShader.get_quad_buffer())
        self.render_object = self.ctx.vertex_array(self.program, [(self.quad_buffer, '2f 2f', 'vert', 'texcoord')])
        self.uv_offset = uv_offset
        self.resolution = resolution
        self.chunk_size = chunk_size
        self.rotation = rotation

    def __str__(self):
        return f"VectorDistribution = {self.vector_distribution_type}, Smoothstep = {self.smoothstep_function_type}, uv_offset = {self.uv_offset}, resolution = {self.resolution}, chunk_size = {self.chunk_size}, rotation = {self.rotation}"

    def __repr__(self):
        return f"PerlinNoiseShader({self.ctx}, {self.vector_distribution_type}, {self.smoothstep_function_type}, {self.uv_offset}, {self.resolution}, {self.chunk_size}, {self.rotation})"

    def generate_vertex_shader(self):
        vertex_sahder = '''
            #version 330 core
     
            in vec2 vert;
            in vec2 texcoord;
            out vec2 uv;
         
            void main() {
                uv = texcoord;
                gl_Position = vec4(vert, 0.0, 1.0);
            }
        '''

        return vertex_sahder

    def generate_fragment_shader(self):
        frag_shader = '''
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
         
                     
            '''
        frag_shader += self.get_vector_distribution_function()
        frag_shader += self.get_smoothstep_function()
        frag_shader += ''' 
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


        return frag_shader

    @staticmethod
    def get_quad_buffer():
        return array('f', [
        # position (x,y), uv cordinates (x,y)
            -1.0,  1.0,  0.0,  1.0, 
             1.0,  1.0,  1.0,  1.0,
            -1.0, -1.0,  0.0,  0.0,
             1.0, -1.0,  1.0,  0.0,
        ])        

    def get_smoothstep_function(self):
        if self.smoothstep_function_type == Smoothstep.CUBIC:
            return '''
            //Source: https://iquilezles.org/articles/smoothsteps/
            float interpolator(float x)
            {
                //Cubic polynomial
                return x*x*(3.0-2.0*x);
            }
            '''
        elif self.smoothstep_function_type == Smoothstep.QUINTIC:
            return '''
            //Source: https://iquilezles.org/articles/smoothsteps/
            float interpolator(float x)
            {
                //Quintic polynomial
                return x*x*x*(x*(x*6.0-15.0)+10.0);
            }
            '''
        else:
            raise ValueError("Invalid Smoothstep type")
    

    def get_vector_distribution_function(self):
        if self.vector_distribution_type == VectorDistribution.ORIGINAL:
            return '''
            vec2 get_gradient_vector(uvec2 uv)
            {
                vec2 v = uvec2_to_vec2(pcg2d(uv)) * 2.0 - 1.0;
                v = normalize(v);
                return rotate(v, rotation);
            }
            '''
        elif self.vector_distribution_type == VectorDistribution.EQUAL:
            return '''
            vec2 get_gradient_vector(uvec2 uv)
            {
                vec2 v = vec2(1.0,0.0);
                return rotate(v,6.28318530718 * uvec2_to_vec2(pcg2d(uv)).x + rotation);
            }
            '''
        else:
            raise ValueError("Invalid VectorDistribution type")

    def render(self):
        self.render_object.render(mode=moderngl.TRIANGLE_STRIP)


    @property
    def uv_offset(self):
       return self._uv_offset

    @uv_offset.setter
    def uv_offset(self, value):
        self._uv_offset = value
        self.program['uv_offset'] = value

    @property
    def resolution(self):
       return self._resolution

    @resolution.setter
    def resolution(self, value):
        self._resolution = value
        self.program['resolution'] = value

    @property
    def chunk_size(self):
       return self._chunk_size

    @chunk_size.setter
    def chunk_size(self, value):
        self._chunk_size = value
        self.program['chunk_size'] = value

    @property
    def rotation(self):
       return self._rotation

    @rotation.setter
    def rotation(self, value):
        self._rotation = value
        self.program['rotation'] = value

    @property
    def vector_distribution_type(self):
        return self._vector_distribution_type

    @property
    def smoothstep_function_type(self):
        return self._smoothstep_function_type

