# Escenas del video (se ejecuta dentro de make.py). sc3 = 3D + superposición · sc2 = 2D animado.
P_, L_, S_, W_, M_, T_ = 0xff3d81, 0xffe14d, 0x58c7ff, 0xf8f6ff, 0x53e0b0, 0xff8a3d
def pinlab(L):
    """etiquetas pegadas a ciudades del globo: [(ancla, texto, t, color, dx, dy)]"""
    def f(c, t, A):
        for a, s_, t0, col, dx, dy in L:
            x, y, v = A(a)
            if v: tag(c, s_, x, y, K(t, t0), col, dx, dy, 36)
    return f
def verts(c, L, t, x=110, y=170, cw=480, ch=170, gap=20, vs=70):
    for j, (t0, a, b_, u, col) in enumerate(L): card(c, x, y + j * (ch + gap), cw, ch, a, b_, col, K(t, t0, .45), u, vs)

# ============================ INTRO
def o(c, t, A):
    k = OUT(t, w("i1", "ahora") - .2, .35)
    if k > 0: c.save(); c.translate(W / 2, 250); T(c, "¿ESTÁS QUIETO?", 0, 60, 210, WH, k, anchor="c", font=FT); c.restore()
    x, y, v = A("vos"); tag(c, "VOS", x, y + 30, K(t, w("i1", "ahora")), YEL, 130, -70, 44); t0 = w("i1", "1.700") - .5; cnt(c, t, 1440, 420, 170, 1700, t0, 1.1, YEL, suf=" km/h", lab="cerca del ecuador")
sc3("i1", "calle", lambda r: dict(shot="quieto", viaja=r(w("i1", "viajás") - .2), cam=[[0, [2.2, 1.7, 4.8], [.3, 1.1, 0], 44], [10, [-1.2, 2.2, 7.2], [.2, 1.5, -1], 48]]), o)
def o(c, t, A): x, y, v = A("vos"); tag(c, "VOS", x, y, 1 if v else 0, YEL, 110, -80, 46); stamp(c, "MÁS RÁPIDO QUE UNA BALA", W / 2, 230, prog(t, w("i1", "balas") - .5, w("i1", "balas") - .1), RED, 96, -.03)
sc3(("i1", "Más"), "globo", lambda r: dict(spin=.16, lon=-78, flecha=0, pins=dict(vos=[-78, 0, -1, P_]), ps=1.5, cloud=.6, cam=[[0, [0, 3, 33], [0, 0, 0], 40], [5, [2, 4, 25], [0, 0, 0], 40]]), o, cut="zoom")
def o(c, t, A): big(c, "EL FRENO", W / 2, 250, 170, YEL, prog(t, w("i2", "freno") - .3, w("i2", "freno") + .1))
sc3("i2", "obj", lambda r: dict(shot="boton", baja=r(w("i2", "Vamos") - .3)), o, cut="up")
def o(c, t, A): big(c, "PRIMER SEGUNDO", W / 2, 230, 110, YEL, prog(t, S("i3"), S("i3") + .4))
sc3("i3", "calle", lambda r: dict(shot="freno", stop=r(w("i3", "segundo") + .1), lento=.5), o)
def o(c, t, A): big(c, "PRIMERA HORA", W / 2, 230, 110, SKY, prog(t, w("i3", "hora") - .4, w("i3", "hora")))
sc3(("i3", "primera"), "mar", lambda r: dict(shot="ola", dur=6), o, cut="whip", off=1.5)
def o(c, t, A): big(c, "AÑOS DESPUÉS", W / 2, 200, 110, RED, prog(t, w("i3", "años") - .2, w("i3", "años") + .2))
sc3(("i3", "años", -.6), "globo", lambda r: dict(spin=.03, lon=-40, amp=[[r(w("i3", "océanos") - .2), 0], [r(w("i3", "existir")), 17400]], flujo=r(w("i3", "océanos")), cloud=.3, cam=[[0, [0, 5, 32], [0, 0, 0], 40], [7, [0, 2, 25], [0, 0, 0], 40]]), o, cut="circle")
def o(c, t, A): big(c, "YA ESTÁ FRENANDO", W / 2, 260, 150, RED, prog(t, w("i4", "frenando") - .5, w("i4", "frenando") - .1), "ahora, mientras mirás esto"); chip(c, "MINUTO A MINUTO", W / 2, 190, 60, YEL, K(t, S("i4")) * OUT(t, w("i4", "final")), "c")
sc3("i4", "globo", lambda r: dict(spin=[[0, .10], [12, .03]], lon=-70, luna=[2.7, 20, -.35, .05, 1.5], cam=[[0, [-3, 3, 38], [5, 0, 0], 42], [12, [2, 2, 30], [5, 0, 0], 42]]), o)

# ============================ 1 A MIL POR HORA
def o(c, t, A): chip(c, "¿POR QUÉ NO LO SENTIMOS?", W / 2, 200, 60, YEL, K(t, w("v1", "por") - .1), "c")
sc3("v1", "calle", lambda r: dict(shot="quieto", viaja=0, cam=[[0, [-5, 2.2, 6], [.4, 1.2, 0], 46], [8, [-2.6, 1.6, 4.2], [.4, 1.2, 0], 44]]), o)
def o(c, t, A): x, y, v = A("vos"); tag(c, "VOS", x, y, K(t, S("v2") + .3) if v else 0, YEL, 90, -80, 40); verts(c, [(w("v2", "vuelta") - .2, "una vuelta", "1 DÍA", None, YEL), (w("v2", "40.000") - .3, "en el ecuador mide", "40.000 km", None, SKY)], t, vs=86)
sc3("v2", "globo", lambda r: dict(spin=.14, lon=-110, flecha=0, axis=.2, pins=dict(vos=[-78, 0, .1, P_]), ps=1.5, cam=[[0, [-3, 8, 36], [-4, 0, 0], 40], [9, [-2, 5, 31], [-4, 0, 0], 40]]), o)
@sc2(("v2", "Hacé"), cut="diag")
def argentina(c, t):
    t0 = w("v2", "Argentina") - .4; X = mapa(c, 0, -58, -38.5, 25 + .25 * (t - S("v2"))); f = ease(prog(t, t0, t0 + 2.4)); a, b = (-65.3, -22.2), (-68, -54.8); x0, y0 = X(*a); x1, y1 = X(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); line(c, [(x0, y0), (x1, y1)], RED, 12); disc(c, x0, y0, 16, YEL); disc(c, x1, y1, 20 + 4 * math.sin(t * 8), RED)
    for q in range(3): line(c, [(x1 - 30 + q * 30, y1 - 40 - 18 * ((t * 5 + q) % 2)), (x1 - 30 + q * 30, y1 - 90 - 18 * ((t * 5 + q) % 2))], WH, 6, .7 * (f < 1))
    chip(c, "3.700 km DE PUNTA A PUNTA", 1340, 250, 44, YEL, K(t, t0), "c"); hr = 2.2 * f; big(c, f"{int(hr)} h {int(hr % 1 * 60):02d} min", 1340, 520, 180, WH, K(t, t0 + .2), "a la velocidad del ecuador")
CIU = dict(quito=[-78.5, -.2], cdmx=[-99.1, 19.4], bsas=[-58.4, -34.6])
def o(c, t, A): pinlab([("quito", "QUITO", w("v3", "Quito") - .1, YEL, -120, 60), ("cdmx", "CIUDAD DE MÉXICO", w("v3", "México") - .4, SKY, -120, -60), ("bsas", "BUENOS AIRES", w("v3", "Buenos") - .1, RED, 120, 70)])(c, t, A); verts(c, [(w("v3", "1.670") - .3, "Quito", "1.670 km/h", None, YEL), (w("v3", "1.575") - .3, "Ciudad de México", "1.575 km/h", None, SKY), (w("v3", "1.375") - .3, "Buenos Aires", "1.375 km/h", None, RED)], t, x=1340, y=180, ch=150)
sc3("v3", "globo", lambda r: dict(spin=.005, lon=-74, pins=dict(quito=CIU["quito"] + [r(w("v3", "Quito") - .2), L_], cdmx=CIU["cdmx"] + [r(w("v3", "México") - .4), S_], bsas=CIU["bsas"] + [r(w("v3", "Buenos") - .2), P_]), cam=[[0, [0, 1, 30], [4, -1, 0], 40], [10, [1, -2, 26], [4, -1.6, 0], 40]]), o)
def o(c, t, A): big(c, "0 km/h", 400, 360, 190, RED, prog(t, w("v3", "cero") - .2, w("v3", "cero") + .2), "Polo Sur"); chip(c, "1 VUELTA POR DÍA", 1500, 250, 44, YEL, K(t, w("v3", "vuelta") - .2), "c")
sc3(("v3", "Polo", -.5), "obj", lambda r: dict(shot="pollo"), o, cut="whip")
def o(c, t, A): x, y, v = A("cafe"); tag(c, "TU CAFÉ: NI SE ENTERA", x, y, K(t, w("v4", "café") - .1) * OUT(t, w("v4", "Porque")), YEL, 130, -190, 42); cnt(c, t, 420, 330, 130, 900, w("v4", "900") - .5, .8, SKY, suf=" km/h", lab="velocidad del avión") if t < w("v4", "café") - .2 else None; big(c, "TODO VA JUNTO", W / 2, 250, 130, YEL, prog(t, w("v4", "juntos") - .5, w("v4", "juntos") - .1))
sc3("v4", "obj", lambda r: dict(shot="avion"), o)
def o(c, t, A): big(c, "NO ES LA VELOCIDAD", W / 2, 230, 110, SKY, prog(t, w("v5", "velocidad") - .5, w("v5", "velocidad") - .1) * OUT(t, w("v5", "cambio") - .5)); big(c, "ES EL CAMBIO", W / 2, 230, 140, YEL, prog(t, w("v5", "cambio") - .3, w("v5", "cambio") + .1) * OUT(t, w("v5", "cambio") + 1.6)); stamp(c, "¡FRENAZO!", W / 2, 250, prog(t, w("v5", "frenazo") - .1, w("v5", "frenazo") + .2), RED, 150)
sc3("v5", "obj", lambda r: dict(shot="bus", frena=r(w("v5", "frenazo") - .05)), o)
def o(c, t, A): cnt(c, t, 420, 330, 110, 107000, w("v6", "107.000") - .5, 1, YEL, suf=" km/h", lab="alrededor del Sol") if t < w("v6", "próxima") else None; big(c, "QUIETO, IMPOSIBLE", W / 2, 230, 120, RED, prog(t, w("v6", "quieto") - .3, w("v6", "quieto") + .1))
sc3("v6", "globo", lambda r: dict(orbita=19, spin=.5, orbV=.5, cam=[[0, [-6, 18, 36], [0, 0, 0], 46], [12, [8, 26, 40], [0, 0, 0], 46]]), o)

# ============================ 2 EL BOTÓN
def o(c, t, A): big(c, "EL FRENAZO MÁS GRANDE", W / 2, 230, 120, YEL, prog(t, w("f1", "grande") - .4, w("f1", "grande")))
sc3("f1", "obj", lambda r: dict(shot="boton", baja=20, cam=[[0, [0, 9, 7], [0, 2.2, 0], 48], [7, [5, 4.2, 7.4], [0, 2.2, 0], 44]]), o)
@sc2("f2", "rosa")
def reglas(c, t):
    T(c, "LAS REGLAS", 110, 190, 110, WH, K(t, S("f2")), font=FT); st = t > w("f2", "suelo") + .1; d = (t * 420) if not st else w("f2", "suelo") * 420; y = 800; c.rectangle(0, y, W, 300); c.set_source_rgb(*h(0x8a5f48)); c.fill(); c.rectangle(0, y, W, 34); c.set_source_rgb(*h(0x7fcf6a)); c.fill()
    for i in range(22): x = (i * 110 - (d % 110)); line(c, [(x, y + 60), (x + 50, y + 60)], INK, 10, .35)
    k2 = w("f2", "aire") - .1; mv = lambda t0: max(0, t - max(t0, w("f2", "mar"))) * 120
    stamp(c, "STOP", 960, 935, prog(t, w("f2", "suelo") - .05, w("f2", "suelo") + .25), YEL, 110, -.03)
    kb = OUT(t, w("f2", "suelo") + 1.2)
    if kb > 0: q = .9 + .1 * math.sin(t * 6); c.save(); c.translate(1480, 330); c.scale(q, q); disc(c, 0, 0, 120, INK, kb); disc(c, 0, 0, 108, REDD, kb); T(c, "FRENO", 0, 26, 66, WH, kb, anchor="c", font=FT, shadow=False); c.restore(); chip(c, "BOTÓN MÁGICO", 1480, 500, 44, YEL, K(t, w("f2", "mágico") - .2) * kb, "c")
    L = [("AIRE", "aire", 260, 420), ("MAR", "mar", 640, 420), ("AUTOS", "autos", 1020, 420), ("VOS", "vos", 1400, 420)]
    for j, (n, q, x, y_) in enumerate(L):
        k = K(t, S("f2") + .5 + j * .15) if x != 1400 or t > w("f2", "suelo") + 1.4 else 0
        if k <= 0: continue
        dx = 14 * math.sin(t * 5 + j); c.save(); c.translate(x + dx, 560); s = back(k); c.scale(s, s)
        if j == 0: [line(c, [(-120, -60 + i * 44), (60 + 40 * (i % 2), -60 + i * 44)], WH, 16) for i in range(3)]; [arrow(c, 60 + 40 * (i % 2), -60 + i * 44, 90 + 40 * (i % 2), -60 + i * 44, WH, 14) for i in range(3)]
        elif j == 1:
            c.new_path(); c.move_to(-130, 70); c.line_to(-130, 10); c.curve_to(-60, -10, -20, -110, 70, -90); c.curve_to(20, -60, 40, 0, 120, 70); c.close_path(); c.set_source_rgb(*SEA); c.fill_preserve(); c.set_source_rgb(*WH); c.set_line_width(10); c.stroke()
        elif j == 2: rr(c, -120, -20, 240, 70, 22, REDD, 1, INK, 6); rr(c, -60, -70, 120, 60, 18, ICE, 1, INK, 6); [disc(c, q, 54, 28, INK) for q in (-70, 70)]; [disc(c, q, 54, 12, WH) for q in (-70, 70)]
        else: c.rotate(.35); person(c, 0, 130, 260, YEL, t=t, al=-2.4, ar=2.4, al2=.3 * math.sin(t * 11), ar2=.3 * math.cos(t * 11), face="o")
        c.restore(); kk = K(t, w("f2", q) - .2); chip(c, n, x, 360, 46, YEL, kk, "c"); arrow(c, x - 60, 730, x + 60 + dx, 730, YEL, 14, kk)
    chip(c, "SIGUEN DE LARGO", 830, 260, 50, WH, K(t, w("f2", "seguís") - .2), "c"); chip(c, "EL RESTO ES FÍSICA", 1560, 190, 50, YEL, K(t, w("f2", "física") - .4), "c")
def o(c, t, A):
    for q, n in (("Tres", "3"), ("Dos", "2"), ("Uno", "1"), ("Cero", "0")):
        u = t - w("f3", q) + .1; nx = {"Tres": "Dos", "Dos": "Uno", "Uno": "Cero"}.get(q); du = w("f3", nx) - w("f3", q) if nx else 3
        if 0 < u < du: k = back(clamp(u / .18)); a = 1; c.save(); c.translate(W / 2, 420); c.scale(k, k); T(c, n, 0, 150, 420, RED if n == "0" else WH, a, anchor="c", font=FT); c.restore()
    u = t - w("f3", "Cero")
    if 0 < u < .3: c.set_source_rgba(1, 1, 1, .8 * (1 - u / .3)); c.paint()
sc3("f3", "obj", lambda r: dict(shot="boton", baja=0, press=r(w("f3", "Cero") - .05), cam=[[0, [3, 5, 8.4], [0, 2.5, 0], 44], [4, [1, 3.8, 6.4], [0, 2.4, 0], 42]]), o, cut="fade")
def o(c, t, A): arrow(c, 760, 250, 760 + 400 * K(t, w("f4", "este") - .2), 250, YEL, 26, K(t, w("f4", "este") - .2)); chip(c, "ESTE", 640, 250, 60, YEL, K(t, w("f4", "este") - .2), "c"); big(c, "MÁS RÁPIDO QUE EL SONIDO", W / 2, 440, 110, RED, prog(t, w("f4", "sonido") - .5, w("f4", "sonido") - .1) * OUT(t, w("f4", "gato") - .3)); x, y, v = A("gato"); tag(c, "TU GATO", x, y, K(t, w("f4", "gato") - .1), SKY, -110, -70, 44)
sc3("f4", "calle", lambda r: dict(shot="freno", stop=r(w("f4", "clava")), lento=.13, cam=[[0, [-4.5, 2.2, 8], [.4, 1.5, 0], 48], [4, [-2, 2.6, 8.6], [3, 2.6, 0], 50], [9, [2, 3.6, 11], [7, 3.6, 0], 52]]), o)
@sc2("f5")
def orbita2(c, t):
    cx, cy, R = 960, 2150, 1500; k0 = S("f5"); c.save(); c.new_path(); c.arc(cx, cy, R, 0, PI2); c.clip(); mapa(c, 0, -60, 12, 30, 1, (0, 600, W, 480)); g = cairo.RadialGradient(cx, cy, R - 160, cx, cy, R); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .4, .8, 1, .7); c.set_source(g); c.paint(); c.restore()
    chip(c, "¿VOLÁS AL ESPACIO?", 960, 190, 60, YEL, K(t, w("f5", "espacio") - .3) * OUT(t, w("f5", "mito") + .3), "c"); stamp(c, "MITO", 960, 330, prog(t, w("f5", "mito") - .1, w("f5", "mito") + .2), RED, 170) if t < w("f5", "órbita") - .2 else None
    p0 = (300, cy - math.sqrt(R * R - (300 - cx) ** 2) - 20); t1 = w("f5", "órbita") - .2; q = prog(t, t1, t1 + 2.2); P = [(300 + 1500 * u, p0[1] - 330 * math.sin(u * 1.75) - 60 * u) for u in np.linspace(0, max(.001, q), 50)]
    if q > 0: line(c, P, SKY, 9, .95, [2, 18]); c.save(); c.translate(*P[-1]); c.rotate(.25); rr(c, -60, -18, 90, 36, 18, WH, 1, INK, 5); poly(c, [(30, -18), (64, 0), (30, 18)], RED, 1, INK, 4); poly(c, [(-60, -8), (-110 - 20 * math.sin(t * 40), 0), (-60, 8)], ORG); c.restore()
    card(c, 110, 190, 520, 170, "para quedar en órbita", "28.000 km/h", SKY, K(t, w("f5", "28.000") - .3), None, 88); t2 = w("f5", "1.600") - .2; u = prog(t, t2 + .3, w("f5", "aterrizaje")); card(c, 110, 385, 520, 170, "vos", "1.600 km/h", YEL, K(t, t2), None, 88)
    if u > 0:
        yy = lambda x: cy - math.sqrt(R * R - (x - cx) ** 2); x = 700 + 620 * u; z = yy(x) - 25 - 150 * math.sin(u * math.pi); line(c, [(700 + 620 * v, yy(700 + 620 * v) - 25 - 150 * math.sin(v * math.pi)) for v in np.linspace(0, u, 30)], YEL, 8, 1, [2, 16]); c.save(); c.translate(x, z); c.rotate(t * 9 if u < 1 else 1.7); person(c, 0, 70, 150, YEL, t=t, al=-2.4, ar=2.4, face="o"); c.restore()
        if u >= 1: v = t - w("f5", "aterrizaje"); [disc(c, x + 120 * eout(v) * math.cos(i), z + 30 - 50 * eout(v) * abs(math.sin(i * 1.7)), 24 * (1 - clamp(v / 1.6)) + .1, CREAM, .9) for i in range(10)]; stamp(c, "AUCH", x + 60, z - 130, prog(v, .1, .4), RED, 100)
def o(c, t, A): x = W / 2; chip(c, "CIMIENTOS: QUIETOS", 480, 820, 50, SKY, K(t, w("f6", "cimientos") - .2), "c"); chip(c, "PISOS DE ARRIBA: SIGUEN", 1290, 230, 50, YEL, K(t, w("f6", "arriba") - .2), "c")
sc3("f6", "calle", lambda r: dict(shot="freno", stop=r(w("f6", "pisos") - .3), lento=.28, cam=[[0, [2, 5, 4], [2, 7, -14], 56], [9, [-3, 6, 7], [5, 8, -14], 58]]), o)
def o(c, t, A): big(c, "SE VA LA VAJILLA", W / 2, 250, 130, YEL, prog(t, w("f6", "vajilla") - .3, w("f6", "vajilla") + .1))
sc3(("f6", "truco", -.5), "obj", lambda r: dict(shot="mantel", stop=r(w("f6", "quieta") + .1)), o, cut="up")
def o(c, t, A): x, y, v = A("avion"); tag(c, "EL AIRE SIGUE, EL AVIÓN TAMBIÉN", x, y, K(t, w("f7", "sigue") - .4) * OUT(t, w("f7", "ventanilla")), YEL, -200, -110, 40); big(c, "EL SUELO PASA AL DOBLE", W / 2, 250, 110, SKY, prog(t, w("f7", "suelo") - .2, w("f7", "suelo") + .2) * OUT(t, w("f7", "problema") - .2)); stamp(c, "PISTA: NO DISPONIBLE", W / 2, 260, prog(t, w("f7", "aterrizar") - .5, w("f7", "aterrizar") - .1), RED, 110, -.04)
sc3("f7", "obj", lambda r: dict(shot="avion2", stop=r(w("f7", "aire") + .1)), o)
def o(c, t, A): x, y, v = A("iss"); tag(c, "ESTACIÓN ESPACIAL", x, y, K(t, w("f8", "Estación") - .2), YEL, 110, -110, 44); chip(c, "ASIENTO EN PRIMERA FILA", W / 2, 230, 54, SKY, K(t, w("f8", "vista") - .3), "c")
sc3("f8", "globo", lambda r: dict(spin=0, lon=-70, wind=[0, 99], iss=.6, issa=-.75, issv=.13, cam=[[0, [-6, 4, 24], [-1, 1, 0], 44], [9, [3, 4, 22], [0, .5, 0], 44]]), o)

# ============================ 3 PRIMER MINUTO
def o(c, t, A): big(c, "LLEGA EL AIRE", W / 2, 250, 150, YEL, prog(t, w("w1", "aire") - .4, w("w1", "aire")))
sc3("w1", "calle", lambda r: dict(shot="viento", cam=[[0, [-12, 3, 14], [0, 4, -6], 56], [8, [-5, 4, 16], [4, 5, -8], 56]]), o)
@sc2("w2", "cielo", cut="diag")
def rafaga(c, t):
    r = np.random.default_rng(4); v = 1 + 3 * K(t, w("w2", "cuatro") - .6)
    for i in range(40): a, b, q = r.random(3); x = (a * 2400 + t * 500 * v * (.6 + q)) % 2400 - 300; line(c, [(x, b * 900), (x + 120 + 160 * q * v, b * 900)], WH, 3 + 5 * q, .45)
    kp = OUT(t, w("w2", "Este") - .1)
    if kp > 0: line(c, [(1250, 300), (1250, 905)], INK, 18, kp); c.save(); c.translate(1262 + 900 * (1 - kp), 470 + 14 * math.sin(t * 11)); c.rotate(-1.45 + .07 * math.sin(t * 14)); person(c, 0, 440, 430, YEL, t=t, al=2.9, ar=-2.9, al2=.2, ar2=-.2, face="o"); c.restore()
    T(c, "RÉCORD MEDIDO", 120, 250, 56, INK, K(t, S("w2") + .3), font=FT, shadow=False); k = eout(prog(t, w("w2", "408") - .5, w("w2", "408") + .4)); rr(c, 120, 290, max(1, 400 * k), 130, 20, SEA, K(t, S("w2") + .3), INK, 6); T(c, f"{int(408 * k)} km/h", 140 + 400 * k, 385, 84, INK, k, font=FT, shadow=False); T(c, "Barrow Island, Australia, 1996", 122, 470, 36, INK, K(t, w("w2", "Australia") - .2), shadow=False)
    t1 = w("w2", "Este") + .2; k = eout(prog(t, t1, t1 + 1)); T(c, "ESTE VIENTO", 120, 600, 56, INK, K(t, t1 - .2), font=FT, shadow=False); sh = 6 * math.sin(t * 50) * (k > .3); rr(c, 120, 640 + sh, max(1, 1600 * k), 130, 20, RED, K(t, t1 - .2), INK, 6); T(c, "1.670 km/h", 1690, 738 + sh, 92, WH, K(t, t1 + .7), anchor="r", font=FT, shadow=False)
    big(c, "4 VECES MÁS RÁPIDO", 1330, 330, 96, YEL, prog(t, w("w2", "cuatro") - .2, w("w2", "cuatro") + .2) * OUT(t, w("w2", "golpearía"))); big(c, "16 VECES MÁS FUERTE", 1330, 330, 100, RED, prog(t, w("w2", "dieciséis") - .2, w("w2", "dieciséis") + .2), "la fuerza crece con el cuadrado")
def o(c, t, A): x, y, v = A("b42"); chip(c, "42° N", 520, 260, 44, YEL, K(t, w("w3", "norte") - .4), "c"); chip(c, "42° S", 520, 800, 44, YEL, K(t, w("w3", "sur") - .4), "c"); verts(c, [(w("w3", "sonido") - .4, "dentro de la franja", "SUPERSÓNICO", None, RED), (w("w3", "Ocho") - .2, "vive ahí", "8 DE CADA 10", "personas del mundo", YEL)], t, x=1350, y=230, ch=190, vs=76); chip(c, "Y CASI TODA AMÉRICA LATINA", 1590, 720, 38, WH, K(t, w("w3", "América") - .2), "c")
sc3("w3", "globo", lambda r: dict(spin=0, lon=-75, banda=r(w("w3", "42") - .2), wind=[0, 99], cloud=.4, cam=[[0, [0, 5, 34], [3, 0, 0], 40], [12, [4, 2, 29], [4, 0, 0], 40]]), o)
def o(c, t, A): x, y, v = A("gente"); bubble(c, x + 60, y - 260, "Qué raro… se cortó internet", K(t, w("w4", "qué") - .2), CREAM, False, 52, 560); chip(c, "POLO SUR: CASI SIN VIENTO", 440, 200, 46, YEL, K(t, w("w4", "polo") - .1), "c")
sc3("w4", "obj", lambda r: dict(shot="polo"), o)
def o(c, t, A): chip(c, "ARRIBA: 1.600 km/h", 420, 200, 50, RED, K(t, S("w5") + .3) * OUT(t, w("w5", "lejos")), "c", WH); x, y, v = A("gente"); tag(c, "ABAJO: A SALVO DEL VIENTO", x, y, K(t, w("w5", "sobrevivir") - .2), TEAL, 140, -170, 42)
sc3("w5", "obj", lambda r: dict(shot="metro", cam=[[0, [2, 11, 19], [0, 8.6, -4], 50], [r(w("w5", "profundo")), [0, 5, 18], [-2, 4, -4], 50], [r(w("w5", "profundo")) + 4, [-4, 2.4, 7], [-4, 1.6, -5], 48]]), o)
def o(c, t, A): card(c, 110, 190, 500, 170, "lo peor, cerca del suelo", "UNOS MINUTOS", YEL, K(t, w("w6", "minutos") - .3) * OUT(t, w("w6", "diez") - .6), None, 80); big(c, "10.000 AÑOS DE CIUDADES", W / 2, 250, 110, RED, prog(t, w("w6", "diez") - .2, w("w6", "diez") + .2)) if t > w("w6", "diez") - .2 else None
sc3("w6", "calle", lambda r: dict(shot="ruinas", calma=1.5), o)

# ============================ 4 PRIMERA HORA
def o(c, t, A): big(c, "EL MAR", W / 2, 260, 200, SKY, prog(t, w("o1", "mar") - .3, w("o1", "mar") + .1))
sc3("o1", "globo", lambda r: dict(spin=0, lon=-135, wind=[0, 99], cloud=.25, cam=[[0, [0, 4, 30], [0, 0, 0], 40], [7, [3, 1, 19], [2, 0, 0], 42]]), o)
def o(c, t, A): x, y, v = A("agua"); tag(c, "EL OCÉANO", x, y, K(t, w("o2", "bañera") - .1) * OUT(t, w("o2", "frena") - .2), SKY, -140, -150, 46); chip(c, "EL PLANETA", 1380, 250, 46, RED, K(t, w("o2", "camión") - .1) * OUT(t, w("o2", "frena") - .2), "c", WH); arrow(c, 1060, 160, 1060 + 420 * K(t, w("o2", "este") - .3), 160, YEL, 22, K(t, w("o2", "este") - .3) * OUT(t, w("o2", "bañera") - .3)); chip(c, "HACIA EL ESTE", 860, 160, 46, YEL, K(t, w("o2", "este") - .4) * OUT(t, w("o2", "bañera") - .3), "c"); chip(c, "EL MAR VENÍA A TODA VELOCIDAD", 560, 250, 44, SKY, K(t, w("o2", "velocidad") - .3) * OUT(t, w("o2", "este") - .5), "c"); stamp(c, "¡SPLASH!", 1300, 300, prog(t, w("o2", "frena") + .3, w("o2", "frena") + .6), SKY, 150)
sc3("o2", "obj", lambda r: dict(shot="banera", frena=r(w("o2", "frena") - .1)), o)
@sc2("o3", cut="whip")
def costas(c, t):
    u = t - S("o3"); X = mapa(c, 0, -92, -4, 13.4 + .12 * u); t0 = w("o3", "Pacífico") - .6; q = eout(prog(t, t0, t0 + 2.5)); r = np.random.default_rng(2)
    for i in range(34):
        la = -52 + i * 2.6; f = (r.random() + t * .35) % 1; cost = np.interp(la, [-55, -40, -18, -5, 2, 8, 15, 20, 24, 32, 40], [-74, -74, -71, -81.5, -79, -83, -94, -105.5, -112, -117.5, -124]); x1, y1 = X(cost, la); x = x1 - 900 * (1 - f); k = q * math.sin(f * 3.14) ** .5 if f > 0 else 0
        if k > 0: arrow(c, x - 80, y1, x - 10, y1, WH, 9, .85 * k)
    c.save(); fr = [(np.interp(la, [-55, -40, -18, -5, 2, 8, 15, 20, 24, 32, 40], [-74, -74, -71, -81.5, -79, -83, -94, -105.5, -112, -117.5, -124]), la) for la in range(-55, 34, 3)]; line(c, [(X(*p_)[0] + 6 * math.sin(t * 9 + p_[1]), X(*p_)[1]) for p_ in fr], RED, 20, .9 * K(t, w("o3", "costas") - .2)); line(c, [(X(*p_)[0] + 6 * math.sin(t * 9 + p_[1]), X(*p_)[1]) for p_ in fr], YEL, 7, K(t, w("o3", "costas") - .2)); c.restore()
    for n, lo, la in (("CHILE", -71, -30), ("PERÚ", -75, -10), ("ECUADOR", -78.5, -1), ("MÉXICO", -102, 22)): x, y = X(lo, la); chip(c, n, x + 30, y, 46, YEL, K(t, w("o3", {"CHILE": "Chile", "PERÚ": "Perú", "ECUADOR": "Ecuador", "MÉXICO": "México"}[n]) - .1), "l")
    big(c, "¿A QUIÉN LE PEGA PRIMERO?", W / 2, 260, 110, YEL, prog(t, S("o3") + .1, S("o3") + .5) * OUT(t, w("o3", "costas") - .3)); chip(c, "COSTAS QUE MIRAN AL OESTE", 1420, 250, 46, RED, K(t, w("o3", "oeste") - .5), "c", WH)
def o(c, t, A): x, y, v = A("andes"); tag(c, "LOS ANDES", x, y, K(t, w("o4", "Andes") - .2) if v else 0, YEL, -140, -60, 46); big(c, "EL OCÉANO ENTERO", W / 2, 240, 130, SKY, prog(t, w("o4", "entero") - .4, w("o4", "entero")) * OUT(t, w("o4", "energía"))); card(c, 110, 200, 540, 180, "energía para trepar", "KILÓMETROS", RED, K(t, w("o4", "trepar") - .2) * OUT(t, w("o4", "Andes") + 1), None, 100)
sc3("o4", "mar", lambda r: dict(shot="ola", dur=r(w("o4", "playa") + .4)), o)
def o(c, t, A): x, y, v = A("balsa"); tag(c, "LAGO TITICACA · 3.800 m", x, y, K(t, w("o6", "Titicaca") - .2) * OUT(t, w("o6", "volcaría") - .2), YEL, -160, -110, 44); chip(c, "COMO SOPA EN UN CAMIÓN", 520, 220, 46, SKY, K(t, w("o6", "sopa") - .5), "c")
sc3("o6", "mar", lambda r: dict(shot="titicaca", stop=r(w("o6", "volcaría"))), o)
def o(c, t, A): chip(c, "BRASIL", 330, 200, 60, TEAL, K(t, w("o5", "Brasil") - .1), "c"); arrow(c, 1100, 220, 1100 + 440 * K(t, w("o5", "África") - .4), 220, YEL, 24, K(t, w("o5", "África") - .4)); chip(c, "A ÁFRICA", 1300, 320, 46, YEL, K(t, w("o5", "África") - .3), "c"); x, y, v = A("fondo"); tag(c, "FONDO DEL ATLÁNTICO", x, y, K(t, w("o5", "fondo") - .2), RED, -60, -190, 42)
sc3("o5", "mar", lambda r: dict(shot="retira", ido=r(w("o5", "retira") - .2)), o)

# ============================ 5 PRIMER DÍA
def o(c, t, A): big(c, "EL CALOR", W / 2, 260, 190, RED, prog(t, w("d1", "calor") - .3, w("d1", "calor") + .1))
sc3("d1", "calle", lambda r: dict(shot="horno", sube=r(w("d1", "calor") + 1)), o)
@sc2("d2", "rosa")
def manos(c, t):
    kb = K(t, w("d2", "toda") - .5, .7); q = t - S("d2"); a = 70 * math.sin(t * 13) * K(t, w("d2", "Frotate") - .2); heat = K(t, w("d2", "Frotate"), 2.5)
    chip(c, "FRENAR = CALENTAR", W / 2, 190, 60, YEL, K(t, w("d2", "calienta") - .3), "c"); glow(c, 560, 470, 0, 420, ORG, .7 * heat); c.save(); c.translate(560 - 0, 560); c.scale(1.2, 1.2)
    for s in (-1, 1):
        c.save(); c.translate(0, s * a); c.scale(s, 1); sk = h(0xd9a07a); rr(c, 8, -170, 92, 340, 46, sk, 1, INK, 8); rr(c, 10, -290, 86, 260, 42, sk, 1, INK, 8); [line(c, [(34 + i * 22, -262), (34 + i * 22, -170)], INK, 5, .55) for i in range(2)]; rr(c, 22, -160, 62, 120, 20, sk); rr(c, 78, -120, 70, 46, 23, sk, 1, INK, 7); rr(c, -2, 150, 130, 210, 20, [SKY, YEL][s > 0], 1, INK, 8); c.restore()
    c.restore()
    for i in range(9): u = (t * .9 + i / 9) % 1; x = 560 + 150 * math.sin(i * 2.1); poly(c, [(x - 34 * (1 - u), 420 - 260 * u), (x, 340 - 280 * u - 40), (x + 34 * (1 - u), 420 - 260 * u)], [ORG, YEL, REDD][i % 3], heat * (1 - u))
    if kb > 0:
        cx, cy, R = 1380, 560, 250; tierra(c, cx, cy, R, -70, kb)
        for i in range(26): g = i * PI2 / 26 + t * 1.8; rr_ = R + 34 + 14 * math.sin(i * 2.7); c.new_path(); c.arc(cx, cy, rr_, g, g + .16); c.set_source_rgba(*[ORG, YEL, REDD, WH][i % 4], kb); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        chip(c, "ATMÓSFERA", 1380, 880, 44, ORG, kb, "c")
def o(c, t, A): x, y, v = A("asteroide"); tag(c, "10 km DE ANCHO", x, y, K(t, w("d3", "asteroide") - .2) if v else 0, YEL, -200, 30, 42); chip(c, "ENERGÍA DEL VIENTO ≥ ASTEROIDE DE LOS DINOSAURIOS", W / 2, 190, 42, YEL, K(t, w("d3", "dinosaurios") - .4), "c"); nota(c, "cuenta de GeoQuark", K(t, w("d3", "cuenta")))
sc3("d3", "obj", lambda r: dict(shot="dino", cae=r(w("d3", "Si")) + 2), o)
@sc2(("d3", "Si"), "limon", cut="circle")
def mas70(c, t):
    t0 = S("d3") * 0 + w("d3", "Si") + .7; f = ease(prog(t, t0, w("d3", "70") + .3)); x = 520; rr(c, x - 60, 190, 120, 560, 60, WH, 1, INK, 9); disc(c, x, 780, 104, INK); disc(c, x, 780, 94, REDD); hh = 110 + 360 * f; rr(c, x - 32, 740 - hh, 64, hh + 20, 30, REDD)
    for i in range(8): line(c, [(x + 74, 260 + i * 60), (x + 110, 260 + i * 60)], INK, 7)
    T(c, f"+{int(round(70 * f))}°C", 800, 560, 330, RED, 1, font=FT, shadow=False); T(c, "en promedio, en todo el aire", 810, 650, 48, INK, K(t, t0 + .6), shadow=False); T(c, "cuenta de GeoQuark: si toda la energía se volviera calor y se quedara en el aire", 810, 720, 27, INK, K(t, t0 + .9), shadow=False)
    for i in range(7): u = (t * .6 + i / 7) % 1; line(c, [(700 + i * 160 + 16 * math.sin(v * 9 + t * 3), 250 - 60 * v - 60 * u + 60) for v in np.linspace(0, 1, 12)], ORG, 8, .7 * math.sin(u * 3.14))
@sc2("d4")
def pronostico(c, t):
    x = 1370; rr(c, 120, 150, 1060, 700, 26, h(0x121a52), 1, CREAM, 8); c.save(); gq.rrect(c, 130, 160, 1040, 680, 20); c.clip(); X = mapa(c, 0, -70, -2, 7.4, 1, (130, 160, 1040, 680)); r = np.random.default_rng(6)
    for i in range(16):
        k = K(t, S("d4") + .4 + i * .18, .4)
        if k <= 0: continue
        lx, ly = 210 + (i % 4) * 280 + 60 * r.random(), 260 + (i // 4) * 150 + 40 * r.random(); c.save(); c.translate(lx, ly); c.scale(k, k); [disc(c, q, -10 + abs(q) * .3, 34, h(0xc9d2f0)) for q in (-36, 0, 36)]; rr(c, -66, -2, 132, 34, 17, h(0xc9d2f0)); on_ = (t * 2.3 + i * .37) % 1 < .5; poly(c, [(6, 30), (-18, 72), (0, 72), (-10, 112), (26, 60), (6, 60), (20, 30)], YEL if on_ else ORG); c.restore()
    c.restore(); T(c, "PRONÓSTICO", 1250, 240, 90, WH, K(t, S("d4")), font=FT)
    for j, (n, q) in enumerate((("HOY", "hoy"), ("MAÑANA", "Mañana"))): k = K(t, w("d4", q) - .2); rr(c, 1250, 290 + j * 140, 560, 120, 18, [RED, VIO][j], k, WH, 5); T(c, n, 1280, 372 + j * 140, 64, WH, k, font=FT, shadow=False); T(c, "MAL" if j == 0 else "TAMBIÉN", 1785, 372 + j * 140, 64, YEL, K(t, w("d4", "mal" if j == 0 else "también") - .1), anchor="r", font=FT, shadow=False)
    person(c, 1500, 905, 330, YEL, t=t, al=-1.9 + .2 * math.sin(t * 3), al2=.2, face="mal" if t > w("d4", "mal") else "ok"); chip(c, "TORMENTAS EN CASI TODO EL PLANETA", 650, 900, 36, YEL, K(t, w("d4", "Tormentas") - .2), "c") if 0 else None
def o(c, t, A): big(c, "MEDIODÍA ETERNO", W / 2, 230, 120, YEL, prog(t, w("d6", "sigue") - .4, w("d6", "sigue")) * OUT(t, w("d6", "Del") - .1)); big(c, "NOCHE SIN FINAL", W / 2, 230, 120, SKY, prog(t, w("d6", "noche") - .3, w("d6", "noche") + .1))
sc3("d6", "globo", lambda r: dict(spin=0, lon=-70, sun=[.15, .1, 1], amb=.05, cloud=.4, cam=[[0, [0, 3, 30], [0, 0, 0], 40], [r(w("d6", "Del") - .6), [2, 3, 29], [0, 0, 0], 40], [r(w("d6", "Del")) + .6, [26, 4, 10], [0, 0, 0], 40], [r(w("d6", "noche")), [16, 5, -24], [0, 0, 0], 40], [r(w("d6", "noche")) + 4, [10, 5, -26], [0, 0, 0], 40]]), o)
@sc2("d5", "rosa")
def versiones(c, t):
    t2 = w("d5", "otra") - .2; u = t - S("d5"); k = K(t, S("d5") - .1); rr(c, 150, 230, 780, 560, 30, INK, .92 * k, CREAM, 6); T(c, "VERSIÓN 1", 540, 340, 60, DIM, k, anchor="c", font=FT, shadow=False); T(c, "DE GOLPE", 540, 480, 150, RED, k, anchor="c", font=FT); T(c, "dura: muy poco", 540, 570, 44, WH, k, anchor="c", shadow=False); stamp(c, "TERMINA MAL", 540, 700, prog(t, w("d5", "mal") - .1, w("d5", "mal") + .25), YEL, 96)
    k = K(t, t2, .6); c.save(); c.translate(0, 900 * (1 - k)); rr(c, 990, 230, 780, 560, 30, YEL, k, INK, 6); T(c, "VERSIÓN 2", 1380, 340, 60, INK, k, anchor="c", font=FT, shadow=False); T(c, "DESPACIO", 1380, 480, 150, INK, k, anchor="c", font=FT, shadow=False); q = K(t, w("d5", "vivo") - .3); chip(c, "ESTÁS VIVO PARA VERLA", 1380, 580, 42, INK, q, "c", YEL); person(c, 1380, 790, 170, RED, t=t, al=-2.6, ar=2.6, al2=.2 * math.sin(t * 6)) if q > 0 else None; c.restore()

# ============================ 6 EL FRENO SUAVE
def o(c, t, A):
    k = OUT(t, w("s1", "despacio") - .3)
    if k > 0:
        for i in range(2): poly(c, [(250 - i * 100, 180), (250 - i * 100, 300), (160 - i * 100, 240)], WH, k * (.5 + .5 * math.sin(t * 9 + i)))
        T(c, "REBOBINANDO", 300, 280, 110, WH, k, font=FT)
        for i in range(5): y = (t * 900 + i * 260) % 1080; c.rectangle(0, y, W, 5 + 3 * i); c.set_source_rgba(1, 1, 1, .16 * k); c.fill()
    big(c, "30 AÑOS PARA FRENAR", W / 2, 240, 120, YEL, prog(t, w("s1", "treinta") - .4, w("s1", "treinta"))); 
sc3("s1", "calle", lambda r: dict(shot="freno", stop=0, rev=r(w("s1", "despacio") - .5), lento=.5, cam=[[0, [2, 4, 13], [4, 3, -2], 54], [10, [-3, 2.6, 8], [0, 1.6, -1], 48]]), o)
@sc2("s2", "cielo")
def horas(c, t):
    t1, t2 = w("s2", "hora") - .5, w("s2", "quince") - .2; b = K(t, t2, .6); hrs = 24 + .83 * K(t, t1, 1) + (48 - 24.83) * ease(prog(t, t2, w("s2", "cuarenta") + .3)); reloj(c, 520, 530, 300, t * (.5 if b < 1 else .25) * 2, 1, rim=RED); T(c, "EL DÍA DURA", 1330, 260, 66, INK, K(t, S("s2")), anchor="c", font=FT, shadow=False); hh = int(hrs); T(c, f"{hh} h {int((hrs - hh) * 60):02d}", 1330, 490, 220, INK, K(t, S("s2") + .2), anchor="c", font=FT, shadow=False); chip(c, "AÑO 1", 1720, 250, 50, YEL, K(t, S("s2")) * (1 - b), "c"); chip(c, "AÑO 15", 1720, 250, 50, RED, b, "c", WH)
    kd = K(t, w("s2", "dormir") - .5) * (1 - b)
    if kd > 0: c.save(); c.translate(1330, 810); c.scale(kd, kd); rr(c, -230, -20, 460, 70, 16, h(0xa86f42), 1, INK, 6); rr(c, -210, -60, 420, 60, 20, WH, 1, INK, 6); disc(c, -130, -78, 46, INK); disc(c, -130, -78, 40, h(0xd9a07a)); rr(c, -70, -96, 280, 90, 30, RED, 1, INK, 6); [T(c, "z", -60 + i * 46, -130 - i * 34 - 10 * math.sin(t * 2 + i), 50 + i * 16, INK, .9, font=FT, shadow=False) for i in range(3)]; c.restore()
    kj = K(t, w("s2", "jefe") - .3)
    if kj > 0: person(c, 1150, 900, 270, INK, t=t, ar=1.9 + .2 * math.sin(t * 5), face="ok"); bubble(c, 1260, 640, "Se me ocurrió algo…", kj, CREAM, False, 48, 460)
@sc2("s6", "rosa", cut="whip")
def calendario(c, t):
    D = 365; 
    for q, v in (("mitad", 182), ("cien", 100), ("diez", 10)): D += (v - D) * ease(prog(t, w("s6", q) - .6, w("s6", q) + .3))
    n = int(round(D)); r = np.random.default_rng(7)
    for i in range(365):
        x, y = 110 + (i % 25) * 43, 210 + (i // 25) * 43; on_ = i < n
        if on_: rr(c, x, y, 37, 37, 6, YEL if i % 7 == 0 else CREAM)
        else:
            u = clamp((D + 30 - i) / 30); 
            if 0 < u < 1: c.save(); c.translate(x + 18, y + 18 + 300 * (1 - u) ** 2); c.rotate((1 - u) * 5 * (r.random() - .5)); rr(c, -18, -18, 37, 37, 6, CREAM, u); c.restore()
    T(c, f"{n}", 1520, 440, 330, WH, K(t, S("s6")), anchor="c", font=FT); T(c, "DÍAS POR AÑO", 1520, 530, 60, YEL, K(t, S("s6")), anchor="c", font=FT)
    chip(c, "CUMPLEAÑOS CADA POQUITOS DÍAS", 1500, 640, 38, YEL, K(t, w("s6", "cumplís") - .2), "c"); k = K(t, w("s6", "lunes") - .3)
    if k > 0: c.save(); c.translate(600, 560); c.scale(back(k), back(k)); rr(c, -330, -230, 660, 460, 26, CREAM, 1, INK, 9); rr(c, -330, -230, 660, 120, 26, RED, 1, INK, 9); T(c, "LUNES", 0, 80, 210, INK, 1, anchor="c", font=FT, shadow=False); T(c, "(sí, todavía)", 0, 170, 54, RED, 1, anchor="c", shadow=False); c.restore()
def o(c, t, A): card(c, 110, 190, 470, 170, "tu reloj interno", "≈ 24 HORAS", YEL, K(t, w("s3", "veinticuatro") - .3), None, 90); card(c, 110, 380, 470, 170, "base en la Antártida", "4 MESES", "", 0) if 0 else card(c, 110, 380, 470, 190, "invierno en la Antártida", "4 MESES", SKY, K(t, w("s3", "cuatro") - .3), "sin ver el sol", 90); stamp(c, "SUEÑO: DESASTRE", 1380, 250, prog(t, w("s3", "desastre") - .2, w("s3", "desastre") + .1), RED, 92)
sc3("s3", "obj", lambda r: dict(shot="polo", noche=1), o)
def o(c, t, A): big(c, "CÁMARA LENTA", W / 2, 240, 130, YEL, prog(t, w("s4", "cámara") - .2, w("s4", "cámara") + .2)); [chip(c, n, 330 + j * 420, 220, 44, [YEL, SKY, RED, TEAL][j], K(t, w("s4", q) - .1) * OUT(t, w("s4", "cámara") - .6), "c") for j, (n, q) in enumerate((("PLANTAS", "plantas"), ("AVES", "aves"), ("CORALES", "corales"), ("ABEJAS", "abejas")))]
sc3("s4", "obj", lambda r: dict(shot="flores"), o)
def o(c, t, A): big(c, "GIRO: CERO", W / 2, 240, 150, RED, prog(t, w("s5", "cero") - .2, w("s5", "cero") + .2) * OUT(t, w("s5", "Pasa") - .1)); big(c, "ALGO MÁS RARO…", W / 2, 240, 130, YEL, prog(t, w("s5", "raro") - .6, w("s5", "raro") - .2))
sc3("s5", "globo", lambda r: dict(spin=[[0, .12], [r(w("s5", "cero")), 0]], lon=-160, axis=-2, flecha=0, flechaOff=r(w("s5", "cero")), cam=[[0, [0, 6, 36], [0, 0, 0], 40], [9, [-3, 2, 24], [0, 0, 0], 42]]), o)

# ============================ 7 EL SOL AL REVÉS
def o(c, t, A): x, y, v = A("sol"); arrow(c, 620, 800, 620 - 330 * K(t, w("l1", "oeste") - .3), 800, YEL, 24, K(t, w("l1", "oeste") - .3)); chip(c, "OESTE", 420, 700, 70, YEL, K(t, w("l1", "oeste") - .2), "c")
sc3("l1", "calle", lambda r: dict(shot="amanecer", sale=.1, alto=5, senala=1), o)
def o(c, t, A): x, y, v = A("vos"); tag(c, "VOS", x, y, K(t, S("l2") + .4), RED, 90, -70, 44); chip(c, "LA FLECHA SIEMPRE APUNTA AL MISMO LADO", W / 2, 180, 40, YEL, K(t, w("l2", "gira") - .1) * OUT(t, w("l2", "Sol") + .6), "c"); big(c, "1 VUELTA = 1 DÍA", W / 2, 230, 120, YEL, prog(t, w("l2", "una") - .2, w("l2", "una") + .2))
sc3("l2", "globo", lambda r: dict(orbita=19, spin=0, lon=-70, orbV=.62, pins=dict(vos=[-70, -8, -1, P_]), ps=4, amb=.05, cam=[[0, [0, 24, 40], [0, 0, 0], 44], [14, [6, 30, 36], [0, 0, 0], 44]]), o)
@sc2("l3")
def medio(c, t):
    cx, cy, R = 560, 540, 330; k = max(.001, B(t, S("l3"), .6)); a = (t - S("l3")) * .5; c.save(); c.translate(cx, cy); c.scale(k, k); disc(c, 0, 0, R + 18, CREAM); c.new_path(); c.arc(0, 0, R, math.pi, 0); c.set_source_rgb(*SKY); c.fill(); c.new_path(); c.arc(0, 0, R, 0, math.pi); c.set_source_rgb(*DARK); c.fill(); r = np.random.default_rng(3); [disc(c, (r.random() - .5) * 1.5 * R, 30 + r.random() * .6 * R, 4, WH, .8) for _ in range(20)]
    g = math.pi + a; sol(c, R * .72 * math.cos(g), R * .72 * math.sin(g), 44, t) if math.sin(g) < 0 else (disc(c, R * .72 * math.cos(g), R * .72 * math.sin(g), 40, CREAM), disc(c, R * .72 * math.cos(g) + 16, R * .72 * math.sin(g) - 8, 34, DARK)); line(c, [(0, 0), (R * .55 * math.cos(g), R * .55 * math.sin(g))], RED, 14); disc(c, 0, 0, 20, RED); line(c, [(-R, 0), (R, 0)], YEL, 8); c.restore()
    verts(c, [(w("l3", "día") - .3, "de sol", "6 MESES", None, YEL), (w("l3", "noche") - .3, "de noche", "6 MESES", None, SKY), (w("l3", "amanecer") - .4, "amaneceres por año", "UNO", None, RED)], t, x=1130, y=200, cw=600, ch=190, vs=110)
def o(c, t, A): x, y, v = A("sol"); cnt(c, t, 420, 330, 160, 13, w("l3", "trece") - .6, 1, YEL, suf=" HORAS", lab="para asomarse, en el ecuador"); chip(c, "SIN APURO", 1480, 250, 56, RED, K(t, w("l3", "apuro") - .3), "c", WH)
sc3(("l3", "Y"), "calle", lambda r: dict(shot="amanecer", foto=1, sale=.5, alto=r(w("l3", "apuro")) + 1, gente=4, sx=-20, cam=[[0, [3.2, 3.0, 6.4], [-1, 3.4, -20], 50], [10, [1, 3.2, 7.6], [-1.6, 4, -20], 48]]), o, cut="fade")
def o(c, t, A): chip(c, "UN MEDIODÍA DE SEMANAS", W / 2, 200, 60, RED, K(t, w("l4", "mediodía") - .2), "c", WH)
sc3("l4", "calle", lambda r: dict(shot="horno", sube=2.5, cam=[[0, [-3, 1.6, 6], [1, 1.7, 0], 46], [7, [3, 2.6, 7.4], [1, 1.6, 0], 46]]), o)
def o(c, t, A): chip(c, "MEDIO AÑO DE NOCHE", W / 2, 200, 60, SKY, K(t, w("l4", "noche") - .1), "c")
sc3(("l4", "después", -.4), "calle", lambda r: dict(shot="hielo"), o, cut="circle")
@sc2("l8")
def ventilador(c, t):
    cx, cy, R = 960, 540, 290; c.rectangle(0, 0, 960, H); c.set_source_rgba(*ORG, .30 * K(t, w("l8", "caliente") - .3)); c.fill(); tierra(c, cx, cy, R, -70); c.save(); c.new_path(); c.arc(cx, cy, R, -math.pi / 2, math.pi / 2); c.close_path(); c.set_source_rgba(*INK, .72); c.fill(); c.restore(); sol(c, 120, 540, 110, t)
    k = K(t, w("l8", "sube") - .4); chip(c, "DÍA: EL AIRE SUBE", 420, 230, 46, YEL, k, "c"); k2 = K(t, w("l8", "baja") - .4); chip(c, "NOCHE: EL AIRE BAJA", 1500, 230, 46, SKY, k2, "c"); k3 = K(t, w("l8", "ventilador") - .5); ks = max(k, k2)
    for s in (-1, 1):
        for i in range(12):
            u = (i / 12 + t * .16) % 1
            for rad, dr, col, kk in ((R + 120, 1, ORG, ks), (R + 46, -1, ICE, K(t, w("l8", "helado") - .4))):
                g = math.pi + s * u * math.pi if dr > 0 else s * u * math.pi; x, y = cx + rad * math.cos(g), cy - rad * math.sin(g); g2 = g + s * .06; x2, y2 = cx + rad * math.cos(g2), cy - rad * math.sin(g2); arrow(c, x - 2.2 * (x2 - x), y - 2.2 * (y2 - y), x2, y2, col, 17, kk * math.sin(u * 3.14)) if kk > 0 else None
    big(c, "VIENTO HELADO, DURANTE MESES", W / 2, 180, 84, SKY, prog(t, w("l8", "meses") - .6, w("l8", "meses") - .2)) if t > w("l8", "meses") - .6 else None
def o(c, t, A): x, y, v = A("calor"); chip(c, "AL SOL: 120 °C", x, y - 40, 46, RED, K(t, w("l5", "120") - .3), "c", WH); x, y, v = A("frio"); chip(c, "A LA SOMBRA: −130 °C", x + 40, y - 40, 46, SKY, K(t, w("l5", "130") - .3), "c"); chip(c, "LA LUNA: 1 DÍA = 29 DÍAS NUESTROS", W / 2, 180, 42, YEL, K(t, w("l5", "Luna") - .2), "c")
sc3("l5", "obj", lambda r: dict(shot="luna", t1=r(w("l5", "120") - .5), t2=r(w("l5", "130") - .5)), o)
def o(c, t, A): card(c, 110, 560, 600, 200, "la franja se mueve a", "< 5 km/h", YEL, K(t, w("l6", "5") - .4), "en el ecuador", 110); [chip(c, n, x, 230, 46, col, K(t, w("l6", q) - .2), "c") for n, x, col, q in (("NI CONGELADOR", 520, SKY, "congelador"), ("NI HORNO", 1400, ORG, "horno"))]; big(c, "EL ATARDECER", W / 2, 240, 100, RED, prog(t, w("l6", "atardecer") - .2, w("l6", "atardecer") + .2) * OUT(t, w("l6", "ni") - .3))
sc3("l6", "globo", lambda r: dict(spin=0, lon=-70, amb=.04, cloud=.3, sunK=[[0, 1.45], [14, 1.95]], cam=[[0, [0, 3, 30], [0, 0, 0], 40], [14, [0, 1, 25], [0, 0, 0], 40]]), o)
def o(c, t, A): big(c, "¡CAMINANDO!", W / 2, 240, 150, YEL, prog(t, w("l7", "caminando") - .2, w("l7", "caminando") + .2) * OUT(t, w("l7", "ruedas") - .3)); x, y, v = A("casa"); tag(c, "CASA CON RUEDAS", x, y, K(t, w("l7", "ruedas") - .2) * OUT(t, w("l7", "Eso") - .2), SKY, 160, -120, 44); chip(c, "SIESTA: PROHIBIDA", 1500, 230, 50, RED, K(t, w("l7", "siesta") - .3), "c", WH)
sc3("l7", "calle", lambda r: dict(shot="caravana"), o)
def o(c, t, A): big(c, "LA QUE GIRA SOS VOS", W / 2, 240, 110, YEL, prog(t, w("l9", "gira") - .1, w("l9", "gira") + .3) * OUT(t, w("l9", "Sin") - .1)); chip(c, "MISMAS ESTRELLAS, TODA LA NOCHE", W / 2, 210, 50, SKY, K(t, w("l9", "mismas") - .2), "c")
def trazos(c, t, A):
    p = w("l9", "Sin"); g = min(t, p) * .16; L = .55 * (1 - ease(prog(t, p - .1, p + 1.2))) + .004; r = np.random.default_rng(12); c.save(); c.rectangle(0, 0, W, 560); c.clip()
    for i in range(130): R_ = 60 + 1150 * r.random() ** .8; a = r.random() * PI2 - g; c.new_path(); c.arc(960, 330, R_, a, a + L); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*[WH, ICE, YEL][i % 3], .5 + .4 * r.random()); c.set_line_width(3 + 3 * r.random()); c.stroke()
    c.restore()
sc3("l9", "calle", lambda r: dict(shot="estrellas", para=r(w("l9", "Sin"))), both(trazos, o))

# ============================ 8 LA PANZA
def o(c, t, A): chip(c, "VOS TAMBIÉN CAMBIÁS", 480, 260, 54, YEL, K(t, w("p1", "cambiás") - .4), "c")
sc3("p1", "obj", lambda r: dict(shot="balanza", sube=30), o)
def o(c, t, A): chip(c, "SI GIRA, SE ENSANCHA", W / 2, 210, 54, YEL, K(t, w("p2", "ensancha") - .3), "c")
sc3("p2", "obj", lambda r: dict(shot="pizza", dur=r(w("p2", "aire"))), o)
def o(c, t, A):
    k = K(t, w("p2", "43") - .4); x0, x1 = 960 - 560 * k, 960 + 560 * k; x, y, v = A("centro"); y = 850
    if k > 0: arrow(c, 960, y, x1, y, YEL, 14); arrow(c, 960, y, x0, y, YEL, 14); chip(c, "+43 km DE ANCHO", 960, 850, 56, YEL, k, "c"); nota(c, "forma exagerada para que se vea", k)
    big(c, "TIENE PANZA", W / 2, 220, 110, RED, prog(t, w("p2", "panza") - .2, w("p2", "panza") + .2))
sc3(("p2", "Tiene", -.3), "globo", lambda r: dict(spin=.2, lon=-70, obl=[[0, 0], [1.4, 1]], cam=[[0, [0, 3, 34], [0, 0, 0], 40], [8, [0, 1, 31], [0, 0, 0], 40]]), o, cut="zoom")
def o(c, t, A): chip(c, "TE EMPUJA HACIA AFUERA", W / 2, 200, 52, YEL, K(t, w("p3", "afuera") - .3) * OUT(t, w("p3", "Si") - .1), "c")
sc3("p3", "obj", lambda r: dict(shot="calesita", frena=r(w("p3", "Si") + .2)), o)
def o(c, t, A): cnt(c, t, 440, 400, 150, 350, w("p3", "350") - .6, 1, RED, pre="+", suf=" g", lab="una persona de 100 kg, en Quito"); stamp(c, "INJUSTICIA", 1440, 320, prog(t, w("p3", "injusticia") - .2, w("p3", "injusticia") + .1), YEL, 110)
sc3(("p3", "Una"), "obj", lambda r: dict(shot="balanza", sube=r(w("p3", "350") - .4), cam=[[0, [1.8, 2.4, 5.4], [.2, 1.8, 0], 44], [9, [-1.4, 2.4, 5], [.2, 1.8, 0], 44]]), o, cut="up")
def o(c, t, A): big(c, "ORDEN DE MUDANZA", W / 2, 230, 130, SKY, prog(t, w("p4", "mudanza") - .5, w("p4", "mudanza") - .1))
sc3("p4", "globo", lambda r: dict(spin=.08, lon=-120, agua=[[0, .0], [2, 1]], cam=[[0, [0, 6, 32], [0, 0, 0], 40], [6, [0, 3, 25], [0, 0, 0], 40]]), o)

# ============================ 9 EL MAR SE MUDA
def o(c, t, A): x, y, v = A("este"); chip(c, "EL GIRO SOSTIENE EL AGUA", W / 2, 190, 52, YEL, K(t, w("m1", "sostiene") - .3), "c"); tag(c, "PANZA DE MAR", x + 50, y, K(t, w("m1", "panza") - .2), SKY, 90, -150, 44); nota(c, "forma exagerada para que se vea", K(t, w("m1", "panza")))
sc3("m1", "globo", lambda r: dict(spin=.12, lon=-40, agua=1, flecha=0, cam=[[0, [0, 4, 36], [0, 0, 0], 40], [9, [0, 2, 32], [0, 0, 0], 40]]), o)
def o(c, t, A): x, y, v = A("norte"); chip(c, "ABAJO = LOS POLOS", W / 2, 180, 54, RED, K(t, w("m2", "polos") - .6), "c", WH)
sc3("m2", "globo", lambda r: dict(spin=[[0, .12], [r(w("m2", "nada")), .01]], lon=-60, agua=[[0, 1], [r(w("m2", "agua")), .6], [r(w("m2", "polos")), 0]], flujo=r(w("m2", "agua")), cloud=.4, cam=[[0, [0, 3, 34], [0, 0, 0], 40], [10, [0, 2, 28], [0, 0, 0], 40]]), o)
NORTE = dict(lond=[0, 51.5], mosc=[37.6, 55.7], can=[-95, 58], rus=[90, 62])
def o(c, t, A):
    k = OUT(t, w("m3", "Antártida") - .6, .1); pinlab([("can", "CANADÁ", w("m3", "Canadá") - .2, WH, -180, 30), ("rus", "RUSIA", w("m3", "Rusia") - .2, WH, 180, -40), ("lond", "LONDRES", w("m3", "hunden") - .2, RED, -170, -60), ("mosc", "MOSCÚ", w("m3", "hunden") + .2, RED, 170, -60)])(c, t, A) if k > .5 else None
    chip(c, "CÁLCULO DE GEOQUARK CON RELIEVE REAL", W / 2, 850, 38, YEL, K(t, w("m3", "calculamos") - .2) * OUT(t, w("m3", "norte") - .6), "c"); chip(c, "EL POLO NORTE, VISTO DESDE ARRIBA", W / 2, 850, 40, SKY, K(t, w("m3", "norte")) * k, "c")
sc3("m3", "globo", lambda r: dict(spin=0, lon=20, amp=[[r(w("m3", "Mirá") - .5), 0], [r(w("m3", "Londres")), 11000]], cloud=0, amb=.35, sun=[.2, 1, .35], pins={k: v + [r(w("m3", q) - .2), P_ if k in ("lond", "mosc") else W_] for k, v, q in (("can", NORTE["can"], "Canadá"), ("rus", NORTE["rus"], "Rusia"), ("lond", NORTE["lond"], "hunden"), ("mosc", NORTE["mosc"], "hunden"))}, cam=[[0, [0, 10, 30], [0, 0, 0], 40], [4, [0, 29, 9], [0, 0, 0], 40], [20, [1.5, 30.5, 4], [0, 0, 0], 40]]), o)
def o(c, t, A): big(c, "ANTÁRTIDA: BAJO EL AGUA", W / 2, 210, 96, SKY, prog(t, w("m3", "Antártida") - .1, w("m3", "Antártida") + .3))
sc3(("m3", "Antártida", -.6), "globo", lambda r: dict(spin=0, lon=-30, amp=[[0, 2500], [3.2, 11000]], cloud=0, amb=.35, sun=[.2, -1, .35], cam=[[0, [0, -22, 20], [0, 0, 0], 40], [6, [2, -25, 14], [0, 0, 0], 40]]), o, cut="circle")
def o(c, t, A): pinlab([("barco", "BARCOS HUNDIDOS", w("m4", "Barcos") - .1, YEL, -140, -70), ("cable", "CABLES DE INTERNET", w("m4", "cables") - .1, SKY, 130, 120), ("galeon", "5 SIGLOS DE SECRETOS", w("m4", "siglos") - .1, YEL, 120, -90), ("basura", "Y NUESTRA BASURA", w("m4", "basura") - .3, RED, -420, 60)])(c, t, A); big(c, "EL MAR BAJA MILES DE METROS", W / 2, 210, 80, SKY, prog(t, w("m4", "Miles") - .2, w("m4", "Miles") + .2) * OUT(t, w("m4", "Aparecen")))
sc3("m4", "mar", lambda r: dict(shot="fondo", baja=r(w("m4", "baja") - .5), cam=[[0, [16, 12, 24], [0, 4, -3], 50], [r(w("m4", "Barcos")), [12, 6, 19], [0, 2, -3], 50], [r(w("m4", "basura")) + 1, [-6, 4.4, 17], [1, 1.8, -1], 48]]), o)
def o(c, t, A): x, y, v = A("ballena"); tag(c, "BALLENAS: QUIZÁS", x, y, K(t, w("m5", "ballenas") - .1) * OUT(t, w("m5", "corales") + .2), YEL, 140, -90, 44); x, y, v = A("coral"); tag(c, "CORALES: NO", x, y, K(t, w("m5", "corales") - .1), RED, 130, -120, 46)
sc3("m5", "mar", lambda r: dict(shot="peces"), o)
def o(c, t, A): x, y, v = A("fondo"); tag(c, "FOSA DE LAS MARIANAS", x, y, K(t, w("m6", "Marianas") - .2), YEL, 260, -40, 46); card(c, 110, 560, 470, 170, "profundidad que queda", "KILÓMETROS", SKY, K(t, w("m6", "kilómetros") - .3), None, 84); stamp(c, "TRAER SALVAVIDAS", 480, 240, prog(t, w("m6", "salvavidas") - .3, w("m6", "salvavidas")), RED, 90)
sc3("m6", "mar", lambda r: dict(shot="marianas"), o)

# ============================ 10 DOS MAPAS
@sc2("a1")
def dosmapas(c, t):
    kh = K(t, S("a1") + .3) * OUT(t, w("a1", "dos") - .6, .3)
    if kh > 0: rr(c, 460 - 10, 290 - 10, 1020, 520, 16, WH, kh); mapa(c, 0, -60 + 10 * math.sin(t * .3), 0, 2.78, kh, (460, 290, 1000, 500)); chip(c, "EL DE HOY", 960, 850, 50, WH, kh, "c")
    for j, (amp, n, col) in enumerate(((17400, "VERSIÓN A", YEL), (11000, "VERSIÓN B", SKY))):
        k = K(t, w("a1", "dos") - .6 + j * .25, .6); x, y = 110 + j * 870, 300 + 900 * (1 - k)
        if k > 0: rr(c, x - 10, y - 10, 850, 435, 16, col, 1); mapa(c, amp, -60 + 10 * math.sin(t * .3), 0, 2.31, 1, (x, y, 830, 415)); chip(c, n, x + 415, y + 480, 50, col, k, "c")
    big(c, "¿CÓMO QUEDA EL MAPA?", W / 2, 230, 110, WH, prog(t, S("a1"), S("a1") + .4))
def o(c, t, A): card(c, 90, 190, 470, 180, "Esri · Witold Fraczek", "2010", YEL, K(t, w("a2", "2010") - .2) * OUT(t, w("a2", "Brasil") - .3), "el mapa más famoso", 90); big(c, "SUPERCONTINENTE", W / 2, 850, 110, YEL, prog(t, w("a2", "supercontinente") - .3, w("a2", "supercontinente") + .1) * OUT(t, w("a2", "Podrías"))); pinlab([("bra", "BRASIL", w("a2", "Brasil") - .1, TEAL, -140, -110), ("afr", "ÁFRICA", w("a2", "África") - .1, ORG, 140, -110)])(c, t, A); stamp(c, "EN BICICLETA", W / 2, 850, prog(t, w("a2", "bicicleta") - .3, w("a2", "bicicleta")), RED, 110, -.04); nota(c, "reconstrucción propia que aproxima el resultado de Esri", K(t, S("a2") + 1))
sc3("a2", "globo", lambda r: dict(spin=[[0, .06], [r(w("a2", "mundo")), .06], [r(w("a2", "Brasil")), 0]], lon=-25 - 360 * .06 * 0 + round(360 * .06 * (r(w("a2", "mundo")) + .5 * (r(w("a2", "Brasil")) - r(w("a2", "mundo")))), 1), amp=17400, cloud=0, amb=.3, pins=dict(bra=[-38, -8, r(w("a2", "Brasil") - .2), M_], afr=[10, 2, r(w("a2", "África") - .2), T_]), cam=[[0, [0, 8, 32], [0, 0, 0], 40], [14, [0, 3, 25], [0, 0, 0], 40]]), o)
def o(c, t, A): chip(c, "LA ROCA TAMBIÉN ATRAE AL AGUA", W / 2, 190, 50, YEL, K(t, w("a3", "gravedad") - .4) * OUT(t, w("a3", "anillo") - .3), "c"); big(c, "ANILLO ROTO", W / 2, 230, 130, SKY, prog(t, w("a3", "roto") - .3, w("a3", "roto") + .1)); nota(c, "cálculo aproximado de GeoQuark con relieve NOAA", K(t, S("a3") + 1))
sc3("a3", "globo", lambda r: dict(spin=[[0, .0], [r(w("a3", "anillo")), .05]], lon=-120, amp=[[r(w("a3", "gravedad")), 17400], [r(w("a3", "roto")), 11000]], cloud=0, amb=.3, cam=[[0, [0, 4, 30], [0, 0, 0], 40], [14, [0, 2, 25], [0, 0, 0], 40]]), o)
def o(c, t, A): pinlab([("ush", "USHUAIA", w("a4", "Ushuaia") - .1, RED, 130, 70), ("pta", "PUNTA ARENAS", w("a4", "Punta") - .1, RED, -140, 80), ("pm", "PUERTO MONTT", w("a4", "Puerto") - .1, RED, -140, -70)])(c, t, A); card(c, 1330, 200, 490, 190, "bajo el agua", "+3.000 m", SKY, K(t, w("a4", "tres") - .2), "Ushuaia y Punta Arenas", 100)
sc3("a4", "globo", lambda r: dict(spin=0, lon=-66, amp=[[0, 0], [r(w("a4", "Ushuaia")), 11000]], cloud=0, amb=.35, sun=[.2, -.3, 1], pins=dict(ush=[-68.3, -54.8, r(w("a4", "Ushuaia") - .2), P_], pta=[-70.9, -53.2, r(w("a4", "Punta") - .2), P_], pm=[-72.9, -41.5, r(w("a4", "Puerto") - .2), P_]), ps=.45, cam=[[0, [0, -6, 28], [0, -3, 0], 40], [r(w("a4", "Ushuaia")), [0, -13, 11], [0, -7.2, 5.5], 40], [r(w("a4", "Ushuaia")) + 8, [1, -12, 10.4], [0, -7, 5.5], 40]]), o)
def o(c, t, A): pinlab([("ba", "BUENOS AIRES", w("a5", "Buenos") - .1, YEL, -150, -70), ("mvd", "MONTEVIDEO", w("a5", "Montevideo") - .1, SKY, 140, -80)])(c, t, A); chip(c, "EL MAR, LEJÍSIMOS", 1480, 230, 46, RED, K(t, w("a5", "lejísimos") - .4), "c", WH)
sc3("a5", "globo", lambda r: dict(spin=0, lon=-54, amp=[[.3, 0], [r(w("a5", "costa")), 11000]], cloud=0, amb=.35, sun=[.2, -.1, 1], pins=dict(ba=[-58.4, -34.6, r(w("a5", "Buenos") - .2), L_], mvd=[-56.2, -34.9, r(w("a5", "Montevideo") - .2), S_]), ps=.4, cam=[[0, [0, -9, 15], [0, -5.5, 7], 40], [8, [.5, -8.4, 13.4], [0, -5.5, 7], 40]]), o)
def o(c, t, A): x, y, v = A("cuba"); tag(c, "CUBA YA NO ES ISLA", x, y, K(t, w("a5", "Cuba") - .1), YEL, 150, 120, 48)
sc3(("a5", "Caribe", -.35), "globo", lambda r: dict(spin=0, lon=-77, amp=[[0, 1500], [3, 11000]], cloud=0, amb=.35, sun=[.1, .3, 1], pins=dict(cuba=[-79, 22, r(w("a5", "Cuba") - .2), P_]), ps=.5, cam=[[0, [0, 6, 17], [0, 3, 7], 40], [7, [-.4, 5.6, 15], [0, 3.2, 7], 40]]), o, cut="whip")
def o(c, t, A): x, y, v = A("vos"); bubble(c, x + 120, y - 190, "¿Y el mar?", K(t, w("a6", "mar") - .2), CREAM, False, 60, 400); chip(c, "BOLIVIA: TODAVÍA SIN PLAYA", 430, 190, 44, YEL, K(t, w("a6", "seguiría") - .2), "c")
sc3("a6", "mar", lambda r: dict(shot="playa"), o)

# ============================ 11 SIN AIRE
def perfil(c, t, f, air=1.0):
    """corte del planeta, ecuador al centro: f = 0 hoy, 1 sin giro (mar y aire se van a los bordes = polos)"""
    X = np.linspace(0, W, 90); cu = lambda x: ((x - W / 2) / (W / 2)) ** 2; land = lambda x: 640 + 40 * math.sin(x / 130) + 30 * math.sin(x / 57 + 1) - 190 * math.exp(-((x - 960) / 90) ** 2) - 120 * math.exp(-((x - 1130) / 60) ** 2) + 120 * math.exp(-((x - 500) / 160) ** 2) + 110 * math.exp(-((x - 1450) / 150) ** 2); sea = lambda x: 645 + f * (150 - 420 * cu(x)) + 5 * math.sin(x / 40 + t * 3)
    for q in range(5):
        top = lambda x: sea(x) - 330 + q * 66; c.new_path(); c.move_to(0, H); [c.line_to(x, top(x)) for x in X]; c.line_to(W, H); c.close_path(); c.set_source_rgba(*ICE, .13 * air); c.fill()
    c.new_path(); c.move_to(0, H); [c.line_to(x, sea(x)) for x in X]; c.line_to(W, H); c.close_path(); c.set_source_rgb(*SEA); c.fill(); c.new_path(); c.move_to(0, H + 9); [c.line_to(x, land(x)) for x in X]; c.line_to(W, H + 9); c.close_path(); c.set_source_rgb(*h(0xb08a60)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); poly(c, [(960 - 42, land(918)), (960, land(960) - 2), (960 + 42, land(1002))], WH); return land, sea
@sc2("h1")
def aire(c, t):
    f = ease(prog(t, w("h1", "mar") - .3, w("h1", "aire") + 1)); perfil(c, t, f); T(c, "POLO", 90, 840, 50, WH, 1, font=FT); T(c, "ECUADOR", 960, 840, 50, WH, 1, anchor="c", font=FT); T(c, "POLO", W - 90, 840, 50, WH, 1, anchor="r", font=FT); k = K(t, w("h1", "aire") - .3)
    for s in (-1, 1):
        for i in range(4): u = (t * .5 + i / 4) % 1; x = 960 + s * (160 + 620 * u); arrow(c, x, 300 + 70 * (i % 3), x + s * 60, 300 + 70 * (i % 3), WH, 12, k * math.sin(u * 3.14))
    big(c, "EL AIRE TAMBIÉN SE VA", W / 2, 220, 110, SKY, prog(t, w("h1", "aire") - .2, w("h1", "aire") + .2)); nota(c, "esquema, sin escala")
@sc2("h2", cut="fade")
def altura(c, t):
    f = ease(prog(t, w("h2", "bajó") - .4, w("h2", "montaña") - .2)); ys = 640 + 250 * f; c.rectangle(0, ys, W, H); c.set_source_rgb(*SEA); c.fill(); [line(c, [(x, ys + 24 + 6 * math.sin(x + t * 3)), (x + 50, ys + 24 + 6 * math.sin(x + t * 3))], WH, 5, .4) for x in range(-40 + int(t * 40) % 120, W, 120)]
    poly(c, [(820, 1100), (1010, 640), (1100, 600), (1500, 600), (1600, 660), (1780, 1100)], h(0xb08a60), 1, INK, 7); rr(c, 1200, 440, 220, 165, 6, YEL, 1, INK, 7); poly(c, [(1170, 445), (1310, 330), (1450, 445)], RED, 1, INK, 7); rr(c, 1285, 510, 55, 95, 4, h(0x8a5a3c), 1, INK, 5); person(c, 1480, 602, 170, SKY, t=t, face="o" if f > .6 else "ok"); [disc(c, 1520 + 30 * u + i * 18, 450 - 50 * u, 7 + 8 * u, WH, (1 - u) * f) for i in range(2) for u in [(t * .9 + i * .5) % 1]]
    x = 700; arrow(c, x, ys - 8, x, 615, YEL, 12); arrow(c, x, 615, x, ys - 8, YEL, 12) if f > .1 else None; line(c, [(x - 60, 602), (1090, 602)], YEL, 5, .9, [4, 14]); m = int(round((40 + 4000 * f) / 10) * 10); big(c, f"{num(m)} m", 380, 700, 120, YEL, K(t, S("h2") + .6), "sobre el mar"); chip(c, "TU CASA NO SE MOVIÓ", 1300, 240, 46, WH, K(t, w("h2", "moverse") - .2), "c"); chip(c, "EL MAR, SÍ", 380, 250, 50, SKY, K(t, w("h2", "bajó") - .2), "c")
@sc2("h3")
def alturas(c, t):
    Y = lambda m: 900 - m * .083; 
    poly(c, [(-20, 1100), (-20, 880), (260, 800), (560, 560), (760, 620), (1020, 400), (1200, 300), (1420, 190), (1600, 330), (1940, 620), (1940, 1100)], h(0x3a4aa8), 1, INK, 6); poly(c, [(1310, 255), (1420, 190), (1500, 250), (1440, 280), (1400, 250), (1360, 290)], WH)
    for m in range(0, 9000, 1000): line(c, [(60, Y(m)), (90, Y(m))], WH, 4, .6); T(c, f"{m // 1000}.000" if m else "mar", 100, Y(m) + 10, 26, DIM, .9, shadow=False)
    k = K(t, w("h3", "muerte") - .9); c.rectangle(0, Y(8800), W, Y(8000) - Y(8800)); c.set_source_rgba(*RED, .45 * k * (.8 + .2 * math.sin(t * 6))); c.fill(); T(c, "ZONA DE LA MUERTE · MÁS DE 8.000 m", 640, Y(8200), 36, WH, k, anchor="c", font=FT)
    for n, x, m0, m1, q, col, sub in (("LIMA", 330, 150, 4000, "Lima", YEL, "= La Paz hoy"), ("CIUDAD DE MÉXICO", 790, 2240, 5400, "México", SKY, "= campamento base del Everest"), ("QUITO Y BOGOTÁ", 1330, 2800, 7000, "Quito", RED, "≈ 7.000 m")):
        t0 = w("h3", q) - .3; kk = K(t, t0)
        if kk <= 0: continue
        f = ease(prog(t, t0 + .2, t0 + 1.3)); y = Y(m0 + (m1 - m0) * f); line(c, [(x, Y(m0)), (x, y)], col, 10, .9, [3, 18]); disc(c, x, Y(m0), 11, col, .7); disc(c, x, y, 22, INK); disc(c, x, y, 17, col); person(c, x + 60, y + 16, 130, col, t=t, face="o" if f > .5 else "ok"); lx, ly = (x + 330, y + 10) if q == "Quito" else (x, y - 170); chip(c, n, lx, ly, 36, col, kk, "c"); T(c, sub, lx, ly + 56, 32, WH, K(t, t0 + 1.1), anchor="c")
    T(c, "altura sobre el nuevo mar · cuenta aproximada de GeoQuark", W - 50, 905, 26, DIM, .95, anchor="r")
@sc2("h4", cut="diag")
def mejor(c, t):
    u = t - S("h4"); X = mapa(c, 11000, -20 + 1.2 * u, 4, 7.6); k = K(t, w("h4", "altura") - .3)
    for la0, la1 in ((37, 43), (-42, -36)): x0, y0 = X(-180, la1); x1, y1 = X(180, la0); c.rectangle(0, y0, W, (y1 - y0)); c.set_source_rgba(*TEAL, .34 * k + .08 * k * math.sin(t * 5)); c.fill(); line(c, [(0, y0), (W, y0)], TEAL, 5, k); line(c, [(0, y1), (W, y1)], TEAL, 5, k)
    for n, lo, la, q in (("ESPAÑA", -4, 40, "España"), ("ARGENTINA", -66, -38, "Argentina"), ("AUSTRALIA", 144, -37, "Australia")): x, y = X(lo, la); x = min(x, W - 190); chip(c, n, x, y, 44, YEL, K(t, w("h4", q) - .1), "c")
    chip(c, "NI HUNDIDO, NI ALTÍSIMO", W / 2, 160, 52, WH, K(t, w("h4", "hundido") - .2), "c"); kk = prog(t, w("h4", "preguntar") - .6, w("h4", "preguntar") - .2); stamp(c, "SE VENDE: US$ ?????", W / 2, 540, kk, RED, 130, -.06)
def o(c, t, A): big(c, "LA ROCA TAMBIÉN SE ACOMODA", W / 2, 210, 90, YEL, prog(t, w("h5", "aplastando") - .3, w("h5", "aplastando") + .1) * OUT(t, w("h5", "mar") - .2)); big(c, "PARTE DEL MAR VUELVE", W / 2, 210, 100, SKY, prog(t, w("h5", "volvería") - .4, w("h5", "volvería")))
sc3("h5", "globo", lambda r: dict(spin=0, lon=-60, amp=[[r(w("h5", "aplastando")), 11000], [r(w("h5", "acomoda")), 3500]], obl=[[0, .8], [r(w("h5", "aplastando")), .8], [r(w("h5", "volvería")), 0]], cloud=0, amb=.3, golpe=r(w("h5", "terremotos") - .1), cam=[[0, [0, 3, 32], [0, 0, 0], 40], [12, [0, 2, 26], [0, 0, 0], 40]]), o)

# ============================ 12 EL ESCUDO
def o(c, t, A): x, y, v = A("externo"); tag(c, "HIERRO LÍQUIDO", x, y, K(t, w("e1", "hierro") - .2), YEL, -330, -190, 50); x, y, v = A("manto"); chip(c, "A CASI 3.000 km", 400, 800, 46, RED, K(t, w("e1", "tres") - .2), "c", WH)
sc3("e1", "globo", lambda r: dict(nucleo=1, remolino=.12, cam=[[0, [0, 5, 40], [0, 0, 0], 42], [8, [0, 2, 26], [0, 0, 0], 42]]), o)
def o(c, t, A): chip(c, "GIRO → REMOLINOS → GENERADOR", W / 2, 190, 50, YEL, K(t, w("e2", "remolinos") - .3), "c"); x, y, v = A("interno"); T(c, "N", x, y - 40, 90, RED, K(t, w("e2", "magnético") - .2), anchor="c", font=FT); T(c, "S", x, y + 110, 90, SEA, K(t, w("e2", "magnético") - .2), anchor="c", font=FT)
sc3("e2", "globo", lambda r: dict(nucleo=1, remolino=[[0, .12], [2.5, .5]], cam=[[0, [0, 1, 18], [0, 0, 0], 42], [9, [3, 3, 20], [0, 0, 0], 42]]), o, cut="fade")
def o(c, t, A): x, y, v = A("escudo"); tag(c, "ESCUDO MAGNÉTICO", x, y, K(t, w("e3", "escudo") - .1), SKY, -60, -150, 46); chip(c, "VIENTO SOLAR: +1 MILLÓN DE km/h", 500, 820, 44, YEL, K(t, w("e3", "solar") - .3), "c"); x, y, v = A("norte"); tag(c, "AURORAS", x, y, K(t, w("e3", "auroras") - .2), TEAL, 180, -80, 46)
sc3("e3", "globo", lambda r: dict(spin=.03, lon=-90, campo=999, solar=r(w("e3", "viento") - .6), cam=[[0, [-6, 10, 48], [0, 0, 0], 44], [12, [4, 8, 42], [0, 0, 0], 44]]), o)
def o(c, t, A): big(c, "EL ESCUDO SE APAGA", W / 2, 210, 110, RED, prog(t, w("e4", "apague") - .3, w("e4", "apague") + .1) * OUT(t, w("e4", "tardaría") - .2)); chip(c, "TARDARÍA MILES DE AÑOS", W / 2, 200, 50, YEL, K(t, w("e4", "miles") - .2), "c")
sc3("e4", "globo", lambda r: dict(spin=[[0, .05], [3, 0]], lon=-90, campo=r(w("e4", "generador")), campoD=4, solar=-5, cam=[[0, [6, 6, 42], [0, 0, 0], 44], [12, [-4, 4, 30], [0, 0, 0], 44]]), o, cut="fade")
@sc2("e7", "cielo")
def carteles(c, t):
    tb = w("e7", "borraran") - .2; c.rectangle(0, 620, W, 500); c.set_source_rgb(*SEA); c.fill(); [line(c, [(x, 660 + 40 * (j % 5)), (x + 60, 660 + 40 * (j % 5))], WH, 5, .4) for j, x in enumerate(range(-60 + int(t * 50) % 140, W, 140))]
    for i in range(9): x = (i * 130 + t * 130 * (1 if t < tb else .5)) % 1500 - 100; off = 0 if t < tb else 60 * math.sin(i * 2.3 + (t - tb) * 2) * clamp(t - tb); y = 260 + abs(i - 4) * 42 + off; b = 26 * math.sin(t * 9 + i); line(c, [(x - 46, y - b), (x, y), (x + 46, y - b)], INK, 12)
    xt = 300 + (t - S("e7")) * 45; c.save(); c.translate(xt, 780); c.rotate(.1 * math.sin(t * 2)); [poly(c, [(q * 70, 20), (q * 70 + 50 * q - 30, 90 + 20 * math.sin(t * 4 + q)), (q * 70 + 30, 60)], GREEN, 1, INK, 5) for q in (-1, 1)]; disc(c, 130, -6, 34, INK); disc(c, 130, -6, 28, GREEN); disc(c, 142, -12, 6, INK); c.save(); c.scale(1.5, .8); disc(c, 0, 0, 88, INK); disc(c, 0, 0, 81, h(0x8a6a3a)); c.restore(); [disc(c, q, -4, 22, h(0xb08a50)) for q in (-70, -10, 50)]; c.restore(); chip(c, "BRÚJULA INTERNA", 420, 190, 46, YEL, K(t, w("e7", "brújula") - .2), "c")
    x = 1480; rr(c, x - 12, 330, 24, 580, 6, h(0x8a5a3c), 1, INK, 5)
    for j, (n, s) in enumerate((("NORTE", 1), ("CASA", -1), ("ISLA", 1))):
        y = 360 + j * 130; k = 1 - K(t, tb + j * .15, .5); P = [(x - 190, y), (x + 170, y), (x + 230, y + 48), (x + 170, y + 96), (x - 190, y + 96)]; P = P if s > 0 else [(2 * x - a, b) for a, b in P]; poly(c, P, [YEL, RED, TEAL][j], 1, INK, 7); T(c, n, x, y + 74, 72, INK, k, anchor="c", font=FT, shadow=False); T(c, "?", x, y + 76, 76, INK, 1 - k, anchor="c", font=FT, shadow=False)
def o(c, t, A): x, y, v = A("venus"); chip(c, "VENUS", x, y - 10, 56, ORG, K(t, w("e5", "Venus") - .2), "c"); chip(c, "TIERRA", A("tierra")[0], A("tierra")[1] - 10, 56, SKY, K(t, S("e5") + .4), "c"); card(c, 710, 690, 500, 180, "un giro de Venus", "243 DÍAS", YEL, K(t, w("e5", "243") - .3), "su año: 225 días", 88); stamp(c, "SIN ESCUDO PROPIO", 1400, 830, prog(t, w("e5", "escudo") - .2, w("e5", "escudo") + .1), RED, 84); chip(c, "EN DISCUSIÓN", 960, 220, 48, YEL, K(t, w("e5", "discuten") - .2), "c")
sc3("e5", "obj", lambda r: dict(shot="venus"), o)
@sc2("e6", "menta")
def huracan(c, t):
    t0 = w("e6", "huracanes") - .2; k = 1 - ease(prog(t, w("e6", "Necesitan") - .4, w("e6", "remolino") + 1.2)) if t > t0 else 1; cx, cy = 700, 530; r = np.random.default_rng(3); mapa(c, 0, -75, 22, 24, .9, (110, 170, 1180, 720)); rr(c, 110, 170, 1180, 720, 10, INK, 0, CREAM, 8); c.save(); c.rectangle(112, 172, 1176, 716); c.clip()
    for a in range(5):
        for i in range(34): u = i / 34; g = a * PI2 / 5 - u * 4.6 * k + t * 1.5 * k; R_ = 40 + 330 * u; x, y = cx + R_ * math.cos(g) * 1.1, cy + R_ * math.sin(g) * .85 ; disc(c, x + (1 - k) * 220 * (r.random() - .5), y + (1 - k) * 180 * (r.random() - .5), (16 + 36 * math.sin(u * 3)) * (.35 + .65 * k), WH, .5 * (.25 + .75 * k))
    disc(c, cx, cy, 26, SEA, k); c.restore(); chip(c, "SIN GIRO, NO HAY REMOLINO", 1560, 300, 34, YEL, K(t, w("e6", "giro") - .2), "c"); stamp(c, "CANCELADO", cx, cy + 30, prog(t, w("e6", "remolino") - .1, w("e6", "remolino") + .2), RED, 150); person(c, 1590, 905, 420, YEL, t=t, al=-2.7, ar=2.7, al2=.2 * math.sin(t * 7), ar2=.2 * math.cos(t * 7)) if t > w("e6", "huracanes") else person(c, 1590, 905, 420, YEL, t=t)
def o(c, t, A): x, y, v = A("geo"); tag(c, "SATÉLITE DE TV", x, y, (K(t, w("e6", "antenas") - .2) if v else 0) * OUT(t, w("e6", "adorno") + 1), YEL, 120, -100, 44); big(c, "SIN SEÑAL", W / 2, 230, 130, RED, prog(t, w("e6", "mueve") - .5, w("e6", "mueve") - .1))
sc3(("e6", "antenas", -.5), "globo", lambda r: dict(spin=0, lon=-70, geo=r(w("e6", "adorno") - .3), cloud=.4, cam=[[0, [0, 10, 46], [0, 0, 0], 42], [10, [0, 14, 44], [0, 0, 0], 42]]), o, cut="diag")

# ============================ 13 ¿PUEDE PASAR?
def o(c, t, A): big(c, "¿PUEDE PASAR?", W / 2, 260, 170, YEL, prog(t, w("b1", "Puede") - .2, w("b1", "Puede") + .2))
sc3("b1", "calle", lambda r: dict(shot="quieto", cam=[[0, [3, 1.8, 5.4], [.4, 1.2, 0], 44], [7, [1, 1.6, 4.2], [.5, 1.2, 0], 42]]), o)
def o(c, t, A): cnt(c, t, 420, 340, 130, 1000000, w("b2", "millón") - .5, 1.5, YEL, lab="de asteroides gigantes"); chip(c, "TODOS DEL LADO CORRECTO", 1420, 820, 44, RED, K(t, w("b2", "correcto") - .4), "c", WH)
sc3("b2", "globo", lambda r: dict(spin=[[0, .10], [r(w("b2", "correcto")), .04]], lon=-100, aster=r(w("b2", "asteroides") - .3), hot=[[r(w("b2", "lado")), 0], [r(w("b2", "problemas")), .9]], cam=[[0, [0, 4, 36], [0, 0, 0], 42], [12, [-4, 3, 30], [0, 0, 0], 42]]), o)
def o(c, t, A): x, y, v = A("bateria"); big(c, "CIENTOS DE MILLONES DE AÑOS", W / 2, 210, 88, YEL, prog(t, w("b3", "cientos") - .3, w("b3", "cientos") + .1) * OUT(t, w("b3", "batería") - .2)); tag(c, "ENERGÍA DEL GIRO", x, y, K(t, w("b3", "batería") - .1), TEAL, 330, -160, 48)
sc3("b3", "obj", lambda r: dict(shot="cama", cam=[[0, [2, 9, 9.5], [0, 6.2, -2], 48], [r(w("b3", "cientos")), [1, 4.4, 13], [0, 3.8, -2], 50], [r(w("b3", "cientos")) + 9, [-1.5, 4, 11.6], [0, 3.6, -2], 50]]), o)
def o(c, t, A): verts(c, [(w("b7", "millón") - .3, "cohetes grandes", "1 MILLÓN", None, YEL), (w("b7", "millones") - .3, "empujando sin parar", "MILLONES DE AÑOS", None, RED)], t, vs=80, cw=520); nota(c, "Scientific American", K(t, w("b7", "Scientific") - .2))
sc3("b7", "globo", lambda r: dict(spin=[[0, .08], [12, .04]], lon=-100, cohetes=r(w("b7", "cohetes") - .2), cam=[[0, [4, 9, 30], [-3, 0, 0], 42], [12, [-2, 5, 24], [-3, 0, 0], 42]]), o)
def o(c, t, A): x, y, v = A("represa"); tag(c, "TRES GARGANTAS, CHINA", x, y, K(t, w("b4", "Tres") - .2), YEL, -180, -60, 44); card(c, 1300, 600, 520, 190, "el día se alarga", "0,00000006 s", RED, K(t, w("b4", "Sesenta") - .2), "con el embalse lleno", 80)
sc3("b4", "obj", lambda r: dict(shot="represa", llena=r(w("b4", "llenarse")) + 1), o)
def o(c, t, A): x, y, v = A("jap"); tag(c, "JAPÓN, 2011", x, y, K(t, w("b5", "Japón") - .2), YEL, 160, -120, 48); card(c, 110, 560, 520, 190, "el día se acortó", "−0,0000018 s", SKY, K(t, w("b5", "acortó") - .2), "cálculo de la NASA", 80)
sc3("b5", "globo", lambda r: dict(spin=0, lon=138, pins=dict(jap=[142.4, 38.3, r(w("b5", "Japón") - .3), P_]), golpe=r(w("b5", "Japón")), obl=[[r(w("b5", "acercó")), 0], [r(w("b5", "centro")) + .5, -.25]], cam=[[0, [0, 10, 28], [0, 2, 0], 40], [10, [0, 12, 22], [-2, 2, 0], 40]]), o)
def o(c, t, A): big(c, "MÁS RÁPIDO", 1430, 300, 120, YEL, prog(t, w("b5", "rápido") - .3, w("b5", "rápido") + .1))
sc3(("b5", "Como"), "obj", lambda r: dict(shot="patinadora", cambia=r(w("b5", "brazos") - .5)), o)
def o(c, t, A): chip(c, "EL HIELO SE DERRITE Y EL AGUA VA AL ECUADOR", W / 2, 190, 44, SKY, K(t, w("b6", "derrite") - .2), "c")
sc3("b6", "globo", lambda r: dict(spin=.02, lon=-45, flujo=r(w("b6", "derrite")), flujoInv=1, cloud=.3, cam=[[0, [0, 24, 22], [0, 0, 0], 40], [6, [0, 8, 29], [0, 0, 0], 40]]), o)
def o(c, t, A): card(c, 1290, 560, 530, 190, "el día se alarga", "+1,3 ms", RED, K(t, w("b6", "alarga") - .2), "por siglo (estudio con apoyo de la NASA)", 100)
sc3(("b6", "Es"), "obj", lambda r: dict(shot="patinadora", abre=1, cambia=r(w("b6", "abriendo") - .3), cam=[[0, [-2, 2.4, 6.6], [0, 1.7, 0], 44], [12, [1.8, 2.1, 6.4], [0, 1.7, 0], 44]]), o)

# ============================ 14 YA ESTÁ FRENANDO
def o(c, t, A): big(c, "YA ESTÁ FRENANDO", W / 2, 230, 140, RED, prog(t, w("t1", "frenando") - .4, w("t1", "frenando")) * OUT(t, w("t1", "culpa") - .4)); big(c, "¿QUIÉN FUE?", W / 2, 230, 140, YEL, prog(t, w("t1", "culpa") - .3, w("t1", "culpa") + .1))
sc3("t1", "globo", lambda r: dict(spin=.10, lon=-70, luna=[2.7, 24, -.9, .07, 1], cam=[[0, [0, 3, 26], [0, 0, 0], 42], [12, [-2, 5, 40], [6, 0, 0], 42]]), o)
def o(c, t, A): x, y, v = A("luna"); tag(c, "LA LUNA", x, y, K(t, w("t2", "Luna") - .1) if v else 0, YEL, -130, -130, 48); x, y, v = A("bulto"); tag(c, "BULTO DE AGUA", x, y, K(t, w("t2", "mareas") - .1), SKY, 60, 190, 44); big(c, "FRENO DE BICICLETA", W / 2, 210, 110, RED, prog(t, w("t2", "freno") - .2, w("t2", "freno") + .2)); nota(c, "marea exagerada para que se vea", K(t, w("t2", "mareas")))
sc3("t2", "globo", lambda r: dict(spin=.12, lon=-70, luna=[2.7, 23, .15, .02, 0], marea=r(w("t2", "gravedad")), adel=.3, flecha=r(w("t2", "girar") - .5), cam=[[0, [4, 10, 40], [6, 0, 0], 42], [12, [4, 15, 34], [6, 0, 0], 42]]), o)
def o(c, t, A): chip(c, "MIRANDO EL CIELO", W / 2, 200, 54, YEL, K(t, w("t3", "gente") - .1) * OUT(t, w("t3", "Babilonia")), "c"); x, y, v = A("tabla"); tag(c, "TABLILLA DE BARRO", x + 60, y + 190, K(t, w("t3", "tablillas") - .1), SKY, 260, 60, 42); x, y, v = A("eclipse"); tag(c, "ECLIPSE", x, y, K(t, w("t3", "eclipses") - .2) if v else 0, YEL, -180, 20, 44); card(c, 1370, 600, 460, 180, "Babilonia", "HACE 2.700 AÑOS", YEL, K(t, w("t3", "2.700") - .4), None, 66)
sc3("t3", "obj", lambda r: dict(shot="tablilla"), o)
@sc2("t4")
def dosrelojes(c, t):
    k = B(t, S("t4"), .6); q = ease(prog(t, w("t4", "diferencia") - .4, w("t4", "cinco") + .4)); hh = 8 + (t - S("t4")) * .25; reloj(c, 520, 520, 260, hh + 5.6 * q, k, rim=SKY); reloj(c, 1400, 520, 260, hh, k, rim=RED); chip(c, "SI GIRARA SIEMPRE IGUAL", 520, 860, 40, SKY, K(t, w("t4", "igual") - .5), "c"); chip(c, "LO QUE VIERON EN BABILONIA", 1400, 860, 40, RED, K(t, w("t4", "eclipses") - .2), "c", WH); big(c, "+5 HORAS", 960, 530, 130, YEL, prog(t, w("t4", "cinco") - .2, w("t4", "cinco") + .2), "de diferencia")
def o(c, t, A): cnt(c, t, 430, 360, 190, 19, w("t5", "diecinueve") - .7, 1.2, YEL, suf=" HORAS", lab="duraba el día", v0=24); chip(c, "DURANTE ~1.000 MILLONES DE AÑOS", 480, 560, 36, SKY, K(t, w("t5", "mil") - .2), "c")
sc3("t5", "globo", lambda r: dict(spin=[[0, .1], [3, .5]], lon=-70, axis=0, luna=[3.4, 17, -.3, .16, 2], cam=[[0, [0, 4, 34], [-5, 0, 0], 42], [10, [0, 3, 30], [-5, 0, 0], 42]]), o)
def o(c, t, A): x, y, v = A("reloj"); tag(c, "23 HORAS Y MEDIA", x, y, K(t, w("t5", "veintitrés") - .1), YEL, 150, -90, 50) if t < w("t5", "no") - .3 else None; x, y, v = A("dino"); bubble(c, x - 40, y - 190, "No me alcanza el día", K(t, w("t5", "no") - .2), CREAM, True, 50, 460)
sc3(("t5", "dinosaurios", -.9), "obj", lambda r: dict(shot="dino", reloj=1), o, cut="whip")
def o(c, t, A): x, y, v = A("rayas"); tag(c, "1 RAYITA = 1 DÍA", x, y, K(t, w("t8", "rayita") - .1), YEL, 190, -110, 50); cnt(c, t, 420, 340, 180, 400, w("t8", "cuatrocientos") - .8, 1, RED, suf=" DÍAS", lab="por año, hace 400 millones de años", v0=365)
sc3("t8", "obj", lambda r: dict(shot="coral"), o)
@sc2("t6", "limon")
def veinticinco(c, t):
    cx = 1640; tierra(c, cx, 330, 130, -70 - (t - S("t6")) * 40, OUT(t, w("t6", "organizándote") - .6)) if t < w("t6", "organizándote") - .2 else None; T(c, "EL DÍA SE ALARGA", 130, 230, 70, INK, K(t, S("t6")), font=FT, shadow=False); big(c, "2 milisegundos por siglo", 560, 370, 88, YEL, K(t, w("t6", "dos") - .3)); x0, x1, y = 180, 1740, 640; f = ease(prog(t, w("t6", "25") - .4, w("t6", "200") + .4)); line(c, [(x0, y), (x1, y)], INK, 12); line(c, [(x0, y), (x0 + (x1 - x0) * f, y)], RED, 20); [line(c, [(x0 + i * (x1 - x0) / 10, y - 20), (x0 + i * (x1 - x0) / 10, y + 20)], INK, 6) for i in range(11)]
    T(c, "HOY · 24 h", x0, y + 80, 48, INK, K(t, S("t6") + .5), font=FT, shadow=False); T(c, "25 h", x1, y + 80, 60, RED, K(t, w("t6", "25") - .2), anchor="r", font=FT, shadow=False); xx = x0 + (x1 - x0) * f; person(c, xx, y - 10, 200, SEA, t=t, al=.5 * math.sin(t * 8), ar=-.5 * math.sin(t * 8)); k = K(t, w("t6", "200") - .3); T(c, f"{int(200 * f)} MILLONES DE AÑOS", 960, y + 220, 130, INK, k, anchor="c", font=FT, shadow=False); chip(c, "AGENDAR", 1600, 300, 54, RED, K(t, w("t6", "organizándote") - .3), "c", WH)
@sc2("t7", cut="circle")
def segundo(c, t):
    tv = w("t7", "octubre") - .3; a = OUT(t, tv)
    if a > 0:
        reloj(c, 560, 530, 300, 11.985 + .0, B(t, S("t7"), .6), rim=SKY, sec=((t - S("t7")) * .4) % 1); r = np.random.default_rng(5); P = [(1010 + i * 20, 560 + 130 * math.sin(i * .5) * .5 + 60 * (r.random() - .5) + (i / 38) * 120) for i in range(39)]; f = prog(t, w("t7", "rápido") - 1.4, w("t7", "rápido") + .3); T(c, "DURACIÓN DEL DÍA (esquema)", 1010, 330, 44, WH, K(t, S("t7") + .4), font=FT); line(c, [(1000, 380), (1000, 800), (1800, 800)], WH, 6, .7); line(c, P[:max(2, int(39 * f))], YEL, 9) if f > 0 else None; big(c, "− 1 SEGUNDO", 1400, 560, 130, RED, prog(t, w("t7", "restarle") - .2, w("t7", "restarle") + .2), "nunca se hizo")
    k = K(t, tv)
    if k > 0:
        rr(c, 300, 180, 1320, 680, 30, CREAM, k, INK, 8); T(c, "15 DE OCTUBRE DE 2026 · LOS PAÍSES VOTAN", 960, 270, 52, INK, k, anchor="c", font=FT, shadow=False)
        for i in range(30): x, y = 430 + (i % 10) * 118, 480 + (i // 10) * 96; kk = K(t, tv + .3 + i * .03, .3); up = t > w("t7", "votaron") - .2; disc(c, x, y, 24, [h(0xd9a07a), h(0x8a5a3c), h(0xf0c49a)][i % 3], kk); rr(c, x - 28, y + 22, 56, 34, 14, [RED, SEA, YEL, VIO][i % 4], kk); (rr(c, x + 24, y - 60, 14, 80, 7, [h(0xd9a07a), h(0x8a5a3c), h(0xf0c49a)][i % 3], kk) if up and i % 7 else None)
        stamp(c, "ADIÓS SEGUNDO EXTRA", 960, 420, prog(t, w("t7", "terminan") - .1, w("t7", "terminan") + .2), RED, 120, -.05); chip(c, "DESDE MAYO DE 2027", 960, 800, 50, YEL, K(t, w("t7", "mayo") - .2), "c")
@sc2("t9", "menta")
def servidores(c, t):
    tc = w("t9", "caer") - .1; r = np.random.default_rng(6)
    for i in range(6):
        x = 130 + i * 190; d = t - tc - i * .12; fall = 0 if d < 0 else min(1.45, 2.2 * d * d); c.save(); c.translate(x + 150, 860); c.rotate(fall * (1 if i % 2 else .8)); c.translate(-150, 0); rr(c, 0, -560, 160, 560, 14, h(0x2a3270), 1, INK, 7)
        for j in range(8): rr(c, 16, -540 + j * 66, 128, 48, 6, INK); [disc(c, 36 + q * 26, -516 + j * 66, 8, (RED if d > 0 else [TEAL, YEL][(i + j + q + int(t * 4)) % 2])) for q in range(4)]
        c.restore()
    card(c, 1330, 190, 480, 180, "segundo extra de", "2012", YEL, K(t, w("t9", "2012") - .2), None, 110); chip(c, "SITIOS CAÍDOS", 1570, 440, 48, RED, K(t, w("t9", "caer")) * OUT(t, w("t9", "Tierra") - .3), "c", WH)
    for j, (n, q) in enumerate((("TELÉFONO", "teléfono"), ("BANCOS", "bancos"), ("GPS", "GPS"))): chip(c, n, 1570, 540 + j * 84, 46, CREAM, K(t, w("t9", q) - .2) * OUT(t, w("t9", "Tierra") - .2), "c")
    k = K(t, w("t9", "Tierra") - .2)
    if k > 0: tierra(c, 1600, 560, 160 * k + .1, -70 - t * 30); reloj(c, 1600, 560, 60, t * .5, k, rim=YEL)

# ============================ 15 LA LUNA AL RESCATE
def o(c, t, A): big(c, "¿PARA SIEMPRE?", W / 2, 230, 140, YEL, prog(t, w("r1", "siempre") - .5, w("r1", "siempre") - .1))
sc3("r1", "globo", lambda r: dict(spin=0, lon=-40, amp=11000, cloud=.2, amb=.05, sun=[-1, .25, .35], cam=[[0, [0, 3, 34], [0, 0, 0], 40], [9, [0, 2, 25], [0, 0, 0], 40]]), o)
def o(c, t, A): x, y, v = A("luna"); tag(c, "LA LUNA SIGUE", x, y, K(t, w("r2", "Luna") - .1) if v else 0, YEL, 80, -130, 46); big(c, "AHORA EMPUJAN", W / 2, 210, 120, TEAL, prog(t, w("r2", "empujarían") - .4, w("r2", "empujarían")))
sc3("r2", "globo", lambda r: dict(spin=[[r(w("r2", "empujarían")) - 1, 0], [r(w("r2", "empujarían")) + 3, .03]], lon=-40, amp=11000, cloud=.2, luna=[2.7, 22, -.5, .14, 0], marea=r(w("r2", "mareas") - .4), adel=-.2, cam=[[0, [0, 12, 42], [2, 0, 0], 42], [12, [-2, 16, 38], [2, 0, 0], 42]]), o)
def o(c, t, A): big(c, "NOS DA CUERDA", W / 2, 220, 140, YEL, prog(t, w("r3", "cuerda") - .4, w("r3", "cuerda")))
sc3("r3", "globo", lambda r: dict(spin=[[0, .01], [r(w("r3", "cuerda")) + 1, .16]], lon=-60, amp=[[0, 11000], [r(w("r3", "cuerda")) + 1, 0]], cloud=.35, luna=[2.7, 22, .9, .16, 1], flecha=r(w("r3", "girar") - .4), cam=[[0, [-2, 12, 40], [1, 0, 0], 42], [11, [0, 4, 30], [1, 0, 0], 42]]), o)
def o(c, t, A): big(c, "NO SALE EL SOL", W / 2, 230, 110, WH, prog(t, w("r4", "Sol") - .4, w("r4", "Sol")) * OUT(t, w("r4", "Sos") - .1)); big(c, "GIRÁS VOS", W / 2, 230, 140, YEL, prog(t, w("r4", "Sos") - .1, w("r4", "Sos") + .3) * OUT(t, w("r4", "planeta")))
sc3("r4", "calle", lambda r: dict(shot="amanecer", este=1, sale=.3, alto=r(w("r4", "nunca")) + 1, sx=30, gente=3, senala=40), o)

# ============================ FRASES AGREGADAS (para llegar a 20+ minutos)
def o(c, t, A):
    u = t - w("w7", "estampido") + .1
    for q in range(5):
        v = u - q * .13
        if 0 < v < 1.6: c.new_path(); c.arc(W / 2, 560, 1200 * eout(v / 1.6), 0, PI2); c.set_source_rgba(1, 1, 1, .75 * (1 - v / 1.6)); c.set_line_width(26 - 4 * q); c.stroke()
    stamp(c, "¡BUUUM!", W / 2, 300, prog(u, 0, .25) * OUT(t, w("w7", "caza") - .4), YEL, 190); big(c, "DE SANTIAGO A TIJUANA", W / 2, 240, 120, RED, prog(t, w("w7", "Santiago") - .3, w("w7", "Santiago") + .1), "todas las calles al mismo tiempo")
sc3("w7", "calle", lambda r: dict(shot="viento", cam=[[0, [12, 3, 12], [-2, 4, -8], 56], [14, [6, 7, 18], [0, 4, -8], 56]]), o)
def o(c, t, A): x, y, v = A("vos"); tag(c, "VOS: TODO NORMAL", x, y, K(t, w("o7", "nada") - .4) * OUT(t, w("o7", "cuenta")), YEL, 140, -150, 46); x, y, v = A("costa"); tag(c, "LA COSTA", x, y, K(t, w("o7", "costa") - .1) if v else 0, RED, -120, -120, 50); big(c, "VIENE HACIA VOS", W / 2, 230, 130, RED, prog(t, w("o7", "viene") - .1, w("o7", "viene") + .3))
sc3("o7", "mar", lambda r: dict(shot="barco", llega=r(w("o7", "cuenta")), choca=r(E("o7")) + .9), o)
@sc2("s7", "cielo")
def gps(c, t):
    k = B(t, S("s7"), .6); t1 = w("s7", "día") - .3; f = ease(prog(t, t1, w("s7", "kilómetro") + .2)); x0, y0, w_, h_ = 360, 130, 560, 780; c.save(); c.translate(640, 520); c.scale(max(.001, k), max(.001, k)); c.translate(-640, -520); rr(c, x0 - 18, y0 - 18, w_ + 36, h_ + 36, 60, INK); c.save(); gq.rrect(c, x0, y0, w_, h_, 44); c.clip(); c.set_source_rgb(*h(0xe9f3e2)); c.paint(); ox, oy = -330 * f, 120 * f
    for i in range(-4, 9): line(c, [(x0 + i * 130 + ox, y0 - 50), (x0 + i * 130 + ox + 60, y0 + h_ + 50)], WH, 30); line(c, [(x0 - 400 + ox, y0 + i * 130 + oy), (x0 + w_ + 400 + ox, y0 + i * 130 + oy - 40)], WH, 30)
    c.save(); c.translate(x0 + w_ / 2 + 330 + ox, y0 + h_ / 2 - 100 + oy); c.scale(1.5, 1); disc(c, 0, 0, 130, SKY); c.restore(); hx, hy = x0 + w_ / 2 + ox, y0 + h_ / 2 + 30 + oy; rr(c, hx - 44, hy - 40, 88, 70, 6, RED, 1, INK, 6); poly(c, [(hx - 62, hy - 36), (hx, hy - 92), (hx + 62, hy - 36)], YEL, 1, INK, 6); c.restore()
    px, py = x0 + w_ / 2, y0 + h_ / 2 + 10 * math.sin(t * 3) * .4; disc(c, px, py, 46 + 60 * ((t * .9) % 1), SEA, .3 * (1 - (t * .9) % 1)); disc(c, px, py, 34, WH); disc(c, px, py, 25, SEA); c.restore()
    q = K(t, S("s7") + 1.2) * OUT(t, t1 - .3)
    if q > 0:
        ex, ey = 1440, 600; tierra(c, ex, ey, 210 * q + .1, -70 - (t - S("s7")) * 26); T(c, "¿CUÁNTO GIRÓ LA TIERRA?", 1440, 250, 62, INK, K(t, w("s7", "giró") - .4) * OUT(t, t1 - .3), anchor="c", font=FT, shadow=False)
        for i in range(4): g = t * .55 + i * PI2 / 4; sx, sy = ex + 380 * math.cos(g), ey + 150 * math.sin(g) - 40; c.save(); c.translate(sx, sy); c.scale(q, q); rr(c, -22, -22, 44, 44, 6, YEL, 1, INK, 5); [rr(c, s * 58 - 30, -13, 60, 26, 3, SEA, 1, INK, 4) for s in (-1, 1)]; c.restore(); u = (t * 1.2 + i * .25) % 1; (disc(c, sx + (760 - sx) * u, sy + (520 - sy) * u, 9, RED, q * math.sin(u * 3.14)) if i == int(t * .8) % 4 else None)
    T(c, "EN UN SOLO DÍA", 1080, 300, 66, INK, K(t, t1), font=FT, shadow=False); T(c, f"{num(1.8 * f, 1)} km", 1080, 500, 220, RED, K(t, t1), font=FT, shadow=False); T(c, "de error, si nadie lo corrige", 1085, 570, 44, INK, K(t, t1 + .5), shadow=False); T(c, "cuenta de GeoQuark", 1085, 620, 28, INK, K(t, t1 + .8), shadow=False); bubble(c, 1080, 680, "Ha llegado a su destino", K(t, w("s7", "llegado") - .2), CREAM, False, 54, 640); chip(c, "(ES UN LAGO)", 1330, 880, 44, SEA, K(t, w("s7", "lago") - .2), "c", WH)
def o(c, t, A): chip(c, "SEMBRAR: AL AMANECER", 520, 220, 48, YEL, K(t, w("l10", "sembrar") - .2), "c"); chip(c, "COSECHAR: ANTES DEL MEDIODÍA", 1360, 220, 48, ORG, K(t, w("l10", "cosechar") - .2), "c"); big(c, "AGRICULTURA CONTRARRELOJ", W / 2, 400, 100, RED, prog(t, w("l10", "corriendo") - .5, w("l10", "corriendo") - .1))
sc3("l10", "obj", lambda r: dict(shot="flores", v=.5, cam=[[0, [-6, 1.2, 5], [0, 1.6, -1], 50], [13, [5, 3.4, 6.5], [0, 1.6, -1], 48]]), o)
@sc2("p5", "menta")
def chimbo(c, t):
    cx, cy = 960, 560; k = B(t, S("p5"), .6); a, b = 430, 300; c.save(); c.translate(cx, cy); c.scale(max(.001, k), max(.001, k)); c.save(); c.new_path(); c.save(); c.scale(a, b); c.arc(0, 0, 1, 0, PI2); c.restore(); c.clip(); mapa(c, 0, -155, 0, 5.4, 1, (-a, -b, 2 * a, 2 * b)); c.restore(); c.new_path(); c.save(); c.scale(a, b); c.arc(0, 0, 1, 0, PI2); c.restore(); c.set_source_rgb(*WH); c.set_line_width(8); c.stroke(); disc(c, 0, 0, 16, RED)
    mon = lambda x, y, ang, hh, col: (c.save(), c.translate(x, y), c.rotate(ang), poly(c, [(-70, 12), (0, -hh), (70, 12)], col, 1, INK, 6), poly(c, [(-70 * .34, -hh * .66), (0, -hh), (70 * .34, -hh * .66), (6, -hh * .56), (-8, -hh * .72)], WH), c.restore())
    g = math.radians(-28); ex, ey = a * math.cos(math.pi - g * -1), 0; th = math.radians(152); px, py = a * math.cos(th), -b * math.sin(th); mon(a, 0, math.pi / 2, 105, ORG); mon(px, py, -math.pi / 2 + (math.pi - th) * 1.35, 138, VIO); t1 = w("p5", "centro") - .2; q = ease(prog(t, t1, t1 + .9)); ux, uy = px * 1.27, py * 1.36
    if q > 0: line(c, [(0, 0), (ux * q, uy * q)], VIO, 12, 1, [2, 20]); line(c, [(0, 0), ((a + 105) * q, 0)], YEL, 12, 1, [2, 20])
    c.restore(); chip(c, "DESDE EL MAR: GANA EL EVEREST", 1430, 190, 42, VIO, K(t, w("p5", "nivel") - .2) * OUT(t, w("p5", "Pero") - .1), "c", WH); chip(c, "DESDE EL CENTRO: OTRA HISTORIA", 1430, 190, 42, YEL, K(t, w("p5", "centro") - .3), "c"); chip(c, "EVEREST", 430, 250, 52, VIO, K(t, w("p5", "Everest") - .2), "c", WH); chip(c, "CHIMBORAZO, ECUADOR", 1560, 400, 46, YEL, K(t, w("p5", "Chimborazo") - .2), "c"); big(c, "+2 km", 1600, 760, 150, YEL, prog(t, w("p5", "gana", 1) - .2, w("p5", "gana", 1) + .2), "desde el centro de la Tierra"); nota(c, "forma y alturas exageradas", K(t, S("p5") + 1))
def o(c, t, A): cnt(c, t, 430, 360, 170, 40, w("m7", "40") - .6, 1, SKY, pre="−", suf=" cm", lab="por día, en el ecuador (promedio)"); stamp(c, "HOTEL CON VISTA AL BARRO", 1250, 260, prog(t, w("m7", "barro") - .4, w("m7", "barro") - .1), RED, 86, -.04)
sc3("m7", "mar", lambda r: dict(shot="retira", ido=.5, idoD=r(E("m7")), cam=[[0, [6, 7, 30], [-2, 1, 0], 50], [14, [-2, 5, 25], [8, 0, -2], 50]]), o)
def o(c, t, A): pinlab([("golfo", "GOLFO DE MÉXICO = LAGO", w("a7", "encerrado") - .2, SKY, 150, -120), ("baja", "BAJA CALIFORNIA", w("a7", "Baja") - .1, YEL, -120, 130)])(c, t, A); big(c, "MÉXICO CRECE", W / 2, 220, 110, YEL, prog(t, w("a7", "Crece") - .1, w("a7", "Crece") + .3) * OUT(t, w("a7", "encerrado") - .3))
sc3("a7", "globo", lambda r: dict(spin=0, lon=-100, amp=[[.4, 0], [r(w("a7", "encerrado")), 11000]], cloud=0, amb=.35, sun=[.1, .4, 1], pins=dict(golfo=[-90, 25, r(w("a7", "encerrado") - .3), S_], baja=[-112, 26, r(w("a7", "Baja") - .2), L_]), ps=.5, cam=[[0, [0, 9, 17], [0, 3.8, 7], 40], [11, [-.4, 8.4, 14.6], [0, 4, 7], 40]]), o)
def o(c, t, A): pinlab([("boca", "DESEMBOCADURA DE HOY", w("h6", "desembocadura") - .2, YEL, -160, -150)])(c, t, A); big(c, "EL MAR YA NO ESTÁ AHÍ", W / 2, 220, 100, SKY, prog(t, w("h6", "ahí") - .7, w("h6", "ahí") - .3) * OUT(t, w("h6", "Tendría"))); chip(c, "SIGUE CUESTA ABAJO, POR EL FONDO VIEJO", W / 2, 200, 46, YEL, K(t, w("h6", "cuesta") - .2), "c")
sc3("h6", "globo", lambda r: dict(spin=0, lon=-46, amp=[[r(w("h6", "desembocadura")), 1500], [r(w("h6", "ahí")), 12300]], cloud=0, amb=.35, sun=[.2, .2, 1], pins=dict(boca=[-49.5, .3, r(w("h6", "desembocadura") - .3), L_]), ps=.45, cam=[[0, [-1, 1, 17], [-.6, .2, 7], 40], [13, [.8, 1.2, 14.6], [.6, .4, 7], 40]]), o)
def o(c, t, A): chip(c, "EL AIRE TAMBIÉN PROTEGE", W / 2, 200, 52, SKY, K(t, w("e8", "aire") - .2) * OUT(t, w("e8", "satélites") - .3), "c"); [chip(c, n, 420 + j * 540, 230, 46, [YEL, ORG, RED][j], K(t, w("e8", q) - .2), "c") for j, (n, q) in enumerate((("SATÉLITES", "satélites"), ("REDES ELÉCTRICAS", "redes"), ("ASTRONAUTAS", "astronautas")))]
sc3("e8", "globo", lambda r: dict(spin=0, lon=-70, campo=-9, solar=-5, iss=.55, issa=-.9, issv=.1, sun=[-1, .2, .5], cam=[[0, [-5, 3, 25], [-2, 1, 0], 44], [13, [3, 4, 23], [0, .5, 0], 44]]), o)
@sc2("b8", "limon")
def hormiga(c, t):
    ta = w("b8", "hormiga") - .5; a0 = OUT(t, ta); L = [("TERREMOTO", "terremoto"), ("VOLCÁN", "volcán"), ("BOMBA", "bomba"), ("TODAS LAS BOMBAS", "nucleares")]
    if a0 > 0:
        tierra(c, 960, 560, 260, -70 - (t - S("b8")) * 34, a0)
        for j, (n, q) in enumerate(L): x, y = [(400, 330), (1520, 330), (400, 760), (1520, 760)][j]; k = K(t, w("b8", q) - .2) * a0; chip(c, n, x, y, 50, RED, k, "c", WH); k2 = K(t, w("b8", q) + .5) * a0; [line(c, [(x - 70 * k2, y - 50 * s * k2), (x + 70 * k2, y + 50 * s * k2)], INK, 16) for s in (-1, 1)] if k2 > .01 else None
    k = K(t, ta + .1, .6)
    if k > 0:
        c.save(); c.translate(1400 * (1 - k), 0); line(c, [(0, 850), (W, 850)], INK, 12); [line(c, [(i * 90, 862), (i * 90 + 46, 862)], h(0x8a5a3c), 22) for i in range(22)]
        for i in range(3): x = 760 + i * 440; rr(c, x, 420, 410, 360, 26, [RED, SEA, RED][i], 1, INK, 9); [rr(c, x + 40 + q * 118, 480, 92, 110, 10, ICE, 1, INK, 6) for q in range(3)]; [(disc(c, x + q, 800, 50, INK), disc(c, x + q, 800, 22, STEEL)) for q in (90, 320)]
        p_ = 5 * abs(math.sin(t * 9)); x = 640 + p_; [line(c, [(x + q, 800), (x + q + 20 * s * math.sin(t * 14 + q), 846)], INK, 8) for q, s in ((-70, 1), (-40, -1), (-5, 1))]; c.save(); c.translate(x - 92, 780); c.scale(1.4, 1); disc(c, 0, 0, 34, INK); c.restore(); disc(c, x - 34, 784, 24, INK); disc(c, x + 14, 766, 30, INK); disc(c, x + 22, 760, 8, WH); disc(c, x + 25, 760, 4, INK); line(c, [(x + 10, 740), (x + 30, 700), (x + 56, 704)], INK, 6); line(c, [(x + 36, 778), (x + 106, 770)], INK, 9)
        for i in range(3): u = (t * 1.4 + i / 3) % 1; disc(c, x - 10 - 60 * u, 720 - 70 * u + 18 * i, 8 * (1 - u) + .1, SKY)
        c.restore(); stamp(c, "ACTITUD: 10/10", 480, 330, prog(t, w("b8", "actitud") - .2, w("b8", "actitud") + .1), RED, 110)
def o(c, t, A): x, y, v = A("luna"); cnt(c, t, 430, 330, 150, 3.8, w("t10", "cuatro") - .5, .8, YEL, pre="+", suf=" cm", lab="más lejos cada año", dec=1); chip(c, "LÁSER Y ESPEJOS EN LA LUNA", W / 2, 840, 46, TEAL, K(t, w("t10", "láser") - .3) * OUT(t, w("t10", "Se", 0) + 99), "c"); chip(c, "COMO TUS UÑAS", 1460, 220, 54, RED, K(t, w("t10", "uñas") - .4), "c", WH)
sc3("t10", "globo", lambda r: dict(spin=.04, lon=-110, luna=[2.7, [[0, 19], [r(E("t10")), 27]], .1, .012, 1], laser=r(w("t10", "láser") - .2), cam=[[0, [4, 5, 36], [7, 0, 0], 42], [15, [8, 8, 40], [9, 0, 0], 42]]), o)

# ============================ RESUMEN
def punto(n, s1, s2, col, t0):
    def o(c, t, A):
        k = back(prog(t, t0, t0 + .45))
        if t > t0: c.save(); c.translate(250, 300); c.scale(k, k); disc(c, 0, 0, 120, INK); disc(c, 0, 0, 108, col); T(c, n, 0, 70, 190, INK, 1, anchor="c", font=FT, shadow=False); c.restore(); big(c, s1, 1060, 270, 110, WH, prog(t, t0 + .2, t0 + .6)); chip(c, s2, 1060, 390, 48, col, K(t, t0 + 1), "c")
    return o
sc3("z1", "calle", lambda r: dict(shot="freno", stop=r(w("z1", "todo") - .2), lento=.3, cam=[[0, [-6, 3, 10], [0, 2, -2], 52], [10, [-3, 4, 13], [5, 3.6, -3], 54]]), punto("1", "DE GOLPE: TODO SIGUE", "EL PROBLEMA NO ES QUE PARE EL SUELO", YEL, w("z1", "Uno") - .2))
sc3("z2", "globo", lambda r: dict(spin=.01, lon=-45, amp=[[0, 0], [r(w("z2", "polos")), 11000]], cloud=.2, cam=[[0, [0, 5, 30], [0, -2, 0], 42], [12, [0, 3, 28], [0, -2, 0], 42]]), punto("2", "DESPACIO: 1 DÍA = 1 AÑO", "Y LOS OCÉANOS SE MUDAN A LOS POLOS", SKY, S("z2") + .1))
sc3(("z2", "tres", -.4), "globo", lambda r: dict(spin=.12, lon=-70, luna=[2.7, 19, -.4, .06, 0], cam=[[0, [0, 4, 36], [3, -2, 0], 42], [8, [0, 3, 32], [3, -2, 0], 42]]), punto("3", "LA TIERRA YA FRENA", "MUY, MUY DESPACIO", RED, w("z2", "tres") - .2), cut="whip")
def o(c, t, A):
    for j, (n, q, col) in enumerate((("DÍA ETERNO", "día", YEL), ("LA NOCHE", "noche", SKY), ("EL ATARDECER", "atardecer", RED))):
        k = K(t, w("z3", q) - .2); x = 400 + j * 560
        if k > 0: c.save(); c.translate(x, 330); c.scale(back(k), back(k)); rr(c, -240, -150, 480, 260, 26, INK, .9, col, 8); (sol(c, 0, -50, 46, t) if j == 0 else (disc(c, 0, -50, 50, CREAM), disc(c, 22, -62, 42, INK)) if j == 1 else (sol(c, 0, -30, 46, t, col=ORG), c.rectangle(-232, -28, 464, 60), c.set_source_rgb(*INK), c.fill(), line(c, [(-200, -28), (200, -28)], ORG, 7))); T(c, n, 0, 82, 72, col, 1, anchor="c", font=FT, shadow=False); c.restore()
    chip(c, "TE LEO EN LOS COMENTARIOS", W / 2, 560, 56, YEL, K(t, w("z3", "comentarios") - .5), "c")
sc3("z3", "calle", lambda r: dict(shot="caravana", cam=[[0, [-8, 4, 20], [0, 4.5, 0], 52], [16, [6, 4, 18], [0, 4.5, 0], 52]]), o)
LOGO = cairo.ImageSurface.create_from_png(os.path.join(HERE, "..", "..", "tools", "assets", "logo_perfil.png"))
def o(c, t, A):
    k = K(t, w("z4", "suscribite") - .6, .6)
    if k > 0:
        s = 330 / LOGO.get_width() * back(k); c.save(); c.translate(W / 2, 330); c.save(); c.scale(s, s); c.translate(-LOGO.get_width() / 2, -LOGO.get_height() / 2); c.new_path(); c.arc(LOGO.get_width() / 2, LOGO.get_height() / 2, LOGO.get_width() / 2, 0, PI2); c.clip(); c.set_source_surface(LOGO); c.paint_with_alpha(min(1, k)); c.restore(); c.restore(); T(c, "GeoQuark", W / 2, 620, 130, WH, k, anchor="c", font=FT); kb = back(prog(t, w("z4", "suscribite") - .1, w("z4", "suscribite") + .35)); pu = 1 + .04 * math.sin(t * 5)
        if t > w("z4", "suscribite") - .1: c.save(); c.translate(W / 2, 740); c.scale(kb * pu, kb * pu); rr(c, -270, -62, 540, 124, 62, RED, 1, WH, 6); T(c, "SUSCRIBITE", 0, 32, 84, WH, 1, anchor="c", font=FT, shadow=False); c.restore()
sc3("z4", "globo", lambda r: dict(spin=.10, lon=-70, luna=[2.7, 22, -1.2, .08, 2], cam=[[0, [0, 3, 26], [0, 0, 0], 42], [14, [0, 8, 44], [0, 1, 0], 42]]), o)
