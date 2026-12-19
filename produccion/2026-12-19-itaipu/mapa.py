# genera tools/3d/models/_itaipu.js (Natural Earth 1:10m vía npm world-atlas en /tmp/wa/package)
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
for n,k in [('Paraguay','PY'),('Brazil','BR'),('Argentina','AR'),('Bolivia','BO'),('Uruguay','UY')]:
    g=G[n].intersection(box(-70,-36,-38,-12)).simplify(.02)
    out[k]=[[(round(x,3),round(y,3)) for x,y in p.exterior.coords] for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.area>.02]; print(k,len(out[k]),sum(map(len,out[k])))
e=[(x,y) for x,y in G['Paraguay'].simplify(.02).exterior.coords if -27.35<y<-24.0 and x>-55.95]; e.sort(key=lambda q:-q[1]); print(e[:6],e[-4:],len(e))
east=[q for q in e if q[0]>-54.85 and q[1]>-26.3 or q[1]<=-26.3]
out['R']=[[(-51.5,-20.8),(-52.3,-21.6),(-53.1,-22.6),(-53.7,-23.1),(-54.1,-23.6)]+[(round(x,3),round(y,3)) for x,y in east]]
open('../../tools/3d/models/_itaipu.js','w').write('// contornos lon/lat (Natural Earth 1:10m, dominio público). R = río Paraná (esquemático)\nexport const GEO = '+json.dumps(out,separators=(',',':'))+';\n')
