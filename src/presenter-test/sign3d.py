import bpy,json,sys,math
cfg=json.loads(sys.argv[1]); U=100.
S=json.load(open('sign.json')); g=S['gbox']; x0,x1=g[0],429.6; y0,y1=g[1],g[3]
k=cfg['w']/(x1-x0); cx,cy=cfg['cx'],cfg['cy']; mx,my=(x0+x1)/2,(y0+y1)/2; PX,PY=540,640
def P(p): return ((cx+(p[0]-mx)*k-PX)/U, -(cy+(p[1]-my)*k-PY)/U)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.samples=cfg.get('spp',96); sc.cycles.use_denoising=True; sc.render.resolution_x=1080; sc.render.resolution_y=1920
sc.render.resolution_percentage=cfg.get('pct',100); sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
def lin(c): return tuple((v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for v in c)
def mat(n,c,metal=0,rough=.4,emit=0,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Specular IOR Level'].default_value=.25; b.inputs['Base Color'].default_value=(*lin(c),1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=(*lin(c),1); b.inputs['Emission Strength'].default_value=emit
    return m
hexc=lambda h: tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
wall=mat('wall',(.80,.80,.80),rough=.95)
side=mat('side',hexc(cfg.get('side','C9CCD2')),metal=.85,rough=.32)
navy=mat('navy',hexc('0A1130'),rough=.6); vio=mat('vio',hexc('5B2EE0'),rough=.6); vside=mat('vside',hexc(cfg.get('vside','C9CCD2')),metal=.85,rough=.32)
halo=mat('halo',hexc('FFE9C8'),emit=cfg.get('halo',0)) if cfg.get('halo') else None
halog=mat('halog',hexc('E9DCFF'),emit=cfg.get('halog',1.2))
# globe front: the logo's own gradient
gt=mat('globe',(1,1,1),rough=.6); nt=gt.node_tree; tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=bpy.data.images.load(cfg['dir']+'/globe_tex.png'); tx.image.alpha_mode='CHANNEL_PACKED'; tx.extension='EXTEND'
geo=nt.nodes.new('ShaderNodeNewGeometry'); mp=nt.nodes.new('ShaderNodeMapping'); a=P((g[0],g[3])); b=P((g[2],g[1])); w,h=b[0]-a[0],b[1]-a[1]
sep=nt.nodes.new('ShaderNodeSeparateXYZ'); com=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(geo.outputs['Position'],sep.inputs[0])
for i,(ax,o,l) in enumerate((('X',a[0],w),('Z',a[1],h))):
    m1=nt.nodes.new('ShaderNodeMapRange'); m1.inputs['From Min'].default_value=o; m1.inputs['From Max'].default_value=o+l; nt.links.new(sep.outputs[ax],m1.inputs['Value']); nt.links.new(m1.outputs['Result'],com.inputs[i])
nt.links.new(com.outputs[0],tx.inputs['Vector']); nt.links.new(tx.outputs['Color'],nt.nodes['Principled BSDF'].inputs['Base Color'])
gs=mat('gs',hexc('3A16A8'),rough=.45)
sign=[]
def extr(name,polys,off,depth,front,sidem,bev=0.):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=depth/2/U; c.bevel_depth=bev/U; c.bevel_resolution=2; c.offset=-bev/U
    for p in polys:
        s=c.splines.new('POLY'); s.points.add(len(p)-1); s.use_cyclic_u=True
        for i,q in enumerate(p): v=P(q); s.points[i].co=(v[0],v[1],0,1)
    o=bpy.data.objects.new(name,c); sc.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,-(off+depth/2)/U,0)
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); ob=bpy.data.objects.new(name,me); sc.collection.objects.link(ob); ob.rotation_euler=(math.pi/2,0,0); ob.location=(0,-(off+depth/2)/U,0)
    me.materials.clear(); me.materials.append(front); me.materials.append(sidem)
    for f in me.polygons: f.material_index=0 if f.normal.z>.9 else 1; f.use_smooth=False
    sign.append(ob)
off=cfg.get('off',9)
for i,o in enumerate(S['globe']):
    extr('g%d'%i,o['p'],off,cfg.get('dg',8),gt,gs)
    if halo: extr('hg%d'%i,o['p'],off-3,2,halog,halog)
for i,t in enumerate(S['text']):
    big=t['b'][3]<90; extr('t%d'%i,t['p'],off,cfg.get('dt',30) if big else cfg.get('ds',9),navy if big else vio,side if big else vside)
    if halo and big: extr('h%d'%i,t['p'],off-3,2,halo,halo)
bpy.ops.mesh.primitive_plane_add(size=200,rotation=(math.pi/2,0,0)); wl=bpy.context.object; wl.data.materials.append(wall)
D=cfg.get('D',1700)/U; cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
co.location=(0,-D,0); co.rotation_euler=(math.pi/2,0,0); cam.sensor_fit='VERTICAL'; cam.sensor_height=24; cam.lens=24*D/19.2; cam.shift_y=-320/1920; cam.shift_x=0
def area(loc,tgt,size,e,col):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc
    from mathutils import Vector; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
c0=P((mx,my)); T=(c0[0],0,c0[1])
area((c0[0]-13,-9,c0[1]+5),T,cfg.get('lsize',4),cfg.get('key',1500),(1,.98,.95))
area((c0[0]+1,-6,c0[1]+9),T,cfg.get('tsize',1.6),cfg.get('top',500),(1,.95,.87))
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); wd.node_tree.nodes['Background'].inputs[1].default_value=cfg.get('amb',.45)
def r(n): sc.render.filepath=cfg['dir']+'/'+n; bpy.ops.render.render(write_still=True)
bx=[(cx-cfg['w']/2-70)/1080,(cx+cfg['w']/2+70)/1080,1-(cy+(y1-y0)*k/2+90)/1920,1-(cy-(y1-y0)*k/2-70)/1920]
sc.render.use_border=True; sc.render.use_crop_to_border=False; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=[max(0,min(1,v)) for v in bx]
r('r1.png')
for o in sign:o.hide_render=True
r('r0.png')
for o in sign:o.hide_render=False
wl.hide_render=True; sc.render.film_transparent=True; sc.cycles.samples=32; r('ra.png')
