# Escenas (se ejecuta dentro de make.py). sc3 = 3D (fr.js) + superposición · scr = tramo reusado de un reel · sc2 = 2D animado.
Y_, R_, I_, O_, C_, V_, B_, W_c, OR_ = YEL, RED, INK, TEAL, CREAM, VIO, BLUE, WH, ORG
def one(shot, **kw): return lambda r: dict(shot=shot, **{k: (v(r) if callable(v) else v) for k, v in kw.items()})
def at(k, word=None, d=0.0, n=0): return lambda r: r((w(k, word, n) if word else S(k)) + d)
MX = lambda lo: lo + 66; MZ = lambda la: -(la + 10) * 1.04
def mc(lo, la, d, sx=0.0, sz=0.0): X, Z = MX(lo), MZ(la); return [X + sx, d * .80, Z + d * .62 + sz, X, 0, Z]
LOC = {12: (-52.6, 3.6), 11: (-58.3, -34.2), 10: (-56.0, -30.9), 9: (-69.95, -4.2), 8: (-70.5, -52.6), 7: (-83.7, 10.8), 6: (-69.2, -16.2), 5: (-78.4, -3.4), 4: (-73.2, -49.4), 3: (-80.5, 14.4), 2: (-88.7, 16.8), 1: (-67.6, -55.0)}
def pins_upto(N, t_new=None):  # pines ya visitados (N+1..12) y el nuevo N
    L = [[*LOC[q], -1, q] for q in range(12, N, -1)]
    if t_new is not None: L.append([*LOC[N], t_new, N])
    return L
def mapa(key, cams, hl=(), N=None, tpin=None, hito=None, o=None, wow=None, up=None, **k):
    """cams: [(clave, palabra|None, d, [cam6]) ...] en orden; tpin/hito en tiempos absolutos con at()"""
    def p(r):
        cm = [[max(0, r((w(a, b) if b else S(a)) + d)) if a else 0] + list(c6) for a, b, d, c6 in cams]
        cm[0][0] = 0; P = dict(shot="mapa", cam=cm, hl=[[c, r(t0), r(t1) if t1 else None] for c, t0, t1 in hl])
        if N is not None: P["pins"] = pins_upto(N, r(tpin) if tpin is not None else None)
        if hito: P["hito"] = [[r(t) if t > 0 else 0, lo, la] + ([None, j] if j else []) for t, lo, la, j in hito]
        if wow: P["wow"] = r(wow)
        if up: P["up"] = r(up)
        return P
    put(key, dict(m="fr", p=p, o=o, **k))
def T0(k, word=None, d=0.0, n=0): return (w(k, word, n) if word else S(k)) + d
def hop_to(N, t):  # Hito salta del lugar anterior al nuevo
    a = LOC.get(N + 1, (-60, -15)); b = LOC[N]; return [(0, *a, 0), (t - 1.1, *a, 0), (t, *b, 2.2)]
def bars(c, t, t0, items, title, x=150, y=250, ww=1450, hh=110, gap=170, src=None):
    T(c, title, x, y - 70, 58, INK, K(t, t0), font=FT, shadow=False)
    for i, (lab, f, val, col, tt) in enumerate(items):
        k = K(t, tt); u = eout(prog(t, tt, tt + .9))
        if k <= 0: continue
        yy = y + i * gap; T(c, lab, x, yy - 14, 40, INK, k, shadow=False); rr(c, x, yy, ww, hh, 10, WH, .6 * k, INK, 3); rr(c, x, yy, max(16, ww * f * u), hh, 10, col, k, INK, 3)
        tw = tw_(c, val, 66, FT); ins = ww * f > tw + 60; T(c, val, x + ww * f - 22 if ins else x + ww * f + 24, yy + hh / 2 + 24, 66, fgof(col) if ins else INK, k, anchor="r" if ins else "l", font=FT, shadow=False)
    if src: nota(c, src)
def flagbox(c, x, y, ww, code, k=1):
    hh = ww * .62; c.save(); c.rectangle(x, y, ww, hh); c.clip(); F = {"AR": [(h(0x75aadb), 0, 1/3), (WH, 1/3, 2/3), (h(0x75aadb), 2/3, 1)], "BR": [(h(0x119b48), 0, 1)], "CL": [(WH, 0, .5), (h(0xd52b1e), .5, 1)], "US": [(h(0xb22234), 0, 1)], "PE": None, "CO": [(h(0xfcd116), 0, .5), (h(0x003893), .5, .75), (h(0xce1126), .75, 1)], "GT": None, "BZ": [(h(0x003f87), 0, 1)], "NI": [(h(0x0067c6), 0, 1/3), (WH, 1/3, 2/3), (h(0x0067c6), 2/3, 1)], "BO": [(h(0xd52b1e), 0, 1/3), (h(0xf9e300), 1/3, 2/3), (h(0x007934), 2/3, 1)], "EC": [(h(0xffd100), 0, .5), (h(0x034ea2), .5, .75), (h(0xed1c24), .75, 1)]}[code]
    if F:
        for col, a, b in F: c.rectangle(x, y + hh * a, ww, hh * (b - a) + 1); c.set_source_rgba(*col, k); c.fill()
    else:
        cols = {"PE": (h(0xd91023), WH, h(0xd91023)), "GT": (h(0x4997d0), WH, h(0x4997d0))}[code]
        for i, col in enumerate(cols): c.rectangle(x + ww * i / 3, y, ww / 3 + 1, hh); c.set_source_rgba(*col, k); c.fill()
    if code == "EC": c.save(); c.translate(x + ww / 2, y + hh * .48); c.scale(1, 1.35); disc(c, 0, 0, hh * .2, h(0x6b4a2a), k); disc(c, 0, 0, hh * .13, h(0x7fc8f8), k); c.restore(); poly(c, [(x + ww * .36, y + hh * .2), (x + ww / 2, y + hh * .26), (x + ww * .64, y + hh * .2), (x + ww / 2, y + hh * .32)], h(0x4a3a2a), k)
    if code == "BR": poly(c, [(x + ww / 2, y + hh * .1), (x + ww * .92, y + hh / 2), (x + ww / 2, y + hh * .9), (x + ww * .08, y + hh / 2)], h(0xffd91f), k); disc(c, x + ww / 2, y + hh / 2, hh * .22, h(0x1b3f9c), k)
    if code == "CL": c.rectangle(x, y, ww / 3, hh / 2); c.set_source_rgba(*h(0x0039a6), k); c.fill(); disc(c, x + ww / 6, y + hh / 4, hh * .08, WH, k)
    if code == "US":
        for i in range(7): c.rectangle(x, y + hh * (2 * i + 1) / 13, ww, hh / 13); c.set_source_rgba(*WH, k); c.fill()
        c.rectangle(x, y, ww * .42, hh * 7 / 13); c.set_source_rgba(*h(0x3c3b6e), k); c.fill()
    if code == "BZ": c.rectangle(x, y, ww, hh * .08); c.rectangle(x, y + hh * .92, ww, hh * .08); c.set_source_rgba(*h(0xce1126), k); c.fill(); disc(c, x + ww / 2, y + hh / 2, hh * .3, WH, k)
    c.restore(); c.rectangle(x, y, ww, hh); c.set_source_rgba(*INK, k); c.set_line_width(5); c.stroke()
def posturas(c, t, t1, t2, A, a, B_, b, fa, fb):
    for q, (tt, nm, tx, fl) in enumerate(((t1, A, a, fa), (t2, B_, b, fb))):
        k = K(t, tt, .5)
        if k <= 0: continue
        x = 120 + q * 860; y = 210 + 40 * (1 - eout(k)); rr(c, x + 10, y + 12, 820, 560, 18, INK, .2 * k); rr(c, x, y, 820, 560, 18, CREAM, k, INK, 5); flagbox(c, x + 40, y + 40, 150, fl, k); T(c, nm, x + 220, y + 120, 72, INK, k, font=FT, shadow=False)
        c.set_dash([18, 12]); line(c, [(x + 40, y + 200), (x + 780, y + 200)], RED, 5, k); c.set_dash([])
        for j, L in enumerate(wrap(c, tx, 50, 730, l2.FB)): T(c, L, x + 45, y + 280 + j * 66, 50, INK, k, shadow=False)
def gente(c, t, t0, n, si, x0=260, y0=700, s=150, step=140, col=RED):
    for i in range(n):
        k = K(t, t0 + i * .1, .35); on = i < si and t > t0 + 1.4 + i * .08
        if k > 0: person(c, x0 + i * step, y0 + 30 * (1 - k), s, shirt=col if on else STEEL, t=t + i, al=-2.6 if on else -.25, ar=2.6 if on else .25)

# ============================ INTRO (cold open: Hito entra al kilómetro cuadrado ajeno)
def gancho(c, t, A):
    k = OUT(t, w("i1", "No") - .2, .25)
    if k > 0: big(c, "UN PAÍS ADENTRO DE OTRO", W / 2, 200, 104, C_, k, sub="la frontera más rara de Sudamérica")
sc3("i1", "fr", lambda r: dict(shot="tiwintza", cam=[[0, 3, 4.5, 11, 0, 1.2, 0], [5, -1.5, 6, 13, 0, 1, 0], [11, -4, 4, 10, -1, 1.2, 0]], cerca=0, ec=r(w("i1", "pedazo") - .3), obel=r(w("i1", "pedazo")), soldado=r(w("i1", "soldado") - 1.5), hito=[[0, 5.5, 5], [2.2, 2.4, 2.4], [99, 2.4, 2.4]], wow=r(w("i1", "suyo"))),
    ov(("stamp", "PERO ES SUYO", w("i1", "suyo"), R_, dict(x=1380, y=330)), f=gancho))
sc3("i2", "fr", lambda r: dict(shot="martin", cam=[[0, 3, 8, 15, 0, 0, -3], [6, 6, 12, 18, 1, 0, -8]], hito=[[0, 1.6, 3]]), ov(("tag", "isla", "ARGENTINA", w("i2", "Argentina"), B_, dict(dx=-120)), ("tag", "uy", "URUGUAY, A 3,5 KM", w("i2", "Uruguay"), B_, dict(dy=60))), cut="whip")
scr(("i2", "Armada"), "2026-12-18-bolivia", 0, 8, o=ov(("cnt", 6000, w("i2", "seis"), Y_, dict(y=220, suf=" marinos")), ("stamp", "0 KM DE MAR", w("i2", "cero"), R_, dict(y=420))), cut="zoom")
sc3("i3", "fr", lambda r: dict(shot="beagle", cam=[[0, 0, 9, 26, 0, 1, -4], [9, 4, 5, 17, 1, 1, -4]], flota=r(S("i3") + .3)), ov(("big", "A HORAS DE UNA GUERRA", w("i3", "horas"), R_, dict(size=96, hasta=w("i3", "Mañana") - .2)), ("stamp", "48 AÑOS", w("i3", "cuarenta"), Y_, dict(size=140, y=300))), cut="circle")
mapa("i4", [("", None, 0, mc(-62, -18, 78)), ("i4", "mueven", 0, mc(-62, -22, 64)), ("i4", "existen", 0, mc(-64, -20, 70, sx=4))], hl=[("BR", T0("i4", "mueven") - .2, T0("i4", "pelean")), ("AR", T0("i4", "pelean") - .2, T0("i4", "dibujan")), ("CL", T0("i4", "pelean"), T0("i4", "dibujan")), ("PE", T0("i4", "dibujan") - .2, None), ("CO", T0("i4", "dibujan"), None)],
     o=ov(("chip", "SE MUEVEN", w("i4", "mueven"), O_, dict(x=420, y=330)), ("chip", "SE PELEAN", w("i4", "pelean"), R_, dict(x=1500, y=420)), ("chip", "SE DIBUJAN MAL", w("i4", "dibujan"), V_, dict(x=520, y=620)), ("stamp", "¿EXISTEN?", w("i4", "existen"), I_, dict(x=1400, y=700, size=90))))
sc3("i4b", "fr", lambda r: dict(shot="portillos", cam=[[0, 6, 5, 13, 1, 1.5, -2], [8, 1, 4, 10, 1.5, 1.8, -2]], lap=0, error=r(w("i4b", "mentira") - .3), tropas=99, hito=[[0, 4.5, 3]], point=r(S("i4b") + 1)), ov(("big", "ALGUNAS PARECEN MENTIRA", w("i4b", "mentira"), Y_, dict(size=80, y=200))), cut="diag")
def hito_tag(c, t, A):
    x, y, v = A("pin12") if False else (W / 2, H / 2, True)
mapa("i5", [("", None, 0, [MX(-60) + 2.6, 2.2, MZ(-15) + 4.4, MX(-60), 1.0, MZ(-15)]), ("i5", "cuenta", -.4, [MX(-60) + 4, 5, MZ(-15) + 7, MX(-60), .8, MZ(-15)]), ("i5", "absurdas", 0, mc(-62, -17, 40))],
     hito=[(0, -60, -15, 0)], up=T0("i5", "Hito"),
     o=ov(("big", "HITO", w("i5", "Hito"), Y_, dict(x=1450, y=300, size=150, sub="un mojón de frontera", hasta=w("i5", "cuenta") - .3)), ("cnt", 1, w("i5", "cuenta"), R_, dict(v0=12, d=2.2, size=170, y=330, lab="cuenta regresiva", hasta=w("i5", "De") - .2)), ("chip", "CURIOSA", w("i5", "curiosa"), O_, dict(x=560, y=520)), ("chip", "PELIGROSA", w("i5", "peligrosa"), R_, dict(x=1360, y=520))))
sc3("i6", "fr", lambda r: dict(shot="corte", cam=[[0, -7, 4.5, 9.5, -7, 2.6, 1.5], [9, -4, 5, 12, -5.5, 2.5, 0]], balanza=r(w("i6", "dos") - .3), mapa=99, hito=[[0, -3.6, 3.5]], wow=r(w("i6", "vos"))), ov(("big", "LAS DOS POSTURAS", w("i6", "dos"), C_, dict(y=200, size=96, hasta=w("i6", "decide"))), ("chip", "VOS DECIDÍS", w("i6", "vos"), R_, dict(y=200, size=60)), ("stamp", "¿LA MÁS ABSURDA?", w("i6", "absurda"), I_, dict(y=420, size=90))), cut="up")

# ============================ 12 FRANCIA–BRASIL
mapa("a1", [("", None, 0, mc(-58, -6, 46)), ("a1", "larga", -.3, mc(-53, 3.5, 20)), ("a1", "No", 0, mc(-53, 3.5, 15, sx=1))], hl=[("GF", T0("a1", "Francia"), None)], N=12, tpin=T0("a1", "Francia"), hito=hop_to(12, T0("a1", "Pregunta")),
     o=ov(("big", "¿CON QUIÉN LIMITA FRANCIA?", w("a1", "Francia"), C_, dict(size=84, y=200)), ("chip", "¿ESPAÑA?", w("a1", "España"), B_, dict(x=360, y=470)), ("chip", "¿ALEMANIA?", w("a1", "Alemania"), B_, dict(x=360, y=600)), ("chip", "¿BÉLGICA?", w("a1", "Bélgica"), B_, dict(x=360, y=730)), ("stamp", "NO", w("a1", "No"), R_, dict(x=380, y=600, size=200, rot=-.2))))
sc3("a2", "fr", lambda r: dict(shot="oyapoque", cam=[[0, 20, 12, 22, 0, 2, 0], [8, 14, 8, 18, 0, 2.6, 0]], hito=[[0, 0, 7]]), ov(("tag", "br", "BRASIL", w("a2", "Brasil"), Y_), ("tag", "fr", "FRANCIA", w("a2", "Brasil") + .3, B_, dict(dx=-90)), ("cnt", 730, w("a2", "730"), R_, dict(y=220, suf=" km", lab="según el Senado francés", pre="+"))), cut="zoom")
mapa("a2b", [("", None, 0, mc(-58, -16, 60)), ("a2b", "menos", 0, mc(-60, -20, 66))], hl=[(q, T0("a2b", "diez") + .25 * i, None) for i, q in enumerate(["BR", "UY", "AR", "PY", "BO", "PE", "CO", "VE", "GY", "SR", "GF"])], N=12,
     o=ov(("cnt", 10, w("a2b", "diez"), Y_, dict(x=1500, y=260, suf=" vecinos", d=2.6)), ("chip", "MENOS CHILE Y ECUADOR", w("a2b", "Chile"), R_, dict(x=1500, y=440, size=44))), cut="circle")
sc3("a3", "fr", lambda r: dict(shot="oyapoque", cam=[[0, 9, 5, 9, 0, 2.6, 0], [9, 6, 4.4, 4, 0, 3, -2]], euro=r(w("a3", "euros") - 1.2), hito=[[0, -1.2, 9.5]]), ov(("chip", "GUAYANA FRANCESA = FRANCIA", w("a3", "Francesa"), B_, dict(y=200, hasta=w("a3", "Europea") - .2)), ("big", "UNIÓN EUROPEA", w("a3", "Europea"), B_, dict(y=210, size=96)), ("tag", "euro", "SE PAGA EN EUROS", w("a3", "euros"), Y_)), cut="whip")
sc3("a3b", "fr", lambda r: dict(shot="oyapoque", cam=[[0, 6, 4, -6, -30, 8, -55], [9, 9, 3, -2, -36, 14, -58]], cohete=r(w("a3b", "despegan") - .2)), ov(("tag", "cohete", "COHETES EUROPEOS", w("a3b", "despegan") + .4, OR_, dict(dx=-120, dy=120)), ("big", "EUROPA VA AL ESPACIO… DESDE SUDAMÉRICA", w("a3b", "Europa"), C_, dict(size=64, y=200))), cut="up")
sc3("a4", "fr", lambda r: dict(shot="oyapoque", cam=[[0, 7, 5, 16, 0, 3, 8], [10, 3, 4, 14, 0, 3.4, 8]], abre=r(w("a4", "2017") - .2), hito=[[0, .6, 12], [r(w("a4", "2017") + .4), .6, 12], [r(w("a4", "2017") + 2.4), .3, 6]]), ov(("tag", "puente", "PUENTE TERMINADO: 2011", w("a4", "2011"), Y_, dict(dy=-160)), ("cnt", 2017, w("a4", "seis") - .2, R_, dict(v0=2011, d=1.6, x=1450, y=250, lab="6 años cerrado")), ("stamp", "ABIERTO", w("a4", "2017") + .3, O_, dict(x=460, y=300))), cut="diag")
sc3("a5", "fr", lambda r: dict(shot="oyapoque", cam=[[0, 9, 7, 9, 0, 2.6, 2], [9, 10, 7, 0, 0, 2.6, -3]], up=r(w("a5", "Europa")), hito=[[0, 0, 7], [r(w("a5", "Sudamérica")), 0, 7], [r(w("a5", "Europa") + .2), 0, -7], [99, 0, -7]]), ov(("big", "SUDAMÉRICA", w("a5", "Sudamérica"), Y_, dict(x=520, y=230, size=86, hasta=w("a5", "abrigo"))), ("big", "EUROPA", w("a5", "Europa"), B_, dict(x=1400, y=230, size=86, hasta=w("a5", "abrigo"))), ("chip", "LA MÁS TRANQUILA", w("a5", "tranquila"), O_, dict(y=230, size=60))), cut="zoom")

# ============================ 11 MARTÍN GARCÍA
mapa("b1", [("", None, 0, mc(-60, -30, 40)), ("b1", "Plata", -.2, mc(-57.5, -33.5, 18)), ("b1", "García", 0, mc(-57.8, -33.8, 13))], hl=[("UY", T0("b1", "Plata"), None), ("AR", T0("b1", "argentina"), None)], N=11, tpin=T0("b1", "García"), hito=hop_to(11, T0("b1", "Mirá")),
     o=ov(("chip", "RÍO DE LA PLATA", w("b1", "Plata"), B_, dict(y=200)), ("big", "ES ARGENTINA", w("b1", "argentina"), C_, dict(y=780, size=80))))
def dist(c, t, A):
    x1, y1, v1 = A("isla"); x2, y2, v2 = A("uy")
    k = K(t, w("b2", "Uruguay") - .2)
    if v1 and v2 and k > 0: c.set_dash([18, 12]); line(c, [(x1, y1), (x1 + (x2 - x1) * k, y1 + (y2 - y1) * k)], R_, 8); c.set_dash([])
sc3("b2", "fr", lambda r: dict(shot="martin", cam=[[0, -10, 14, 22, 0, 0, -10], [9, -14, 18, 30, -6, 0, -40]], hito=[[0, 1.6, 3]]), ov(("tag", "uy", "URUGUAY: 3,5 KM", w("b2", "Uruguay"), B_, dict(dy=70)), ("card", "A LA COSTA ARGENTINA", "+37,5 km", w("b2", "treinta"), R_, dict(x=110, y=170, w=560, h=200)), ("stamp", "10 VECES MÁS CERCA DEL VECINO", w("b2", "diez"), I_, dict(y=780, size=66)), f=dist), cut="whip")
sc3("b2b", "fr", lambda r: dict(shot="martin", cam=[[0, 8, 4, 8, 0, 1, 0], [10, 2, 6, -9, 0, 1, -2]], hito=[[0, 1.6, 3]]), ov(("tag", "faro", "LA LLAVE DE LOS RÍOS", w("b2b", "llave"), Y_), ("chip", "PARANÁ  ·  URUGUAY", w("b2b", "Paraná"), B_, dict(y=200))), cut="circle")
sc3("b3", "fr", lambda r: dict(shot="martin", cam=[[0, -6, 4, 7, -1.6, 1, 1.6], [10, -3, 3.4, 5, -1.6, 1.2, 1.6]], hito=[[0, -3, 3.4]], wow=r(w("b3", "cuatro"))), ov(("cnt", 258, w("b3", "258"), O_, dict(x=1460, y=230, suf=" canchas", lab="184 hectáreas")), ("card", "VIVEN", "~120", w("b3", "ciento"), B_, dict(x=110, y=170, w=380, h=190, unit="personas")), ("tag", "carcel", "4 PRESIDENTES DETENIDOS", w("b3", "cuatro"), R_, dict(dx=120))), cut="up")
@sc2("b3b", "papel")
def b3b(c, t):
    T(c, "HABITANTES DE MARTÍN GARCÍA", 150, 190, 58, INK, K(t, S("b3b")), font=FT, shadow=False); k1 = K(t, w("b3b", "1950")); k2 = K(t, w("b3b", "Hoy"))
    if k1 > 0:
        T(c, "1950", 150, 330, 70, RED, k1, font=FT, shadow=False)
        for i in range(50): person(c, 330 + (i % 25) * 50, 340 + (i // 25) * 120 + 20 * (1 - K(t, w("b3b", "1950") + i * .02, .3)), 90, shirt=[RED, BLUE, YEL, TEAL][i % 4], t=t + i)
        T(c, "≈ 5.000", 1820, 330, 70, INK, k1, anchor="r", font=FT, shadow=False)
    if k2 > 0: T(c, "HOY", 150, 720, 70, RED, k2, font=FT, shadow=False); person(c, 400, 790, 110, shirt=TEAL, t=t); T(c, "≈ 120", 1820, 720, 70, INK, k2, anchor="r", font=FT, shadow=False); T(c, "cada muñequito = 100 personas", 1820, 830, 34, DIM, k2, anchor="r", shadow=False)
    nota(c, "Fuentes: Presidencia de Uruguay; prensa argentina")
sc3("b4", "fr", lambda r: dict(shot="martin", cam=[[0, 5, 9, 14, 0, 0, -2], [10, 0, 7, 12, 0, 0, -3]], hito=[[0, 1.6, 3]]), ov(("stamp", "TRATADO 1973", w("b4", "1973"), I_, dict(x=520, y=260, size=90)), ("chip", "RESERVA NATURAL", w("b4", "reserva"), O_, dict(x=1380, y=300)), ("big", "…HASTA QUE EL RÍO TUVO OTRA IDEA", w("b4", "río"), C_, dict(y=760, size=66))), cut="diag")
sc3("b5", "fr", lambda r: dict(shot="martin", cam=[[0, 9, 16, 12, -1, 0, -5], [12, 3, 12, 8, -1, 0, -5.5]], arena=r(w("b5", "arena") - .3), junta=r(w("b5", "pegaron") + .3), hito=[[0, 1.6, 3]]), ov(("cnt", 1961, w("b5", "1961"), Y_, dict(x=360, y=230, v0=1900, d=1, size=110)), ("tag", "timo", "TIMOTEO DOMÍNGUEZ (URUGUAY)", w("b5", "Domínguez"), B_, dict(dx=-120)), ("stamp", "¡SE PEGARON!", w("b5", "pegaron"), R_, dict(x=1400, y=280))), cut="zoom")
sc3("b6", "fr", lambda r: dict(shot="martin", cam=[[0, 3, 8, -1, 0, .3, -4.6], [10, -2.5, 6.5, -1.5, 0, .4, -4.4]], arena=-3, junta=-1, linea=r(w("b6", "seca") - .6), hito=[[0, 1.6, 3], [r(w("b6", "seca") - .5), .4, -4.1], [99, .4, -4.1]], up=r(w("b6", "barro"))), ov(("big", "ÚNICA FRONTERA SECA", w("b6", "seca"), R_, dict(y=210, size=96, sub="entre Argentina y Uruguay")), ("stamp", "LA HIZO EL BARRO", w("b6", "barro"), I_, dict(y=760, size=80, hasta=w("b6", "previsto") - .3)), ("chip", "EL TRATADO DE 1973 YA LO HABÍA PREVISTO", w("b6", "previsto"), B_, dict(y=780, size=46))), cut="whip")

# ============================ 10 URUGUAY–BRASIL
mapa("c1", [("", None, 0, mc(-57, -32, 30)), ("c1", "dos", 0, mc(-56, -31, 16))], hl=[("UY", T0("c1", "Uruguay"), None), ("BR", T0("c1", "Brasil"), None)], N=10, tpin=T0("c1", "dos"), hito=hop_to(10, T0("c1", "Uruguay")),
     o=ov(("chip", "DE LOS QUE MEJOR SE LLEVAN", w("c1", "mejor"), O_, dict(y=200)), ("stamp", "2 TERRITORIOS EN DISCUSIÓN", w("c1", "dos"), R_, dict(y=760, size=74))))
scr("c2", "2026-12-20-artigas", 2, 9, o=ov(("chip", "RINCÓN DE ARTIGAS", w("c2", "Artigas"), Y_, dict(y=190, size=56)), ("card", "SUPERFICIE", "237 km²", w("c2", "237"), O_, dict(x=110, y=260, w=460, h=190)), ("card", "CIUDAD DE BUENOS AIRES", "204 km²", w("c2", "Aires"), B_, dict(x=110, y=490, w=460, h=190)), ("stamp", "URUGUAY: ES MÍO", w("c2", "suyo"), I_, dict(x=1400, y=760, size=70))), cut="whip")
scr("c3", "2026-12-20-artigas", 3, 9, o=ov(("cnt", 1856, w("c3", "1856"), Y_, dict(x=1460, y=230, v0=1800, d=1, size=110)), ("stamp", "¿EL ARROYO EQUIVOCADO?", w("c3", "arroyo"), R_, dict(y=780, size=70))), cut="zoom")
scr("c4", "2026-12-20-artigas", 5, 6, o=ov(("chip", "BRASIL: LÍMITE CERRADO", w("c4", "cerrado"), B_, dict(y=190, size=56))), cut="up")
scr(("c4", "Uruguay"), "2026-12-20-artigas", 4, 5, o=ov(("big", "78 AÑOS SIN RECLAMAR", w("c4", "ocho"), R_, dict(y=200, size=80))), cut="diag")
scr(("c4", "Y"), "2026-12-20-artigas", 6, 6, o=ov(("chip", "UN PUEBLO", w("c4", "pueblo"), Y_, dict(x=500, y=220)), ("chip", "Y MOLINOS", w("c4", "viento"), O_, dict(x=1400, y=220))), cut="circle")
scr("c4b", "2026-12-20-artigas", 7, 10, o=ov(("stamp", "NOTA DE URUGUAY · 2025", w("c4b", "nota"), I_, dict(x=1380, y=260, size=64)), ("chip", "BRASIL ACEPTÓ CONVERSAR", w("c4b", "conversar"), B_, dict(y=780)), ("big", "RESULTADO: NINGUNO", w("c4b", "ninguno"), R_, dict(y=200, size=80))), cut="whip")
scr("c5", "2026-12-20-artigas", 9, 12, o=ov(("chip", "ISLA BRASILERA", w("c5", "Brasilera"), Y_, dict(y=190, size=60)), ("card", "SUPERFICIE", "≈2,5 km²", w("c5", "dos"), O_, dict(x=110, y=260, w=420, h=180)), ("card", "URUGUAY LA RECLAMA DESDE", "1940", w("c5", "1940"), B_, dict(x=1390, y=260, w=420, h=180)), ("card", "BRASIL LA DEMARCÓ EN", "1862", w("c5", "1862"), O_, dict(x=1390, y=480, w=420, h=180))), cut="zoom")
scr("c6", "2026-12-20-artigas", 8, 8, o=ov(("stamp", "LÍMITE CONTESTADO", w("c6", "contestado"), R_, dict(y=230, size=96)), ("chip", "…Y MATE DE LOS DOS LADOS", w("c6", "mate"), O_, dict(y=780))), cut="diag")

# ============================ 9 SANTA ROSA
mapa("d1", [("", None, 0, mc(-66, -8, 40)), ("d1", "río", 0, mc(-70, -4.3, 17))], hl=[("CO", T0("d1", "frontera"), None), ("PE", T0("d1", "frontera") + .3, None), ("BR", T0("d1", "frontera") + .6, None)], N=9, tpin=T0("d1", "río"), hito=hop_to(9, T0("d1", "Número")),
     o=ov(("big", "¿Y SI EL RÍO SE MUEVE?", w("d1", "mueve"), C_, dict(y=210, size=96))))
scr("d2", "2026-12-18-amazonas", 1, 10, o=ov(("chip", "LETICIA (COLOMBIA)", w("d2", "Leticia"), Y_, dict(x=500, y=200)), ("chip", "ISLA SANTA ROSA", w("d2", "Rosa"), R_, dict(x=1400, y=200))), cut="whip")
scr("d2b", "2026-12-18-amazonas", 0, 10, o=ov(("card", "LETICIA", "≈55.000", w("d2b", "cincuenta"), O_, dict(x=110, y=170, w=460, h=190, unit="habitantes")), ("stamp", "SIN RUTAS", w("d2b", "rutas"), R_, dict(x=1380, y=300)), ("big", "EL RÍO ES LA CALLE", w("d2b", "calle"), Y_, dict(y=780, size=80))), cut="zoom")
scr("d3", "2026-12-18-amazonas", 5, 12, o=ov(("chip", "TRATADO DE 1922", w("d3", "1922"), I_, dict(y=190)), ("cnt", 1970, w("d3", "1970"), Y_, dict(x=1460, y=250, v0=1922, size=100, lab="la isla aparece ≈")), ("card", "VIVEN", "≈3.000", w("d3", "tres"), O_, dict(x=110, y=300, w=400, h=180, unit="personas"))), cut="up")
@sc2("d3b", "papel")
def d3b(c, t): posturas(c, t, w("d3b", "Perú"), w("d3b", "Colombia"), "PERÚ", "Es parte de un territorio que ya tenía asignado desde 1929: es peruana.", "COLOMBIA", "Apareció después de los tratados: hay que decidir de quién es.", "PE", "CO"); nota(c, "EFE / Swissinfo, 13/9/2025")
scr("d4", "2026-12-18-amazonas", 3, 6, o=ov(("chip", "EL BARRO DE LOS ANDES", w("d4", "barro"), OR_, dict(y=200))), cut="diag")
@sc2(("d4", "brazo"), "mar")
def d4b(c, t): bars(c, t, w("d4", "brazo"), [("Brazo colombiano, años 90", .30, "≈30 %", BLUE, w("d4", "treinta")), ("Brazo colombiano, 2025", .195, "19,5 %", RED, w("d4", "2025"))], "¿CUÁNTA AGUA PASA POR COLOMBIA?", y=330, gap=220, src="Universidad Nacional de Colombia, medición del 25/6/2025")
scr("d5", "2026-12-18-amazonas", 6, 9, o=ov(("chip", "PRONÓSTICO PARA 2030", w("d5", "2030"), I_, dict(y=200)), ("big", "UNA CIUDAD-PUERTO… SIN RÍO", w("d5", "río"), R_, dict(y=780, size=76))), cut="zoom")
scr("d6", "2026-12-18-amazonas", 7, 6, o=ov(("stamp", "REUNIÓN POSTERGADA", w("d6", "postergó"), R_, dict(y=260, size=90)), ("chip", "SIN FECHA NUEVA", w("d6", "nueva"), I_, dict(y=780))), cut="whip")
@sc2("d6b", "kraft")
def d6b(c, t):
    for i, (s_, wd, col) in enumerate((("RÍOS", "ríos", B_), ("ARENA", "arena", Y_), ("BARRO", "barro", OR_))): stamp(c, s_, 360 + i * 600, 330, prog(t, w("d6b", wd) - .1, w("d6b", wd) + .2), col, 110, -.06 + .06 * i)
    big(c, "DESDE EL 8: CAMIONES…", W / 2, 640, 100, I_, K(t, w("d6b", "camiones") - .1)); stamp(c, "…Y SOLDADOS", W / 2, 840, prog(t, w("d6b", "soldados") - .1, w("d6b", "soldados") + .2), R_, 110)

# ============================ 8 CHILE / ARGENTINA
mapa("e1", [("", None, 0, mc(-68, -42, 40)), ("e1", "Arenas", -.3, mc(-70, -48, 28))], hl=[("CL", T0("e1", "Santiago"), None)], N=8, tpin=T0("e1", "Arenas"), hito=hop_to(8, T0("e1", "Número")),
     o=ov(("chip", "SANTIAGO → PUNTA ARENAS", w("e1", "Arenas"), R_, dict(y=200)), ("stamp", "UN PROBLEMA", w("e1", "problema"), I_, dict(y=760, size=90))))
scr("e2", "2026-12-20-rehenes", 1, 8, o=ov(("chip", "VILLA O'HIGGINS: FIN DEL CAMINO", w("e2", "O'Higgins"), Y_, dict(y=200, size=48))), cut="whip")
scr(("e2", "La"), "2026-12-20-rehenes", 0, 7, o=ov(("cnt", 20, w("e2", "veinte"), R_, dict(x=1450, y=250, pre="+", suf=" horas", lab="pasando por Argentina")),), cut="zoom")
scr("e3", "2026-12-20-rehenes", 2, 9, o=ov(("stamp", "AL REVÉS", w("e3", "revés"), R_, dict(x=1400, y=260, size=100)), ("chip", "BARCAZA EN EL ESTRECHO", w("e3", "barcaza"), B_, dict(y=780)), ("card", "CRUZAN", "≈2.000", w("e3", "dos"), O_, dict(x=110, y=170, w=420, h=190, unit="personas por día"))), cut="up")
scr("e4", "2026-12-20-rehenes", 3, 8, o=ov(("chip", "CORTE DE RUTA · 2021", w("e4", "2021"), R_, dict(y=200)), ("cnt", 614, w("e4", "seiscientos"), Y_, dict(x=1450, y=330, lab="camiones varados")), ("stamp", "INCOMUNICADA", w("e4", "incomunicada"), R_, dict(y=780, size=90))), cut="diag")
scr("e4b", "2026-12-20-rehenes", 5, 10, o=ov(("chip", "TÚNEL DE ≈3,7 KM (PROPUESTA)", w("e4b", "túnel"), Y_, dict(y=200)), ("big", "DECISIÓN SOBERANA DE CHILE", w("e4b", "soberana"), C_, dict(y=780, size=72))), cut="zoom")
scr("e5", "2026-12-20-rehenes", 4, 10, o=ov(("big", "REHENES MUTUOS", w("e5", "rehenes"), R_, dict(y=210, size=100, hasta=w("e5", "Chile"))), ("chip", "PLAN “CHILE POR CHILE”", w("e5", "Chile", 1), B_, dict(y=200)), ("cnt", 700, w("e5", "setecientos"), Y_, dict(x=1450, y=400, suf=" km", lab="por construir")), ("stamp", "¿100 AÑOS?", w("e5", "cien"), I_, dict(x=480, y=760, size=90))), cut="whip")
mapa("e6", [("", None, 0, mc(-66, -40, 56)), ("e6", "Dos", 0, mc(-68, -48, 40))], hl=[("AR", T0("e6", "vecinos"), None), ("CL", T0("e6", "vecinos") + .2, None)], N=8, hito=[(0, *LOC[8], 0), (T0("e6", "Dos"), *LOC[4], 2.4), (T0("e6", "uno") - .4, *LOC[4], 0), (T0("e6", "uno") + .6, *LOC[1], 2.4)], wow=T0("e6", "uno"),
     o=ov(("stamp", "VUELVEN 2 VECES", w("e6", "Dos"), R_, dict(y=230, size=96)), ("big", "UNA ES LA NÚMERO 1", w("e6", "uno"), Y_, dict(y=780, size=86))), cut="circle")

# ============================ 7 PORTILLOS
mapa("f1", [("", None, 0, mc(-80, 8, 40)), ("f1", "Corte", 0, mc(-84, 11, 14))], hl=[("CR", T0("f1", "chiste"), None), ("NI", T0("f1", "chiste") + .3, None)], N=7, tpin=T0("f1", "chiste"), hito=hop_to(7, T0("f1", "Número")),
     o=ov(("big", "PARECE UN CHISTE", w("f1", "chiste"), Y_, dict(y=210, size=96, hasta=w("f1", "llegó"))), ("chip", "LLEGÓ A LA CORTE INTERNACIONAL", w("f1", "Corte"), I_, dict(y=210))))
sc3("f2", "fr", lambda r: dict(shot="portillos", cam=[[0, -4, 9, 18, 0, 1, -8], [10, 4, 7, 15, 0, 1, -6]], lap=99, tropas=99, hito=[[0, 4, 3]]), ov(("tag", "cr", "COSTA RICA", w("f2", "Costa"), B_), ("tag", "ni", "NICARAGUA", w("f2", "Nicaragua"), B_, dict(dx=-100)), ("chip", "ISLA PORTILLOS", w("f2", "Portillos"), O_, dict(y=200)), ("chip", "PÁJAROS · BARRO · MANGLARES", w("f2", "Pájaros"), Y_, dict(y=780, size=44))), cut="whip")
@sc2("f2b", "papel")
def f2b(c, t): big(c, "UN DETALLE IMPORTANTE", W / 2, 300, 96, Y_, K(t, S("f2b")) * OUT(t, w("f2b", "ejército") - .5, .25)); big(c, "COSTA RICA NO TIENE EJÉRCITO", W / 2, 300, 96, C_, K(t, w("f2b", "ejército") - .3)); cnt(c, t, W / 2, 560, 140, 1948, w("f2b", "1948") - .5, .8, R_, lab="lo abolió en", v0=1900); stamp(c, "RESPONDE CON ABOGADOS", W / 2, 840, prog(t, w("f2b", "abogados") - .1, w("f2b", "abogados") + .2), I_, 90)
sc3("f3", "fr", lambda r: dict(shot="portillos", cam=[[0, -10, 5, 10, -4, 1.4, -2], [8, -2, 5, 11, -1, 1.6, -2], [14, 2, 4.4, 8, 1.5, 2.2, -2]], lap=r(w("f3", "mapa") - .3), error=99, tropas=r(S("f3") + .2), hito=[[0, 4, 3]]), ov(("cnt", 2010, w("f3", "2010"), Y_, dict(x=360, y=230, v0=1990, d=.8, size=100)), ("chip", "“LIMPIANDO UN CAÑO”", w("f3", "caño"), O_, dict(x=1400, y=230)), ("tag", "pantalla", "UN MAPA EN LÍNEA", w("f3", "mapa"), R_, dict(dx=120))), cut="zoom")
sc3("f4", "fr", lambda r: dict(shot="portillos", cam=[[0, 1.5, 3.4, 5, 1.5, 1.9, -2.2], [8, 2.6, 3, 4, 1.5, 2, -2.2]], lap=-5, error=r(w("f4", "mal") - .4), tropas=-9, hito=[[0, 4, 1.4]], point=0, wow=r(w("f4", "mal"))), ov(("stamp", "EL MAPA ESTABA MAL", w("f4", "mal"), R_, dict(y=210, size=90, hasta=w("f4", "Costa") - .2)), ("chip", "LA EMPRESA RECONOCIÓ EL ERROR", w("f4", "reconoció"), I_, dict(y=780)), ("big", "A LA HAYA", w("f4", "Haya"), Y_, dict(y=210, size=110))), cut="whip")
sc3("f5", "fr", lambda r: dict(shot="corte", cam=[[0, 4, 6, 14, 2, 3, -4], [6, 7, 4, 8, 6, 2.2, 1]], mazo=r(w("f5", "Rica") - .1), mapa=99, hito=[[0, 2, 5]]), ov(("cnt", 2015, w("f5", "2015"), Y_, dict(x=360, y=230, v0=2010, d=.6, size=100, hasta=w("f5", "2018"))), ("chip", "3 KM² PARA COSTA RICA", w("f5", "Rica"), B_, dict(x=1400, y=230))), cut="diag")
sc3(("f5", "2018"), "fr", lambda r: dict(shot="portillos", cam=[[0, 6, 5, 10, 4, 1.2, 2], [7, 5, 4, 7, 4, 1.4, 2]], lap=-9, tropas=99, plata=r(w("f5", "dólares") - .8), hito=[[0, 1.5, 3.5]], wow=r(w("f5", "pagó"))), ov(("cnt", 378890, w("f5", "378.000"), Y_, dict(x=640, y=230, pre="US$ ", lab="compensación fijada en 2018", d=1.4)), ("stamp", "PAGÓ", w("f5", "pagó"), O_, dict(x=1450, y=700, size=110))), cut="zoom")
sc3("f6", "fr", lambda r: dict(shot="portillos", cam=[[0, 0, 8, 16, 0, 1, -4], [10, -3, 5, 12, -1, 1.5, -3]], lap=-9, error=-9, tropas=-9, retiro=r(S("f6") + 1), hito=[[0, 4, 1.4]], point=r(w("f6", "pantalla"))), ov(("chip", "1.ª COMPENSACIÓN AMBIENTAL DE ESA CORTE", w("f6", "ambiental"), O_, dict(y=200, size=46)), ("big", "MORALEJA: ACTUALIZÁ EL MAPA", w("f6", "Moraleja"), Y_, dict(y=780, size=80))), cut="circle")
mapa("f7", [("", None, 0, mc(-66, -16, 88)), ("f7", "Quedan", 0, mc(-70, -14, 72))], N=7, hito=[(0, *LOC[7], 0), (T0("f7", "Francia"), *LOC[12], 2.6), (T0("f7", "García"), *LOC[11], 2.6), (T0("f7", "Artigas"), *LOC[10], 2), (T0("f7", "Rosa"), *LOC[9], 2.6), (T0("f7", "sur"), *LOC[8], 2.6), (T0("f7", "Maps"), *LOC[7], 3)], wow=T0("f7", "pesadas"),
     o=ov(("chip", "VAMOS POR LA MITAD", w("f7", "mitad"), Y_, dict(y=200)), ("stamp", "QUEDAN 6", w("f7", "Quedan"), R_, dict(x=1450, y=760, size=100))), cut="zoom")

# ============================ 6 BOLIVIA
scr("g1", "2026-12-18-bolivia", 1, 9, o=ov(("chip", "LA ARMADA DE BOLIVIA", w("g1", "Armada"), Y_, dict(y=200, hasta=w("g1", "efectivos"))), ("cnt", 6000, w("g1", "seis"), O_, dict(x=500, y=250, lab="efectivos", pre="≈")), ("cnt", 200, w("g1", "doscientos"), R_, dict(x=1450, y=250, suf=" años"))))
scr("g2", "2026-12-18-bolivia", 3, 7, o=ov(("stamp", "SIN MAR", w("g2", "mar"), R_, dict(x=1400, y=230, size=110)), ("chip", "GUERRA DEL PACÍFICO · 1879", w("g2", "1879"), I_, dict(y=780)), ("cnt", 400, w("g2", "cuatrocientos"), Y_, dict(x=1400, y=480, suf=" km de costa", pre="≈"))), cut="whip")
scr(("g2", "Titicaca"), "2026-12-18-bolivia", 2, 5, o=ov(("cnt", 3800, w("g2", "ochocientos") - .5, Y_, dict(y=230, suf=" m", pre="+", lab="lago Titicaca")),), cut="up")
scr("g2b", "2026-12-18-bolivia", 7, 10, o=ov(("cnt", 13000, w("g2b", "trece"), B_, dict(y=230, suf=" km", lab="de ríos navegables", pre="≈")), ("big", "NUNCA VIO UNA OLA", w("g2b", "ola"), Y_, dict(y=780, size=86))), cut="zoom")
scr("g3", "2026-12-18-bolivia", 5, 12, o=ov(("chip", "PERÚ LE CEDIÓ UNA PLAYA", w("g3", "playa"), B_, dict(y=200, hasta=w("g3", "Cinco"))), ("card", "PRESTADA HASTA", "2091", w("g3", "2091"), Y_, dict(x=110, y=170, w=400, h=190)), ("stamp", "SIN SOBERANÍA", w("g3", "soberanía"), R_, dict(x=1380, y=260, size=84)), ("big", "ABANDONADA", w("g3", "abandonada"), I_, dict(y=780, size=90))), cut="diag")
@sc2("g3b", "kraft")
def g3b(c, t):
    for i, (s_, wd) in enumerate((("UNA PLAYA PRESTADA", "playa"), ("DE UN PAÍS QUE NO ES EL TUYO", "país"), ("PARA UNA ARMADA SIN MAR", "Armada"))): big(c, s_, W / 2, 260 + i * 210, 84, [C_, Y_, R_][i], K(t, w("g3b", wd) - .2))
    stamp(c, "¿DEMASIADO?", W / 2, 890, prog(t, w("g3b", "demasiado") - .1, w("g3b", "demasiado") + .2), I_, 96)
scr("g4", "2026-12-18-bolivia", 4, 9, o=ov(("chip", "PUERTO DE ARICA (CHILE)", w("g4", "Arica"), B_, dict(y=200)), ("cnt", 73, w("g4", "setenta"), Y_, dict(x=1450, y=330, suf=" %", pre="+", lab="de la carga es boliviana", v0=0))), cut="whip")
@sc2("g5", "papel")
def g5(c, t): posturas(c, t, w("g5", "Bolivia"), w("g5", "Chile"), "BOLIVIA", "Volver al mar es un objetivo permanente e irrenunciable.", "CHILE", "Rige el tratado de 1904; la Corte dijo en 2018 que no está obligado a negociar.", "BO", "CL"); nota(c, "Los Tiempos, 1/11/2026 · CIJ, fallo del 1/10/2018")
scr("g6", "2026-12-18-bolivia", 6, 10, o=ov(("cnt", 1978, w("g6", "1978"), R_, dict(x=1450, y=250, v0=1950, d=.8, lab="sin embajadores desde")), ("stamp", "TODAVÍA NO PASÓ", w("g6", "pasó"), I_, dict(y=780, size=84))), cut="zoom")

# ============================ 5 TIWINTZA
mapa("h1", [("", None, 0, mc(-74, -6, 36)), ("h1", "misterio", 0, mc(-78.3, -3.6, 16))], hl=[("EC", T0("h1", "cinco") + .3, None), ("PE", T0("h1", "cinco") + .6, None)], N=5, tpin=T0("h1", "misterio"), hito=hop_to(5, T0("h1", "Número")),
     o=ov(("big", "VUELVE EL MISTERIO", w("h1", "misterio"), Y_, dict(y=210, size=90))))
mapa("h2", [("", None, 0, mc(-78.3, -3.6, 18)), ("h2", "Cordillera", 0, mc(-78.3, -3.5, 13, sx=2))], hl=[("EC", -5, None), ("PE", -5, None)], N=5, hito=[(0, *LOC[5], 0)], wow=T0("h2", "marcar"),
     o=ov(("cnt", 1995, w("h2", "1995"), R_, dict(x=360, y=230, v0=1990, d=.6, size=100)), ("chip", "POCO MÁS DE UN MES", w("h2", "mes"), I_, dict(x=1400, y=230)), ("chip", "CORDILLERA DEL CÓNDOR", w("h2", "Cóndor"), O_, dict(y=780)), ("stamp", "FRONTERA SIN TERMINAR", w("h2", "marcar"), R_, dict(y=560, size=80))), cut="whip")
@sc2("h2b", "papel")
def h2b(c, t):
    T(c, "LA ÚLTIMA GUERRA ENTRE DOS PAÍSES DE SUDAMÉRICA", W / 2, 200, 56, INK, K(t, S("h2b")), anchor="c", font=FT, shadow=False)
    kv = K(t, S("h2b") + .2) * OUT(t, w("h2b", "cuatro") - .6, .3)
    if kv > 0: flagbox(c, 430, 470, 380, "EC", kv); flagbox(c, 1110, 470, 380, "PE", kv); T(c, "VS", W / 2, 620, 110, RED, kv, anchor="c", font=FT, shadow=False); T(c, "ECUADOR", 620, 760, 48, INK, kv, anchor="c", font=FT, shadow=False); T(c, "PERÚ", 1300, 760, 48, INK, kv, anchor="c", font=FT, shadow=False); T(c, "1995", W / 2, 820, 80, INK, kv, anchor="c", font=FT, shadow=False)
    stamp(c, "CIFRAS EN DISCUSIÓN", W / 2, 360, prog(t, w("h2b", "discuten") - .1, w("h2b", "discuten") + .2), R_, 70)
    k0 = w("h2b", "cuatro") - .2; T(c, "4 PAÍSES GARANTES", W / 2, 540, 60, INK, K(t, k0), anchor="c", font=FT, shadow=False)
    for i, (cd, nm, wd) in enumerate((("AR", "Argentina", "Argentina"), ("BR", "Brasil", "Brasil"), ("CL", "Chile", "Chile"), ("US", "EE.UU.", "Unidos"))):
        k = K(t, w("h2b", wd) - .2, .4); x = 250 + i * 380
        if k > 0: c.save(); c.translate(x + 120, 700 + 60 * (1 - eout(k))); flagbox(c, -120, -75, 240, cd, k); c.restore(); T(c, nm, x + 120, 830, 44, INK, k, anchor="c", shadow=False)
    nota(c, "Primicias, 26/1/2025")
sc3("h3", "fr", lambda r: dict(shot="tiwintza", cam=[[0, 0, 12, 18, 0, 0, 0], [9, 3, 7, 10, 0, .5, 0]], cerca=r(w("h3", "kilómetro") - .6), ec=r(w("h3", "Tiwintza") - .2), obel=r(w("h3", "Tiwintza")), hito=[[0, 4.6, 4.6]], wow=r(w("h3", "Perú"))), ov(("chip", "PAZ DE BRASILIA · 1998", w("h3", "Brasilia"), I_, dict(y=200)), ("stamp", "ÚNICA EN EL MUNDO", w("h3", "única"), R_, dict(x=1450, y=300, size=70)), ("tag", "cerca", "1 KM²", w("h3", "kilómetro"), Y_), ("big", "DENTRO DE PERÚ", w("h3", "Perú"), R_, dict(y=780, size=86))), cut="zoom")
sc3("h4", "fr", lambda r: dict(shot="tiwintza", cam=[[0, 1, 5, 9, 0, 3, 0], [9, 3, 4, 8, 1.6, 2, 1]], cerca=-5, ec=-5, obel=-5, escritura=r(w("h4", "dueño") - .2), cuna=r(w("h4", "bebé") - .3), hito=[[0, 4.6, 4.6]], wow=r(w("h4", "peruano"))), ov(("chip", "LA LETRA CHICA", w("h4", "letra"), I_, dict(y=200, hasta=w("h4", "dueño"))), ("stamp", "SOBERANÍA: PERÚ", w("h4", "soberanía"), R_, dict(x=480, y=640, size=70)), ("tag", "cuna", "SERÍA PERUANO", w("h4", "peruano"), R_)), cut="up")
sc3("h5", "fr", lambda r: dict(shot="tiwintza", cam=[[0, 0, 9, 9, 0, .5, 0], [12, 0, 7, 7, 0, .5, .5]], cerca=-5, ec=-5, obel=-5, minas=r(w("h5", "852") - .8), desmina=r(w("h5", "2018") - 2.6), hito=[[0, 4.6, 4.6]], wow=r(w("h5", "minas"))), ov(("cnt", 140, w("h5", "ciento"), O_, dict(x=360, y=230, suf=" canchas", lab="1 km²")), ("cnt", 852, w("h5", "852"), R_, dict(x=1450, y=230, lab="minas desactivadas")), ("chip", "≈6 POR CANCHA", w("h5", "seis"), Y_, dict(x=1450, y=480)), ("chip", "LA ÚLTIMA: 2018", w("h5", "2018"), O_, dict(y=780))), cut="whip")
sc3("h5b", "fr", lambda r: dict(shot="tiwintza", cam=[[0, -2, 22, 28, 0, 0, -2], [11, 4, 14, 22, 0, 0, 0]], cerca=-5, ec=-5, obel=-5, hito=[[0, 4.6, 4.6]]), ov(("tag", "obelisco", "LUGAR DE MEMORIA", w("h5b", "parque"), Y_), ("big", "UN PAÍS ADENTRO DE OTRO…", w("h5b", "pedazo"), C_, dict(y=210, size=80)), ("stamp", "…AL QUE CASI NADIE PUEDE IR", w("h5b", "ir"), R_, dict(y=780, size=70))), cut="zoom")
mapa("h6", [("", None, 0, mc(-78.3, -3.6, 14)), ("h6", "dibujar", -.5, mc(-73, -40, 50))], hl=[("EC", -5, T0("h6", "punta")), ("PE", -5, T0("h6", "punta"))], N=5, hito=[(0, *LOC[5], 0), (T0("h6", "marcada"), -77.5, -4.5, 1.2), (T0("h6", "punta"), -76.5, -5.0, 1.2), (T0("h6", "dibujar") + 1, *LOC[4], 3)], up=T0("h6", "funcionó"),
     o=ov(("stamp", "Y FUNCIONÓ", w("h6", "funcionó"), O_, dict(y=230, size=100)), ("big", "PERO NO TODAS SE TERMINARON DE DIBUJAR", w("h6", "dibujar") - .4, C_, dict(y=780, size=62))), cut="circle")

# ============================ 4 CAMPO DE HIELO SUR
mapa("j1", [("", None, 0, mc(-68, -40, 50)), ("j1", "hueco", -.4, mc(-72.5, -48.5, 17))], hl=[("AR", T0("j1", "cinco"), None), ("CL", T0("j1", "cinco") + .3, None)], N=4, tpin=T0("j1", "hueco"), hito=hop_to(4, T0("j1", "Número")),
     o=ov(("cnt", 5000, w("j1", "cinco"), B_, dict(y=230, pre="+", suf=" km de frontera")), ("stamp", "Y UN HUECO", w("j1", "hueco"), R_, dict(y=780, size=100))))
scr("j2", "2026-12-19-hielo", 0, 6, o=ov(("chip", "CAMPO DE HIELO SUR", w("j2", "Sur"), B_, dict(y=200)),), cut="whip")
scr(("j2", "Entre"), "2026-12-19-hielo", 1, 8, o=ov(("chip", "FITZ ROY → MURALLÓN", w("j2", "Murallón"), I_, dict(y=200)), ("cnt", 65, w("j2", "sesenta"), R_, dict(x=1450, y=330, pre="≈", suf=" km", lab="en línea recta")), ("stamp", "SIN TRAZAR", w("j2", "trazada"), R_, dict(y=780, size=90))), cut="zoom")
scr("j3", "2026-12-19-hielo", 3, 12, o=ov(("chip", "ACUERDO DE 1998", w("j3", "1998"), I_, dict(y=200, hasta=w("j3", "rectángulo"))), ("big", "“LO DEFINIMOS DESPUÉS”", w("j3", "después"), Y_, dict(y=200, size=72, hasta=w("j3", "Pasaron") - .2)), ("cnt", 28, w("j3", "veintiocho"), R_, dict(y=230, suf=" años")), ("stamp", "EL MAPA NO ESTÁ", w("j3", "mapa", 1), R_, dict(y=780, size=80))), cut="up")
scr("j4", "2026-12-19-hielo", 2, 8, o=ov(("cnt", 1600, w("j4", "seiscientos") - .4, B_, dict(x=500, y=230, suf=" m de hielo", pre="hasta ")), ("chip", "5 VECES LA TORRE MÁS ALTA DE SANTIAGO", w("j4", "Cinco"), Y_, dict(y=780, size=44))), cut="diag")
scr("j4b", "2026-12-19-hielo", 7, 11, o=ov(("chip", "EL CHALTÉN", w("j4b", "Chaltén"), Y_, dict(y=200)), ("cnt", 75, w("j4b", "tres"), R_, dict(x=1450, y=300, suf=" %", lab="entra por pasos no habilitados")), ("nota", "Dato de Conaf citado por un senador chileno (BioBio, 10/12/2026)")), cut="whip")
scr("j5", "2026-12-19-hielo", 4, 7, o=ov(("chip", "DICIEMBRE DE 2026", w("j5", "diciembre"), R_, dict(y=200)), ("stamp", "RECLAMO FORMAL DE CHILE", w("j5", "formal"), R_, dict(x=1380, y=320, size=64))), cut="zoom")
scr(("j5", "Para"), "2026-12-19-hielo", 6, 8, o=ov(("chip", "ARGENTINA: PARQUE NACIONAL LOS GLACIARES", w("j5", "Glaciares"), B_, dict(y=200, size=44)), ("chip", "CHILE: PUESTO DE CARABINEROS", w("j5", "Carabineros"), R_, dict(y=780, size=44))), cut="circle")
scr("j6", "2026-12-19-hielo", 8, 8, o=ov(("big", "UNA CASA SIN CERRADURA", w("j6", "casa"), C_, dict(y=210, size=86)),), cut="diag")
sc3("j7", "fr", lambda r: dict(shot="corte", cam=[[0, 0, 9, 24, 0, 5, -12], [8, 2, 6, 15, 0, 4, -12]], mapa=99, hito=[[0, -4, 9], [r(w("j7", "Holanda")), 0, 2], [99, 0, 2]], up=r(w("j7", "mediador"))), ov(("stamp", "QUEDAN 3", w("j7", "tres"), R_, dict(x=1450, y=260, size=100)), ("chip", "LA HAYA (PAÍSES BAJOS)", w("j7", "Holanda"), I_, dict(y=780)), ("chip", "…O UN MEDIADOR", w("j7", "mediador"), Y_, dict(x=480, y=260))), cut="zoom")

# ============================ 3 QUITASUEÑO
mapa("k1", [("", None, 0, mc(-78, 8, 36)), ("k1", "roca", -.3, mc(-81, 13.5, 17))], hl=[("CO", T0("k1", "tres"), None), ("NI", T0("k1", "tres") + .3, None)], N=3, tpin=T0("k1", "roca"), hito=hop_to(3, T0("k1", "Número")),
     o=ov(("big", "¿CUÁNTO MAR DA UNA ROCA?", w("k1", "mar"), C_, dict(y=210, size=90))))
scr("k2", "2026-12-19-quitasueno", 0, 9, o=ov(("chip", "QUITASUEÑO", w("k2", "Quitasueño"), Y_, dict(y=200)), ("tag", "roca", "≈1 M²", w("k2", "cuadrado"), R_) if False else ("card", "LA ROCA", "≈1 m²", w("k2", "cuadrado"), R_, dict(x=110, y=170, w=360, h=180)), ("chip", "ASOMA CON MAREA ALTA", w("k2", "alta"), B_, dict(y=780))), cut="whip")
scr("k3", "2026-12-19-quitasueno", 0, 10, tshift=2.5, o=ov(("chip", "12 MILLAS DE MAR TERRITORIAL", w("k3", "territorial"), B_, dict(y=200)), ("cnt", 1550, w("k3", "mil"), Y_, dict(x=1450, y=360, pre="≈", suf=" km²", lab="de mar")), ("stamp", "CASI COMO BOGOTÁ", w("k3", "Bogotá"), R_, dict(y=780, size=80))), cut="zoom")
scr("k3b", "2026-12-19-quitasueno", 7, 8, o=ov(("stamp", "BAJO EL AGUA = NADA", w("k3b", "nada"), R_, dict(y=230, size=90)), ("chip", "SE DISCUTE CADA CENTÍMETRO", w("k3b", "centímetro"), I_, dict(y=780))), cut="up")
scr("k4", "2026-12-19-quitasueno", 4, 10, o=ov(("cnt", 2012, w("k4", "2012"), I_, dict(x=360, y=230, v0=2000, d=.6, size=100)), ("cnt", 75000, w("k4", "setenta"), R_, dict(x=1400, y=230, pre="≈", suf=" km²", lab="para Nicaragua")), ("chip", "CASI UN PANAMÁ", w("k4", "Panamá"), Y_, dict(x=1400, y=480)), ("big", "ISLAS Y ROCAS: COLOMBIA", w("k4", "Colombia"), B_, dict(y=780, size=80))), cut="diag")
scr("k4b", "2026-12-19-quitasueno", 6, 9, o=ov(("chip", "PESCA · FONDO DEL MAR · RUTAS", w("k4b", "pesca"), B_, dict(y=200)), ("big", "UNA LÍNEA EN EL AGUA = LA HELADERA", w("k4b", "heladera"), Y_, dict(y=780, size=70))), cut="zoom")
scr("k5", "2026-12-19-quitasueno", 2, 10, o=ov(("chip", "DECRETO DE COLOMBIA (1/12/2026)", w("k5", "decreto"), B_, dict(y=200, hasta=w("k5", "rechazó"))), ("stamp", "NICARAGUA LO RECHAZA", w("k5", "rechazó"), R_, dict(y=210, size=76, hasta=w("k5", "catorce"))), ("big", "14/12: RUPTURA DE RELACIONES", w("k5", "catorce"), R_, dict(y=780, size=76))), cut="whip")
scr("k6", "2026-12-19-quitasueno", 8, 9, o=ov(("chip", "COLOMBIA: RESPETA EL FALLO", w("k6", "fallo"), B_, dict(x=520, y=220, size=44)), ("chip", "NICARAGUA: NO", w("k6", "no"), R_, dict(x=1400, y=220, size=44)), ("big", "LO QUE VIENE ES MÁS GRANDE", w("k6", "grande"), Y_, dict(y=780, size=80))), cut="circle")

# ============================ 2 MEDIO PAÍS EN LA HAYA
mapa("l1", [("", None, 0, mc(-84, 12, 34)), ("l1", "mitad", -.3, mc(-88.5, 16, 15))], hl=[("BZ", T0("l1", "mitad"), None), ("GT", T0("l1", "mitad") + .3, None)], N=2, tpin=T0("l1", "mitad"), hito=hop_to(2, T0("l1", "Número")),
     o=ov(("big", "PEDIR LA MITAD DE UN PAÍS", w("l1", "mitad"), R_, dict(y=210, size=90))))
sc3("l2", "fr", lambda r: dict(shot="corte", cam=[[0, -2, 11, 13, -2.5, 0, 0], [9, -2, 9, 9, -2.5, 0, 0]], mapa=r(S("l2") - .5), mitad=r(w("l2", "mitad") - .4), balanza=99, hito=[[0, 3, 4]]), ov(("tag", "guate", "GUATEMALA", w("l2", "Guatemala"), B_, dict(dx=-90)), ("tag", "belice", "BELICE", w("l2", "Belice"), R_), ("cnt", 11000, w("l2", "once"), OR_, dict(x=1450, y=230, pre="+", suf=" km²", lab="reclamados")), ("stamp", "LA MITAD", w("l2", "mitad"), R_, dict(x=1450, y=760, size=100))), cut="whip")
@sc2("l3", "papel")
def l3_(c, t): bars(c, t, S("l3"), [("Guatemala (2018): ganó el SÍ", .9588, "95,88 %", BLUE, w("l3", "noventa")), ("…pero votó", .2665, "26,65 %", STEEL, w("l3", "cuatro") - .4), ("Belice (2019): ganó el SÍ", .5537, "55,37 %", RED, w("l3", "cincuenta"))], "LAS CONSULTAS PARA IR A LA CORTE", y=300, src="Resultados oficiales de las consultas de 2018 (Guatemala) y 2019 (Belice)")
sc3("l4", "fr", lambda r: dict(shot="corte", cam=[[0, 6, 6, 12, 5, 2.4, -2], [10, 3, 5, 9, 4, 2.4, -2]], mazo=r(w("l4", "febrero")), mapa=99, hito=[[0, 2, 4]], wow=r(w("l4", "bandera"))), ov(("big", "FEB. 2027: AUDIENCIAS", w("l4", "febrero"), Y_, dict(y=210, size=90)), ("chip", "FALLO: ¿FINES DE 2027 O 2028?", w("l4", "año"), I_, dict(y=400)), ("stamp", "UNA BANDERA = PROTESTA", w("l4", "bandera"), R_, dict(y=780, size=70))), cut="zoom")
sc3("l4b", "fr", lambda r: dict(shot="corte", cam=[[0, 0, 4, 22, 0, 5, -10], [12, 0, 8, 14, 0, 6, -14]], mapa=99, hito=[[0, 0, 9], [r(w("l4b", "países")), 0, 4], [99, 0, 4]], up=r(w("l4b", "desobedece"))), ov(("chip", "TRIBUNAL DE LA ONU", w("l4b", "Unidas"), B_, dict(y=200, hasta=w("l4b", "Sus"))), ("big", "FALLOS OBLIGATORIOS", w("l4b", "obligatorios"), O_, dict(y=210, size=80, hasta=w("l4b", "policía"))), ("stamp", "SIN POLICÍA", w("l4b", "policía"), R_, dict(y=210, size=90))), cut="up")
scr("l5", "2026-12-19-esequibo1", 0, 9, o=ov(("chip", "EL ESEQUIBO", w("l5", "Esequibo"), Y_, dict(y=200)), ("cnt", 160000, w("l5", "ciento"), R_, dict(x=1450, y=330, pre="≈", suf=" km²")), ("chip", "2/3 DE GUYANA · CASI UN URUGUAY", w("l5", "Uruguay"), I_, dict(y=780))), cut="whip")
scr("l6", "2026-12-19-esequibo1", 4, 6, o=ov(("cnt", 1899, w("l6", "1899"), I_, dict(x=1450, y=230, v0=1850, d=.6, lab="laudo arbitral")), ("stamp", "VENEZUELA: NULO", w("l6", "nulo"), R_, dict(x=480, y=760, size=70))), cut="zoom")
scr(("l6", "Guyana"), "2026-12-19-esequibo1", 11, 7, o=ov(("chip", "GUYANA: VÁLIDO Y DEFINITIVO", w("l6", "válido"), B_, dict(y=200)), ("big", "Y DEBAJO… PETRÓLEO", w("l6", "petróleo"), I_, dict(y=780, size=80))), cut="up")
scr("l6b", "2026-12-20-esequibo2", 0, 10, o=ov(("chip", "MENOS DE 1 MILLÓN DE HABITANTES", w("l6b", "millón"), B_, dict(y=200)), ("big", "≈1 BARRIL POR DÍA POR HABITANTE", w("l6b", "barril"), Y_, dict(y=780, size=70)), ("stamp", "¿CEDER?", w("l6b", "ceder"), R_, dict(x=1450, y=400, size=110))), cut="diag")
scr("l7", "2026-12-20-esequibo2", 6, 10, o=ov(("stamp", "SIN SENTENCIA TODAVÍA", w("l7", "sentencia"), R_, dict(y=230, size=80, hasta=w("l7", "Así"))), ("chip", "SE ESPERA PARA COMIENZOS DE 2027", w("l7", "comienzos"), I_, dict(y=780, hasta=w("l7", "Así"))), ("big", "2027: DOS RECLAMOS GIGANTES EN LA HAYA", w("l7", "Así"), Y_, dict(y=230, size=66))), cut="zoom")

# ============================ 1 BEAGLE
mapa("m1", [("", None, 0, mc(-67, -45, 50)), ("m1", "Beagle", -.5, mc(-67.6, -54, 16))], hl=[("AR", T0("m1", "1978"), None), ("CL", T0("m1", "1978") + .3, None)], N=1, tpin=T0("m1", "Beagle"), hito=hop_to(1, T0("m1", "llegamos")),
     o=ov(("cnt", 1978, w("m1", "1978"), R_, dict(y=230, v0=1900, d=1, size=120, lab="diciembre", hasta=w("m1", "Beagle"))), ("chip", "CANAL BEAGLE", w("m1", "Beagle"), B_, dict(y=200))))
sc3(("m1", "tres"), "fr", lambda r: dict(shot="beagle", sky="alba", cam=[[0, -3, 10, 14, 1, 0, -6], [6, 4, 8, 12, 2, 0, -6]], hito=None), ov(("tag", "isla1", "PICTON", w("m1", "Picton"), Y_), ("tag", "isla2", "NUEVA", w("m1", "Nueva"), Y_), ("tag", "isla3", "LENNOX", w("m1", "Lennox"), Y_)), cut="zoom")
sc3("m2", "fr", lambda r: dict(shot="beagle", sky="alba", cam=[[0, 12, 12, 16, 3, 0, -6], [10, 18, 9, 4, 3, 0, -6]], hito=[[0, 3, 2]]), ov(("chip", "CASI NO VIVE NADIE", w("m2", "nadie"), I_, dict(y=200, hasta=w("m2", "Atlántico"))), ("big", "LA LÍNEA DEL MAR → ATLÁNTICO", w("m2", "Atlántico"), B_, dict(y=210, size=70)), ("stamp", "SOBERANÍA", w("m2", "soberanía"), R_, dict(y=780, size=96))), cut="whip")
@sc2("m3", "papel")
def m3(c, t):
    T(c, "1977–1978", W / 2, 180, 70, INK, K(t, S("m3")), anchor="c", font=FT, shadow=False); line(c, [(200, 420), (200 + 1520 * eout(prog(t, S("m3"), S("m3") + 3)), 420)], INK, 8)
    for i, (x, y_, s1, s2, col, tt) in enumerate(((330, "1977", "LAUDO ARBITRAL", "las islas, para Chile", B_, w("m3", "1977")), (960, "ENE. 1978", "ARGENTINA LO DECLARA", "NULO", R_, w("m3", "nulo") - .6), (1590, "DIC. 1978", "DOS PAÍSES", "MOVILIZADOS", OR_, w("m3", "movilizados") - .4))):
        k = K(t, tt)
        if k > 0: disc(c, x, 420, 26, col, k); T(c, y_, x, 360, 52, col, k, anchor="c", font=FT, shadow=False); rr(c, x - 270, 500 + 30 * (1 - k), 540, 210, 14, CREAM, k, INK, 4); T(c, s1, x, 580 + 30 * (1 - k), 40, INK, k, anchor="c", shadow=False); T(c, s2, x, 660 + 30 * (1 - k), 50, col, k, anchor="c", font=FT, shadow=False)
    nota(c, "Meganoticias, 27/8/2026 · MIT CASCON")
sc3(("m3", "Buques"), "fr", lambda r: dict(shot="beagle", cam=[[0, 0, 6, 22, 0, 1, -4], [8, 0, 4, 15, 0, 1, -3]], flota=r(w("m3", "Buques") - 1.2)), ov(("chip", "BUQUES EN EL MAR", w("m3", "Buques"), B_, dict(x=520, y=200)), ("chip", "SOLDADOS EN LA CORDILLERA", w("m3", "Soldados"), R_, dict(x=1400, y=200))), cut="zoom")
sc3("m4", "fr", lambda r: dict(shot="beagle", cam=[[0, -6, 3, 14, 0, 1.4, 0], [9, -2, 2.4, 9, 0, 1.6, 0]], flota=-6, hito=[[0, 0, 5]], sad=0, paloma=99), ov(("cnt", 22, w("m4", "veintidós") - .4, R_, dict(x=360, y=230, v0=21, d=.6, pre="", suf=" DIC.", size=96, lab="noche del 21 al 22")), ("big", "OPERACIÓN SOBERANÍA", w("m4", "Soberanía"), R_, dict(y=780, size=96))), cut="whip")
sc3("m5", "fr", lambda r: dict(shot="beagle", cam=[[0, -4, 4, 16, 0, 3, 0], [6, 0, 5, 18, 0, 3, -2], [13, 3, 6, 22, 0, 2, -4]], flota=-6, paloma=r(w("m5", "mediador") - 1.5), vuelta=r(w("m5", "adelante") - .8), alba=r(w("m5", "adelante")), hito=[[0, 0, 5]], sad=0, up=r(w("m5", "adelante") + .5)), ov(("chip", "22/12/1978: EL PAPA ANUNCIA UN MEDIADOR", w("m5", "mediador"), Y_, dict(y=200, size=46)), ("stamp", "NO SIGUIÓ ADELANTE", w("m5", "adelante"), O_, dict(y=780, size=80))), cut="circle")
sc3("m5b", "fr", lambda r: dict(shot="beagle", sky="alba", cam=[[0, 10, 4, 12, 0, 3, -2], [12, 6, 5, 16, 0, 3, -4]], paloma=r(S("m5b") - 3), hito=[[0, 0, 5]]), ov(("chip", "ACTA DE MONTEVIDEO · ENERO DE 1979", w("m5b", "Montevideo"), B_, dict(y=200, size=46)), ("stamp", "SIN USAR LA FUERZA", w("m5b", "fuerza"), O_, dict(x=1400, y=400, size=70)), ("cnt", 6, w("m5b", "seis"), Y_, dict(y=780, pre="casi ", suf=" años", lab="de negociación"))), cut="zoom")
@sc2("m6", "papel")
def m6(c, t):
    big(c, "1984: TRATADO DE PAZ Y AMISTAD", W / 2, 210, 80, C_, K(t, w("m6", "1984") - .2)); T(c, "Islas para Chile · Argentina mantuvo derechos sobre el Atlántico", W / 2, 330, 40, INK, K(t, w("m6", "Atlántico") - .4), anchor="c", shadow=False)
    T(c, "PLEBISCITO EN ARGENTINA", W / 2, 470, 52, INK, K(t, w("m6", "plebiscito") - .3), anchor="c", font=FT, shadow=False); gente(c, t, w("m6", "plebiscito"), 10, 8, x0=330, y0=900, s=190, step=140, col=TEAL); stamp(c, "8 DE CADA 10: SÍ", W / 2, 590, prog(t, w("m6", "sí") - .1, w("m6", "sí") + .2), O_, 70)
sc3("m6b", "fr", lambda r: dict(shot="beagle", sky="alba", cam=[[0, 0, 14, 24, 0, 0, -6], [12, -6, 10, 20, 2, 0, -6]], hito=[[0, 0, 5]]), ov(("stamp", "MARCO VIGENTE", w("m6b", "vigente"), O_, dict(y=230, size=96)), ("big", "UNA LÍNEA TRANQUILA EN EL AGUA", w("m6b", "tranquila"), C_, dict(y=780, size=72))), cut="whip")
@sc2("m7", "noche")
def m7(c, t):
    k = K(t, S("m7")); rr(c, W / 2 - 300, 170 + 40 * (1 - k), 600, 460, 24, WH, k, INK, 6); rr(c, W / 2 - 300, 170 + 40 * (1 - k), 600, 120, 24, RED, k)
    for i in range(6): disc(c, W / 2 - 220 + i * 88, 170 + 40 * (1 - k), 14, INK, k)
    T(c, "DICIEMBRE", W / 2, 255 + 40 * (1 - k), 64, WH, k, anchor="c", font=FT, shadow=False); T(c, "22", W / 2, 540 + 40 * (1 - k), 240, INK, k, anchor="c", font=FT, shadow=False)
    cnt(c, t, W / 2, 800, 110, 48, w("m7", "cuarenta") - .4, 1.2, Y_, suf=" años", lab="1978 → 2026")
    if t > w("m7", "cerca") - .3: big(c, "TAN CERCA DE UNA GUERRA…", W / 2, 300, 84, R_, K(t, w("m7", "cerca") - .3) * OUT(t, w("m7", "frenar") - .2, .3))
    stamp(c, "…Y SE PUDO FRENAR", W / 2, 300, prog(t, w("m7", "frenar") - .1, w("m7", "frenar") + .2), O_, 100)

# ============================ FINAL
mapa("z1", [("", None, 0, mc(-66, -16, 92)), ("z1", "tres", 0, mc(-66, -18, 80, sx=6))], N=0, hito=[(0, *LOC[1], 0), (T0("z1", "Doce") + .8, -60, -15, 4)], up=T0("z1", "historias"),
     o=ov(("cnt", 12, w("z1", "Doce"), R_, dict(x=1500, y=250, suf=" fronteras")), ("chip", "3 LECCIONES", w("z1", "tres"), Y_, dict(x=1500, y=470))))
scr("z2", "2026-12-18-amazonas", 0, 7, tshift=-1, o=ov(("big", "1. LA NATURALEZA NO LEE TRATADOS", w("z2", "naturaleza"), C_, dict(y=210, size=70)),), cut="whip")
sc3(("z2", "Dos"), "fr", lambda r: dict(shot="portillos", cam=[[0, 1.5, 3.4, 5, 1.5, 1.9, -2.2], [8, 2.2, 3.2, 4.4, 1.5, 2, -2.2]], lap=-5, error=r(w("z2", "dibujado") - 1), tropas=99, hito=[[0, 4, 1.4]], point=0), ov(("big", "2. LOS ERRORES DE AYER", w("z2", "Dos"), Y_, dict(y=210, size=76)), ("chip", "UN ARROYO CONFUNDIDO · UN MAPA MAL DIBUJADO", w("z2", "arroyo"), I_, dict(y=780, size=42))), cut="zoom")
sc3("z3", "fr", lambda r: dict(shot="corte", cam=[[0, -2, 4, 15, 0, 4, -8], [10, 2, 5, 18, 0, 5, -10]], mazo=r(w("z3", "Cortes")), balanza=r(w("z3", "tratados")), mapa=99, hito=[[0, 0, 5]], up=r(w("z3", "disparos"))), ov(("big", "3. PAPELES, NO SOLDADOS", w("z3", "papeles"), O_, dict(y=210, size=80)), ("stamp", "SIN DISPAROS", w("z3", "disparos"), R_, dict(y=780, size=96))), cut="up")
@sc2("z3b", "papel")
def z3b(c, t):
    T(c, "NOVEDADES DE ESTE MES", 150, 200, 64, INK, K(t, S("z3b")), font=FT, shadow=False)
    for i, (s_, wd, col) in enumerate((("Colombia rompe relaciones con Nicaragua (14/12)", "ruptura", R_), ("Reclamo de Chile en Campo de Hielo Sur (9/12)", "reclamo", B_), ("Perú–Colombia: reunión postergada (3/12)", "postergada", OR_), ("Esequibo: sentencia esperada para 2027", "espera", I_), ("Bolivia–Chile: embajadores pendientes", "Son", O_))):
        k = K(t, w("z3b", wd) - .2 if wd != "Son" else w("z3b", "Son") - .2, .4); y = 300 + i * 120
        if k > 0: disc(c, 190, y, 22, col, k); T(c, s_, 240, y + 16, 46, INK, k, shadow=False)
    stamp(c, "NO SON HISTORIA: SON NOTICIA", 1330, 880, prog(t, w("z3b", "noticia") - .1, w("z3b", "noticia") + .2), R_, 60)
mapa("z4", [("", None, 0, [MX(-60) + 3, 2.4, MZ(-15) + 5, MX(-60), 1.0, MZ(-15)]), ("z4", "comentarios", -.5, [MX(-60) + 1.5, 2.0, MZ(-15) + 4, MX(-60), 1.1, MZ(-15)])], N=0, hito=[(0, -60, -15, 0)], up=T0("z4", "comentarios"), wow=T0("z4", "absurda"),
     o=ov(("big", "¿CUÁL ES LA MÁS ABSURDA?", w("z4", "absurda"), Y_, dict(x=1300, y=230, size=80)), ("chip", "¿HAY UNA EN TU PAÍS?", w("z4", "frontera"), B_, dict(x=1300, y=430)), ("stamp", "TE LEO Y TE RESPONDO", w("z4", "respondo"), R_, dict(x=1300, y=640, size=70))), cut="zoom")
def subs(c, t, A):
    k = K(t, w("z5", "suscribite") - .2); big(c, "SUSCRIBITE A GEOQUARK", 1300, 300, 84, R_, k, sub="nos vemos en la próxima frontera")
mapa("z5", [("", None, 0, [MX(-60) + 1.5, 2.0, MZ(-15) + 4, MX(-60), 1.1, MZ(-15)]), ("z5", "frontera", 0, mc(-62, -18, 60))], N=0, hito=[(0, -60, -15, 0)], up=T0("z5", "Hito"), o=subs, cut="circle")

SFX = [("riser", T0("i3", "horas") - .6, .25), ("impact", T0("i3", "cuarenta"), .3), ("tick", T0("i5", "cuenta"), .15), ("thump", T0("a1", "No"), .3), ("sparkle", T0("a3", "euros"), .2), ("riser", T0("a3b", "despegan") - .5, .25), ("chime", T0("a4", "2017"), .2), ("slide", T0("b5", "pegaron"), .25), ("thump", T0("b6", "barro"), .3), ("glitch", T0("f4", "mal"), .3), ("thump", T0("f5", "Rica"), .35), ("chime", T0("f5", "pagó"), .2), ("thump", T0("h3", "Perú"), .3), ("tick", T0("h5", "852"), .15), ("boom", T0("m4", "Soberanía"), .35), ("sparkle", T0("m5", "mediador"), .25), ("chime", T0("m7", "frenar"), .25), ("pop", T0("z5", "suscribite"), .2)]
