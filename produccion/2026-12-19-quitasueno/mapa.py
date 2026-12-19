# genera tools/3d/models/_caribe.js (Natural Earth 1:10m vía npm world-atlas en /tmp/wa/package)
import json
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
T=json.load(open('/tmp/wa/package/countries-10m.json')); sc,tr=T['transform']['scale'],T['transform']['translate']; arcs=[]
for a in T['arcs']:
    x=y=0;o=[]
    for d in a: x+=d[0];y+=d[1];o.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
    arcs.append(o)
def ring(r):
    o=[]
    for i in r:
        p=arcs[i] if i>=0 else arcs[~i][::-1]; o+=p[1:] if o else p
    return o
def geom(g):
    P=[g['arcs']] if g['type']=='Polygon' else g['arcs']
    return unary_union([Polygon(ring(p[0]),[ring(h) for h in p[1:] if len(ring(h))>=4]).buffer(0) for p in P if len(ring(p[0]))>=4])
G={g['properties']['name']:geom(g) for g in T['objects']['countries']['geometries'] if g.get('type')}; out={}
for n,k in [('Nicaragua','NI'),('Honduras','HN'),('Costa Rica','CR'),('Panama','PA'),('Colombia','CO'),('El Salvador','SV'),('Guatemala','GT'),('Venezuela','VE'),('Jamaica','JM')]:
    g=G[n].intersection(box(-92,1,-70,19)).simplify(.02)
    out[k]=[[(round(x,3),round(y,3)) for x,y in p.exterior.coords] for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.area>.02]; print(n,len(out[k]),sum(map(len,out[k])))
land=unary_union([G[n] for n in ['Nicaragua','Costa Rica','Honduras','Panama']]).buffer(.03)
# zona esquemática de Nicaragua al este del meridiano 82 (línea de la CIJ de 2012; el extremo este y el sur son aproximados)
pts=[(-81.493,13.776),(-81.767,13.519),(-81.773,13.054),(-81.990,12.837),(-82.124,12.125),(-81.966,12.001),(-81.638,12.198),(-81.475,12.198),(-81.246,12.4026)]
Z=Polygon([(-82,15.0),(-79.6,15.6),(-79.5,13.776)]+pts+[(-79.9,12.4026),(-80.2,11.2),(-82,11.0)])
import math
print('Z',Z.is_valid,Z.area*111.2*111.2*math.cos(math.radians(13.4)))
full=Polygon([(-84.5,15.0),(-82,15.0),(-79.6,15.6),(-79.5,13.776)]+pts+[(-79.9,12.4026),(-80.2,11.2),(-82,11.0),(-84.5,10.95)]).difference(land)
full=max(full.geoms,key=lambda q:q.area) if hasattr(full,'geoms') else full; full=full.simplify(.012)
out['Z']=[[(round(x,3),round(y,3)) for x,y in full.exterior.coords]]; print('Zona',len(out['Z'][0]))
open('../../tools/3d/models/_caribe.js','w').write('// contornos lon/lat (Natural Earth 1:10m, dominio público). Z = zona marítima de Nicaragua según la CIJ (2012), esquemática\nexport const GEO = '+json.dumps(out,separators=(',',':'))+';\n')
