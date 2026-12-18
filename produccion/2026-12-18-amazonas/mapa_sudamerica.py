# genera tools/3d/models/_sudamerica.js (Natural Earth 1:10m vía npm world-atlas en /tmp/wa/package): continente simplificado + detalle en la triple frontera Leticia–Santa Rosa–Tabatinga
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
    return unary_union([Polygon(ring(p[0])).buffer(0) for p in P if len(ring(p[0]))>=4])
G={g['properties']['name']:geom(g) for g in T['objects']['countries']['geometries'] if g.get('type')}; out={}
for n in ['Colombia','Peru','Brazil','Ecuador','Venezuela','Bolivia','Chile','Argentina','Paraguay','Uruguay','Guyana','Suriname','France','Panama']:
    g=G[n].intersection(box(-82.5,-56,-34,13)); b=box(-74.5,-6.5,-67.5,-1.5)
    g=unary_union([g.difference(b).simplify(.07),g.intersection(b).simplify(.004)]).buffer(.002)
    out[n]=[[(round(x,3),round(y,3)) for x,y in p.exterior.coords] for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.area>.12]; print(n,len(out[n]),sum(map(len,out[n])))
open('../../tools/3d/models/_sudamerica.js','w').write('// contornos lon/lat (Natural Earth 1:10m, dominio público)\nexport const GEO = '+json.dumps(out,separators=(',',':'))+';\n')
