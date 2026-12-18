# genera tools/3d/models/_cuba.js (contornos 1:10m, Natural Earth vía npm world-atlas en /tmp/wa/package)
import json, math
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
G={g['properties']['name']:geom(g) for g in T['objects']['countries']['geometries'] if g.get('type')}
print([n for n in G if 'uba' in n or 'uant' in n or 'USNB' in n]); out={}
for n in ['Cuba','USNB Guantanamo Bay','Haiti','Dominican Rep.','Jamaica','United States of America','Bahamas']:
    if n not in G: print('falta',n); continue
    g=G[n].intersection(box(-86,17.4,-70,26.6)); b=box(-75.7,19.6,-74.6,20.4)
    g=unary_union([g.difference(b).simplify(.010),g.intersection(b).simplify(.0008)]).buffer(.0004) if n=='Cuba' else g.simplify(.0005 if 'USNB' in n else .012); print(n,G[n].bounds,g.area)
    out[n]=[[(round(x,4),round(y,4)) for x,y in p.exterior.coords] for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.area>(.0001 if 'USNB' in n else .004)]; print(len(out[n]),sum(map(len,out[n])))
open('../../tools/3d/models/_cuba.js','w').write('// contornos lon/lat (Natural Earth 1:10m, dominio público)\nexport const GEO = '+json.dumps(out,separators=(',',':'))+';\n')
