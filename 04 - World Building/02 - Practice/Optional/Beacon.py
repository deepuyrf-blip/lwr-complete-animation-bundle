"""Beacon Yard | Raunak Yadav. Creates a new scene. No disk or network access."""
import bpy
from mathutils import Vector
from math import radians
s=bpy.data.scenes.new('Beacon Yard')
if bpy.context.window:
    bpy.context.window.scene=s
s.render.resolution_x=1080
s.render.resolution_y=1920
s.render.resolution_percentage=100
s.unit_settings.system='METRIC'
s.world=bpy.data.worlds.new('Dusk')
s.world.color=(0.21,0.31,0.5)
palette={}
for name,col in [('Sea',(0.025,0.22,0.27)),('Slate',(0.07,0.13,0.18)),('Clay',(0.64,0.135,0.04)),('Mint',(0.34,0.70,0.58)),('Ivory',(0.94,0.79,0.52)),('Signal',(1.0,0.49,0.035))]:
    m=bpy.data.materials.new(name)
    m.diffuse_color=(*col,1)
    m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=m.diffuse_color
    bs.inputs['Roughness'].default_value=0.23 if name=='Sea' else 0.64
    palette[name]=m
def obj(n,data,loc):
    ob=bpy.data.objects.new(n,data)
    s.collection.objects.link(ob)
    ob.location=loc
    return ob
def block(n,p,d,mat):
    mesh=bpy.data.meshes.new(n)
    mesh.from_pydata([(x*d[0]/2,y*d[1]/2,z*d[2]/2) for z in [-1,1] for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    mesh.update()
    ob=obj(n,mesh,p)
    mesh.materials.append(palette[mat])
    b=ob.modifiers.new('Soft edges','BEVEL')
    b.width=min(.025,min(d)/8)
    b.segments=2
    return ob
block('Harbour',(0,16,-.68),(100,100,.16),'Sea')
block('Pier',(0,3,-.24),(5,14,.48),'Slate')
for i in range(28):
    block('Deck plank',(0,-3.75+i*.5,.035),(4.98,.486,.07),'Ivory' if i%3 else 'Mint')
for side in [-1,1]:
    for i in range(6):
        block('Post',(side*2.27,-2.4+i*2.3,.57),(.22,.22,1),'Slate')
        block('Cap',(side*2.27,-2.4+i*2.3,1.12),(.27,.27,.1),'Signal')
for i in range(6):
    block('Beacon band',(0,8,.57+i),(1.3,1.3,1),'Ivory' if i%2 else 'Clay')
block('Balcony',(0,8,6.16),(2.0,2.0,.18),'Slate')
block('Lamp',(0,8,6.8),(1.22,1.22,1.1),'Signal')
block('Roof',(0,8,7.45),(1.86,1.86,.2),'Slate')
for x in [-1.75,1.75]:
    block('Crate',(x,1,.67),(1.2,1.2,1.2),'Clay')
    for y in [.7,1.3]:
        block('Strap',(x,y,.67),(1.21,.064,1.21),'Slate')
marker=obj('Scale guide',None,(.6,2.8,.07))
marker.empty_display_type='PLAIN_AXES'
for name,loc,size,mat in [('Coat',(0,0,1.0),(.51,.34,.78),'Signal'),('Head',(0,0,1.56),(.31,.33,.32),'Slate'),('Leg L',(-.14,0,.305),(.17,.23,.61),'Slate'),('Leg R',(.14,0,.305),(.17,.23,.61),'Slate')]:
    block(name,loc,size,mat).parent=marker
for name,pos,goal,lens in [('Arrival',(0,-6,1.55),(0,4,2.55),39),('Survey',(4,-10,12),(0,3,1.5),31)]:
    cam=obj(name,bpy.data.cameras.new(name),pos)
    cam.data.lens=lens
    cam.rotation_euler=(Vector(goal)-cam.location).to_track_quat('-Z','Y').to_euler()
    if name=='Arrival':s.camera=cam
sun=obj('Late sun',bpy.data.lights.new('Late sun','SUN'),(-2,-4,10))
sun.data.energy=3
sun.data.angle=radians(6)
sun.rotation_euler=(radians(32),radians(-31),radians(-10))
for area in bpy.context.screen.areas if bpy.context.screen else []:
    if area.type=='VIEW_3D':
        area.spaces.active.region_3d.view_perspective='CAMERA'
        area.spaces.active.shading.color_type='MATERIAL'
