import json,sys
from shapely.geometry import shape, box, mapping, Polygon
from shapely.ops import unary_union
import shapely
T=json.load(open('/tmp/wa/package/countries-10m.json'))
sc,tr=T['transform']['scale'],T['transform']['translate']
arcs=[]
for a in T['arcs']:
    x=y=0;o=[]
    for d in a: x+=d[0];y+=d[1];o.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
    arcs.append(o)
def ring(r):
    o=[]
    for i in r:
        p=arcs[i] if i>=0 else arcs[~i][::-1]
        o+=p[1:] if o else p
    return o
def geom(g):
    P=[g['arcs']] if g['type']=='Polygon' else g['arcs']
    return unary_union([Polygon(ring(p[0]),[ring(h) for h in p[1:] if len(ring(h))>=4]).buffer(0) for p in P if len(ring(p[0]))>=4])
G={g['properties']['name']:geom(g) for g in T['objects']['countries']['geometries'] if g['type']}
bb=box(-85,-57.5,-50,-38)
out={}
for n in ['Argentina','Chile','Falkland Is.']:
    g=G[n].intersection(bb); g=g.simplify(0.004)
    out[n]=[list(map(lambda c:(round(c[0],4),round(c[1],4)),p.exterior.coords)) for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.area>0.0008]
    print(n,len(out[n]),sum(map(len,out[n])))
# mar territorial argentino (12 mn) al este de la línea Dungeness–Espíritu Santo
import shapely.affinity as A
k=0.61
ar=A.scale(G['Argentina'].intersection(bb),k,1,origin=(0,0)); land=A.scale(unary_union([G['Argentina'],G['Chile']]).intersection(bb),k,1,origin=(0,0))
m=ar.buffer(0.2).difference(land)
m=A.scale(m,1/k,1,origin=(0,0)).intersection(box(-69.6,-55.1,-60,-48))
west=Polygon([(-75,-52.33),(-68.43,-52.33),(-68.43,-52.40),(-68.61,-52.66),(-68.61,-55.5),(-75,-55.5)])
m=m.difference(west)
out['MAR']=[[(round(x,4),round(y,4)) for x,y in p.exterior.simplify(0.01).coords] for p in (m.geoms if hasattr(m,'geoms') else [m]) if p.area>0.02]
print('mar',[len(r) for r in out['MAR']])
json.dump(out,open('/home/claude/geoquark-videos/produccion/2026-12-17-danstar/cono_sur.json','w'))
