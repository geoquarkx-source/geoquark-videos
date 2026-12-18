import make as m
bad=set()
for n,s in enumerate(m.V.scenes):
    if "m" in s: continue
    f=round(s["ts"]*30)
    while f<s["te"]*30+13:
        try: m.V.draw_scene(s,f/30)
        except Exception as e:
            if n not in bad: print(n,s["i"],s["d"].__name__,round(f/30-s["ts"],2),repr(e)[:80]); bad.add(n)
        f+=1
