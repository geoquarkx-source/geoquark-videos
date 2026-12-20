# Escenas (se ejecuta dentro de make.py). sc3 = 3D + superposición · sc2 = 2D animado.
Y_, G_, O_, R_, W_c, B_ = YEL, TEAL, ORG, RED, WH, BLUE
def one(shot, **kw): return lambda r: dict(shot=shot, **{k: (v(r) if callable(v) else v) for k, v in kw.items()})
def at(k, word=None, d=0.0, n=0): return lambda r: r((w(k, word, n) if word else S(k)) + d)
def preg(c, x, y, s, t=0, col=YEL, look=0, happy=True):
    """la Pregunta en 2D, centrada en (x, y), s = ancho"""
    q = s / 200; c.save(); c.translate(x, y + 4 * q * math.sin(t * 4)); c.scale(q, q)
    for a in (-34, 34): line(c, [(a, 60), (a + 8 * math.sin(t * 8 + a), 108)], INK, 12); rr(c, a - 14, 100, 34, 17, 8, WH, 1, INK, 5)
    poly(c, [(-60, 50), (-84, 104), (-8, 62)], col, 1, INK, 9); rr(c, -100, -70, 200, 138, 40, col, 1, INK, 9); poly(c, [(-56, 52), (-74, 92), (-14, 58)], col)
    bl = .12 if (t % 3.3) < .12 else 1
    for a in (-34, 34): disc(c, a, -14, 19, WH); c.save(); c.translate(a + 5 * look, -12); c.scale(1, bl); disc(c, 0, 0, 10.5, INK); c.restore()
    c.new_path(); (c.arc(0, 12, 17, .3, math.pi - .3) if happy else c.arc(0, 36, 15, math.pi + .4, PI2 - .4)); c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def casita(c, x, y, s, col, a=1): poly(c, [(x - s * .5, y), (x - s * .5, y - s * .5), (x + s * .5, y - s * .5), (x + s * .5, y)], WH, a, INK, s * .06); poly(c, [(x - s * .62, y - s * .48), (x, y - s), (x + s * .62, y - s * .48)], col, a, INK, s * .06); c.rectangle(x - s * .12, y - s * .32, s * .24, s * .32); c.set_source_rgba(*GRA, a); c.fill()
def panel(c, x, y, ww, hh, k=1, r=34, col=WH): rr(c, x + 9, y + 12, ww, hh, r, INK, .18 * k); rr(c, x, y, ww, hh, r, col, .97 * k)
def bar(c, x, y, ww, hh, f, col, lab, val, k, lz=44, vz=70):
    if k <= 0: return
    T(c, lab, x, y - 18, lz, INK, k, shadow=False); rr(c, x, y, ww, hh, 16, WH, .75 * k); rr(c, x, y, max(20, ww * f), hh, 16, col, k); tw = tw_(c, val, vz, FT); inside = ww * f > tw + 60; T(c, val, x + ww * f - 24 if inside else x + ww * f + 24, y + hh / 2 + vz * .35, vz, fgof(col) if inside else INK, k, anchor="r" if inside else "l", font=FT, shadow=False)

# ============================ INTRO
def gancho(c, t, A):
    k = OUT(t, w("i1", "Tocás") - .15, .25); z = 1 + .03 * math.sin(t * 3)
    if k > 0: c.save(); c.translate(W / 2, 260); c.scale(z, z); big(c, "¿A DÓNDE VIAJA", 0, -20, 120, INK, k); big(c, "TU PREGUNTA?", 0, 170, 150, YEL, k); c.restore()
sc3("i1", "viaje", one("fibra", cam=[[0, [.9, .5, 4.6], [0, .35, 0], 58], [4, [-.8, .7, 5.6], [0, .5, 0], 58]]), gancho)
sc3(("i1", "Tocás"), "viaje", lambda r: dict(shot="mano", sale=r(w("i1", "enviar") - .1), cam=[[0, [-1.6, 2.7, 7.2], [.5, 1.6, 0], 42], [3.4, [1.6, 2.5, 7.4], [1.1, 1.65, 0], 42]]), ov(("chip", "2 segundos", w("i1", "segundos") - .2, Y_, dict(x=1450, y=330, size=80))), cut="whip")
sc3(("i1", "inteligencia"), "red", lambda r: dict(shot="cinta", w=[[.15 + i * .42, q] for i, q in enumerate(["Podés", "hacer", "una", "tortilla", "con", "papas"])], cam=[[0, [-3, 3.4, 10.4], [-.4, 1.9, 0], 46], [4, [1, 3.2, 9.6], [.2, 2, 0], 46]]), ov(("big", "¿MAGIA?", w("i1", "magia"), Y_, dict(size=170, y=270))), cut="zoom")
sc3("i2", "viaje", one("mar"), ov(("big", "UN OCÉANO", w("i2", "océano"), Y_)), cut="zoom")
sc3(("i2", "entró"), "edif", one("fuera", cam=[[0, [8, 2.4, 24], [8, 2, 6], 46], [2, [8.2, 1.7, 13], [8.3, 1.3, 5], 46]]), cut="whip")
sc3(("i2", "pasó"), "rack", one("camioneta"), ov(("tag", "cam", "CAMIONETA", w("i2", "camioneta"), O_), ("tag", "rack", "UN ARMARIO", w("i2", "pasó") + .4, Y_, dict(dx=-90))), cut="up")
sc3(("i2", "calentó"), "obj", one("jacuzzi", temp=[[0, .6], [1.6, 2.8]]), cut="circle")
@sc2("i3", "marfil")
def i3(c, t):
    T(c, "ELECTRICIDAD EN UN AÑO", 110, 170, 60, INK, K(t, S("i3")), font=FT, shadow=False); k = lambda q, d=.9: eout(prog(t, q, q + d))
    a = S("i3") + .4; bar(c, 110, 290, 1500, 130, k(a), YEL, "Centros de datos del mundo", "485 TWh", K(t, a)); b = w("i3", "México") - .4; bar(c, 110, 520, 1500, 130, 259 / 485 * k(b), TEAL, "Todo México", "~259", K(t, b)); d = w("i3", "Argentinas") - .5; kk = K(t, d)
    if kk > 0:
        T(c, "Tres Argentinas", 110, 732, 44, INK, kk, shadow=False)
        for q in range(3): ww = 1500 * 121 / 485; u = eout(prog(t, d + q * .18, d + q * .18 + .4)); rr(c, 110 + q * ww, 750, max(8, ww * u - 8), 110, 16, [BLUE, h(0x62bfee), BLUE][q], min(1, u * 2)); T(c, "121", 110 + q * ww + ww / 2, 828, 60, WH, u, anchor="c", font=FT, shadow=False)
    nota(c, "AIE (2025) · Worldometer (consumo por país)", .0 if kk < .9 else 0); T(c, "AIE, 2025 · Worldometer", 1810, 905, 25, GRA, .8, anchor="r", shadow=False)
sc3(("i3", "Hay"), "edif", one("vecino", cam=[[0, [4, 4, 13], [1.5, 2.6, -4], 46], [6, [-3, 3.4, 12], [.5, 2.2, -2], 46]]), ov(("stamp", "¡VENGAN!", w("i3", "ruegan"), G_, dict(x=560, y=300)), ("stamp", "¡FUERA!", w("i3", "votan"), R_, dict(x=1380, y=380, rot=.05))), cut="whip")
sc3("i4", "esp", lambda r: dict(shot="globo", lon=-74, arco=[[-58.4, -34.6], [-77.5, 39], r(w("i4", "seguir") - .2), 2.2], vuelta=r(w("i4", "vuelta") - 1.3), giro=.02, cam=[[0, [-4, 1, 34], [0, 0, 0], 40], [8, [2, 2, 27], [0, 1, 0], 40]]), ov(("big", "VAMOS A SEGUIRLA", w("i4", "seguir"), Y_, dict(size=100))), cut="zoom")
sc3("i5", "edif", one("pasillo", cam=[[0, [.4, 1.5, 7.5], [0, 1.2, 0], 52], [4, [-.5, 1.7, 2.8], [0, 1.1, -3], 54], [10, [.5, 1.6, -4], [0, 1.1, -10], 54]]), ov(("big", "NO VA A PARAR", w("i5", "parar"), O_, dict(y=400, hasta=w("i5", "Al"))), ("big", "¿CUÁNTAS CASAS?", w("i5", "casas"), Y_, dict(y=400))))

# ============================ 1 LA NUBE NO EXISTE
sc3("n1", "viaje", one("nube", cae=99), ov(("big", "LA NUBE", w("n1", "nube"), W_c, dict(y=780))))
sc3("n2", "viaje", lambda r: dict(shot="nube", cae=r(w("n2", "Pesa") - .35), cam=[[0, [-5, 3.4, 17], [0, 5, 0], 46], [3, [2, 3, 16], [0, 4.4, 0], 46], [8, [9, 6, 17], [0, 2, 0], 46]]), ov(("big", "MILES DE TONELADAS", w("n2", "toneladas") - .3, O_, dict(size=100, hasta=w("n2", "paga"))), ("stamp", "PAGA LA LUZ", w("n2", "luz"), R_, dict(size=110))))
sc3("n3", "viaje", lambda r: dict(shot="mano", sale=.1, cam=[[0, [-2, 2.7, 7.8], [.9, 1.6, 0], 42], [5, [2, 2.5, 7.4], [1.1, 1.6, .3], 42]]), ov(("tag", "preg", "TU PREGUNTA", S("n3") + .5, Y_, dict(hasta=S("n3") + 3)), ("big", "NADA MUY PROFUNDO", w("n3", "profundo"), W_c, dict(size=72, x=1500, y=300))))
sc3(("n3", "Sale"), "viaje", one("antena", sale=at("n3", "ondas", -.6)), ov(("tag", "antena", "ANTENA", w("n3", "antena"), Y_, dict(dx=-120)), ("chip", "ONDAS DE RADIO", w("n3", "ondas"), O_, dict(y=200))), cut="diag")
sc3("n4", "viaje", one("fibra"), ov(("big", "LUZ", w("n4", "luz"), Y_, dict(size=170, hasta=w("n4", "Destellos"))), ("chip", "más fino que un cabello", w("n4", "cabello") - .6, G_, dict(hasta=w("n4", "Viaja"))), ("cnt", 200000, w("n4", "200.000"), Y_, dict(suf=" km/s", lab="la luz, adentro del vidrio"))))
sc3("n5", "viaje", one("mar", cam=[[0, [-12, 3.4, 9], [-8, 1.2, 0], 48], [6, [3, 2.2, 7], [1, 1.1, 0], 48]]), ov(("chip", "CABLE SUBMARINO", w("n5", "mar"), Y_)))
sc3(("n5", "Si"), "viaje", one("ojo", cierra=at("n5", "parpadeo", -.05)), ov(("big", "UN PARPADEO", w("n5", "parpadeo"), Y_), ("nota", "Buenos Aires–Virginia, ida y vuelta: ~0,1–0,15 s · cuenta de GeoQuark")), cut="circle")
PN = dict(vir=[-77.5, 39], que=[-100.4, 20.6], sp=[-46.6, -23.5], stgo=[-70.7, -33.4], can=[-55.9, -34.7], tex=[-99.7, 32.4], ore=[-121.2, 45.6], irl=[-6.3, 53.3])
sc3("n5b", "esp", lambda r: dict(shot="globo", lon=-82, giro=.0, pins={k: v + [r(S("n5b")) + .3 + i * .16, 0x12b886] for i, (k, v) in enumerate(PN.items())}, arco=[[-58.4, -34.6], [-99.7, 32.4], r(w("n5b", "elige") - .2), 1.2], cam=[[0, [0, 2, 33], [0, 0, 0], 40], [10, [3, 4, 25], [0, 1.6, 0], 40]]), ov(("big", "¿A CUÁL?", w("n5b", "cuál"), Y_, dict(hasta=w("n5b", "Como")))))
sc3(("n5b", "Como"), "red", one("mozo", cam=[[0, [-5, 4, 8], [-1, .9, -1.6], 46], [6, [3, 3.4, 6.6], [.4, .9, -1], 46]]), ov(("stamp", "EN OTRO CONTINENTE", w("n5b", "continente") - .3, O_, dict(size=90))), cut="whip")
sc3("n6", "viaje", one("ojo", cierra=at("n6", "Parpadeá", .25), cam=[[0, [-1, 2.4, 8], [0, 2.5, 0], 44], [4, [1, 2.4, 7.6], [0, 2.5, 0], 44]]), ov(("big", "¡LISTO!", w("n6", "Listo"), G_, dict(size=150))))
sc3(("n6", "Lo"), "edif", one("fuera", cam=[[0, [20, 5, 30], [2, 2.6, 0], 42], [7, [9, 2, 13.5], [8.3, 1.5, 5], 44]]), ov(("big", "LO LENTO ES PENSAR", w("n6", "pensar"), O_, dict(size=100))), cut="zoom")

# ============================ 2 EL EDIFICIO
sc3("e1", "edif", one("fuera"), ov(("tag", "edif", "CAJA GRIS", w("e1", "gris"), Y_, dict(dx=-60)), ("tag", "cerca", "CERCA", w("e1", "cerca"), O_, dict(dy=-120)), ("chip", "sin cartel · casi sin ventanas", w("e1", "cartel"), W_c, dict(y=220)), ("big", "ABURRIDÍSIMO", w("e1", "aburridísimo"), INK, dict(hasta=w("e1", "Una")))))
sc3("e2", "edif", one("techo", abre=at("e2", "techo", -.5)), ov(("tag", "filas", "ARMARIOS CON COMPUTADORAS", w("e2", "armarios"), Y_, dict(hasta=w("e2", "Miles"))), ("chip", "casi ninguna persona", w("e2", "persona"), O_)))
sc3("e3", "edif", one("pasillo", ruido=at("e3", "ruido", -.1), para=at("e3", "ruido", -.1)), ov(("cnt", 85, w("e3", "85"), O_, dict(suf=" decibeles", lab="los ventiladores")), ("chip", "las 24 horas", w("e3", "veinticuatro"), Y_, dict(y=420))))
sc3("e3b", "edif", one("guardia", pasa=at("e3b", "Tu", .1)), ov(("tag", "guardia", "GUARDIAS", w("e3b", "guardias"), Y_), ("big", "MÁS QUE UN AEROPUERTO", w("e3b", "aeropuerto") - .3, O_, dict(size=84, hasta=w("e3b", "Tu")))))
sc3("e4", "edif", lambda r: dict(shot="patio", t=[r(w("e4", "Transformadores")), r(w("e4", "Generadores")), r(w("e4", "calor") - .6)]), ov(("tag", "trafo", "TRANSFORMADORES", w("e4", "Transformadores"), G_, dict(dx=60, dy=-110, hasta=w("e4", "Generadores"))), ("tag", "gen", "GENERADORES DIÉSEL", w("e4", "Generadores"), Y_, dict(dx=-80, hasta=w("e4", "techo"))), ("tag", "calor", "SACAN EL CALOR", w("e4", "calor"), O_, dict(hasta=w("e4", "Casi"))), ("big", "NO APAGARSE NUNCA", w("e4", "apagarse"), R_, dict(size=110))))
sc3("e5", "edif", one("hyper", isla=at("e5", "cuarto", -.2)), ov(("tag", "dc", "11 EDIFICIOS", w("e5", "Luisiana"), G_, dict(dx=-90)), ("tag", "isla", "MANHATTAN", w("e5", "Manhattan"), B_, dict(hasta=w("e5", "Cuando"))), ("cnt", 4, w("e5", "cuatro"), Y_, dict(suf=" millones de casas", lab="la electricidad que podría usar (EE.UU.)", size=100)), ("nota", "Hyperion, Meta · IEEE Spectrum, 2026 · dibujo esquemático")))
sc3("e6", "edif", one("techo", abre=-3, cam=[[0, [-6, 13, 14], [0, 0, 0], 44], [8, [3, 6, 12], [0, 1, 0], 44]]), ov(("big", "EL EDIFICIO", w("e6", "edificio", 0, 1) if 0 else w("e6", "entero") - .3, Y_, dict(y=220, hasta=w("e6", "receta"))), ("big", "ES LA COMPUTADORA", w("e6", "computadora"), G_, dict(y=390, hasta=w("e6", "receta")))))

# ============================ 3 EL ARMARIO
sc3("c1", "rack", one("frente"), ov(("tag", "preg", "TU PREGUNTA", S("c1") + .3, Y_, dict(hasta=S("c1") + 3)), ("big", "¿QUÉ TIENE ADENTRO?", w("c1", "adentro"), INK, dict(size=90))))
sc3("c2", "rack", one("explota", abre=at("c2", "desarmarlo", .2)), ov(("card", "Vera Rubin · NVIDIA, 2026", "un armario", w("c2", "Rubin"), G_, dict(x=110, y=190, vs=70)), ("card", "pesa casi", "2 toneladas", w("c2", "dos"), O_, dict(x=110, y=400)), ("card", "tiene", "1.300.000 piezas", w("c2", "piezas") - .6, Y_, dict(x=110, y=610))))
sc3("c3", "rack", one("cables"), ov(("tag", "chip", "72 CHIPS", w("c3", "72"), Y_, dict(hasta=w("c3", "cables"))), ("cnt", 5000, w("c3", "cables"), O_, dict(suf=" cables", lab="de cobre", x=420, y=280, size=110)), ("big", "MÁS DE 3 km", w("c3", "tres"), Y_, dict(x=1420, y=280, size=110)), ("chip", "los 72, como uno solo", w("c3", "uno"), G_, dict(y=800))))
sc3("c4", "rack", one("chip", entra=at("c4", "chip", -.2)), ov(("cnt", 336, w("c4", "336.000"), Y_, dict(suf=".000 millones", lab="de transistores en un solo chip", size=110, d=1.2)),))
sc3(("c4", "Son", -.1), "rack", one("transistores"), ov(("big", "PRENDIDO", w("c4", "prendido"), Y_, dict(x=560, hasta=w("c4", "Hay"))), ("big", "APAGADO", w("c4", "apagado"), GRA, dict(x=1360, hasta=w("c4", "Hay"))), ("big", "40 POR CADA PERSONA", w("c4", "cuarenta"), G_, dict(size=110, sub="de las 8.200 millones del planeta"))), cut="zoom")
@sc2("c5", "menta")
def c5(c, t):
    a = w("c5", "humanidad") - .4; T(c, "TODA LA HUMANIDAD", 110, 190, 90, INK, K(t, S("c5")), font=FT, shadow=False); r = np.random.default_rng(5); cs = [TEAL, ORG, BLUE, YEL, VIO, PINK]
    for i in range(150):
        k = B(t, a - .3 + (i % 25) * .03 + (i // 25) * .05, .3)
        if k > 0:
            x, y = 130 + (i % 25) * 70, 300 + (i // 25) * 92; b_ = 7 * abs(math.sin(t * 6 + i * 1.7)); c.save(); c.translate(x, y - b_); c.scale(k, k); rr(c, -19, 2, 38, 44, 14, cs[(i * 7) % 6]); disc(c, 0, -14, 17, [h(0xd9a07a), h(0x8a5a3c), h(0xf0c49a)][i % 3]); c.restore()
            if (int(t * 3 + i * 1.3) % 7) == 0 and t > w("c5", "cuentas"): chip(c, ["2×3", "7+4", "9×8", "5+6"][i % 4], x, y - 52, 26, WH, 1, "c")
    if t > w("c5", "dos") - 1.4:
        k = K(t, w("c5", "dos") - 1.4); panel(c, 110, 620, 780, 235, k); d = 70 * eout(prog(t, w("c5", "dos") - 1.2, w("c5", "dos") + .3)); T(c, f"{int(d)} días", 150, 745, 120, ORG, k, font=FT, shadow=False); T(c, "todos, sin dormir", 150, 815, 44, INK, k, shadow=False)
    if t > w("c5", "chip") - .3:
        k = K(t, w("c5", "chip") - .3); panel(c, 1030, 620, 780, 235, k, col=GRA); T(c, "1 segundo" if t > w("c5", "segundo", 1) - .2 else "…", 1070, 745, 120, YEL, k, font=FT, shadow=False); T(c, "un solo chip, según el fabricante", 1070, 815, 44, WH, k, shadow=False)
sc3("c5b", "rack", one("memoria", mem=at("c5b", "memoria", -.2)), ov(("tag", "hbm", "MEMORIA", w("c5b", "memoria"), Y_, dict(dy=-150, hasta=w("c5b", "ingredientes"))), ("tag", "super", "EL SÚPER, LEJOS", w("c5b", "supermercado") - .2, R_, dict(dx=-120, dy=120, hasta=w("c5b", "Acordate"))), ("stamp", "ACORDATE DE ESTA", w("c5b", "Acordate") + .2, O_, dict(size=100))))
@sc2("c6", "marfil")
def c6(c, t):
    paper(c, 300, 130, 1320, 730, B(t, S("c6") - .2), -.015)
    for q in range(11): line(c, [(40, 110 + q * 58), (1280, 110 + q * 58)], BLUE, 2, .3)
    line(c, [(120, 20), (120, 710)], RED, 3, .5); r = np.random.default_rng(2); n = int(max(0, (t - S("c6") - .3)) ** 2.1 * 5)
    for i in range(min(n, 60)): a, b = int(r.integers(2, 99)), int(r.integers(2, 99)); s_ = f"{a}×{b}={a*b}" if i % 2 else f"{a}+{b}={a+b}"; T(c, s_, 150 + (i % 6) * 188, 100 + (i // 6) * 58, 31, [INK, GRD, SEA][i % 3], 1, shadow=False)
    c.identity_matrix(); c.scale(l3.OW / W, l3.OH / H); big(c, "× + × + × +", W / 2, 260, 150, YEL, K(t, w("c6", "Multiplicar") - .1) * OUT(t, w("c6", "Como"))); stamp(c, "CON UN ATAQUE DE ANSIEDAD", W / 2, 480, prog(t, w("c6", "ataque") - .2, w("c6", "ataque") + .1), ORG, 92)
sc3("c7", "red", one("tortilla", vuelta=at("c7", "inventa", -.3)), ov(("big", "NO LA BUSCA", w("c7", "busca"), GRA, dict(hasta=w("c7", "inventa") - .3)), ("big", "LA INVENTA", w("c7", "inventa"), Y_, dict(size=150))))

# ============================ 4 PALABRA POR PALABRA
sc3("p1", "red", one("cajones", no=at("p1", "diga", .7)), ov(("stamp", "NO HAY CAJONES", w("p1", "cebolla") - .3, R_, dict(size=110))))
sc3("p2", "red", one("perillas"), ov(("big", "MILES DE MILLONES DE PERILLAS", w("p2", "perillas") - .4, Y_, dict(size=78, hasta=w("p2", "entrenar") - .3)), ("big", "ENTRENAR", w("p2", "entrenar"), G_, dict(size=140, sub="es la escuela: se hace antes"))))
@sc2("p3", "menta")
def p3(c, t):
    L = ["¿Qué", "cocino", "con", "dos", "huevos…?"]; nums = ["4812", "20977", "363", "9031", "71540"]; a = w("p3", "pedacitos") - .2; b = w("p3", "números") - .2; z = .0
    xs = [130, 400, 790, 1050, 1290]; ws = [230, 350, 220, 200, 420]; sp = ease(prog(t, a, a + .4))
    if t < b + 1.6:
        for i, s_ in enumerate(L):
            x = xs[i] + (i - 2) * 20 * sp; fl = ease(prog(t, b + i * .12, b + .35 + i * .12)); sy = abs(1 - 2 * fl) + .02; c.save(); c.translate(x + ws[i] / 2, 420); c.scale(1, sy); rr(c, -ws[i] / 2 + 8, -78, ws[i], 170, 30 * sp + 4, INK, .18); rr(c, -ws[i] / 2, -88, ws[i], 170, 30 * sp + 4, YEL if fl < .5 else GRD); T(c, s_ if fl < .5 else nums[i], 0, 24, 76, INK if fl < .5 else WH, 1, anchor="c", font=FT, shadow=False); c.restore()
        chip(c, "llega el examen", W / 2, 200, 56, WH, K(t, w("p3", "examen") - .2), "c")
    else:  # red de nodos
        e = b + 1.6; r = np.random.default_rng(4); cols = [(300 + i * 330, [180 + (j + .5) * 640 / n for j in range(n)]) for i, n in enumerate((5, 7, 8, 7, 1))]; ph = (t - e) * 1.6
        for i in range(4):
            for y0 in cols[i][1]:
                for y1 in cols[i + 1][1]: k = max(0, 1 - abs((ph - i * .7) - .5) * 1.5); line(c, [(cols[i][0], y0), (cols[i + 1][0], y1)], ORG if k > 0 and r.random() > .6 else GRD, 3 + 4 * k * (r.random() > .5), .42 + .5 * k)
        for i, (x, ys) in enumerate(cols):
            for j, y in enumerate(ys): k = max(0, 1 - abs(ph - i * .7) * 1.3); disc(c, x, y, 40 if i < 4 else 80, INK); disc(c, x, y, (33 if i < 4 else 70), YEL if k > .25 or (i == 4 and ph > 2.8) else WH)
        T(c, "?", cols[4][0], 548, 130, INK, 1, anchor="c", font=FT, shadow=False); big(c, "¿QUÉ VIENE DESPUÉS?", 900, 200, 90, YEL, K(t, w("p3", "después") - .6))
sc3("p4", "red", lambda r: dict(shot="cinta", w=[[.05, "Podés"], [.25, "hacer"], [.5, "una"], [r(w("p4", "Tortilla") + .25), "tortilla"], [r(w("p4", "siguiente") - .3), "con"], [r(w("p4", "siguiente") + .25), "papas"]]), None)
def o(c, t, A):
    for j, (s_, v, f, q, col) in enumerate([("silla", "0,1 %", .03, w("p4", "Silla"), PINK), ("sopa", "14 %", .22, w("p4", "Sopa"), ICE), ("tortilla", "62 %", .80, w("p4", "Tortilla"), YEL)]):
        kk = K(t, q - .15) * OUT(t, w("p4", "siguiente") + .4); y = 150 + j * 130
        if kk > 0: panel(c, 90, y, 700, 112, kk); rr(c, 100, y + 10, max(40, 680 * f * eout(prog(t, q, q + .5))), 92, 26, col, kk); T(c, s_, 135, y + 75, 56, INK, kk, shadow=False); T(c, v, 760, y + 75, 56, INK, kk, anchor="r", font=FT, shadow=False)
    if t < w("p4", "siguiente"): nota(c, "porcentajes de ejemplo", K(t, w("p4", "Silla")))
SC[ID["p4"]]["o"] = o
sc3("p5", "red", lambda r: dict(shot="cinta", w=[[-9, "tortilla"], [-8, "con"]] + [[r(S("p5")) + .2 + i * .62, s_] for i, s_ in enumerate(["papas", "y", "cebolla", "bien", "dorada,", "a", "fuego", "bajo,", "sin", "apuro"])], cam=[[0, [-5, 3.2, 9.6], [-1.6, 1.8, 0], 46], [9, [1.6, 3.2, 10], [0, 2, 0], 46]]), ov(("big", "TODAVÍA LA ESTÁ CALCULANDO", w("p5", "calculando") - .6, O_, dict(size=80))))
sc3("p5b", "red", one("tortilla", vuelta=99, sin=at("p5b", "tortilla", -.1)), ov(("big", "¿ES VERDAD?", w("p5b", "verdad"), GRA, dict(hasta=w("p5b", "suena") - .5)), ("big", "¿SUENA BIEN?", w("p5b", "suena"), Y_, dict(hasta=w("p5b", "Pero"))), ("stamp", "TORTILLA SIN HUEVOS", w("p5b", "huevos") - .3, R_, dict(size=110))))
sc3("p6", "red", one("mozo"), ov(("tag", "mozo", "EL CHIP", S("p6") + .5, Y_, dict(hasta=w("p6", "tortilla") - .2)), ("chip", "tu tortilla", w("p6", "tortilla"), Y_, dict(x=480, y=200)), ("chip", "la tarea de otro", w("p6", "tarea"), B_, dict(x=960, y=200)), ("chip", "un poema de amor", w("p6", "poema"), PINK, dict(x=1440, y=300)), ("stamp", "REVISALO", w("p6", "revise"), R_, dict(x=1300, y=560, size=110))))
sc3("p7", "rack", one("chip", entra=-5, cam=[[0, [-3, 3.4, 5], [0, .3, 0], 42], [5, [1, 2.6, 4], [0, .4, 0], 42]]), ov(("big", "CALOR", w("p7", "calor"), O_, dict(size=200, y=320))))

# ============================ 5 LA MÁQUINA QUE HIERVE
sc3("h1", "edif", one("termica", calor=at("h1", "sale", -.2)), ov(("tag", "entra", "ENTRA ELECTRICIDAD", w("h1", "electricidad"), Y_, dict(dx=-40, dy=-120)), ("tag", "sale", "SALE CALOR", w("h1", "calor"), O_, dict(dy=-40))))
sc3("h2", "edif", one("termica", calor=-3, cam=[[0, [6, 10, 18], [0, 3, 0], 44], [8, [-6, 4, 14], [0, 2.6, 0], 44]]), ov(("big", "UNA ESTUFA GIGANTE", w("h2", "estufa"), O_, dict(size=110)), ("chip", "que de paso, te contesta", w("h2", "contesta") - .4, Y_, dict(y=370))))
@sc2("h2b", "calor")
def h2b(c, t):
    a = w("h2b", "sesenta") - .4; n = int(65 * clamp((t - a + .3) / 1.3)) if t > a - .3 else 0; k = K(t, S("h2b")); x0 = 130; panel(c, x0, 190, 330, 640, k, 24, GRA)
    for i in range(12): rr(c, x0 + 26, 216 + i * 50, 278, 38, 8, h(0x3c4653), k); rr(c, x0 + 40, 226 + i * 50, 16, 18, 4, TEAL if (int(t * 5) + i) % 3 else YEL, k); rr(c, x0 + 80, 228 + i * 50, 200, 14, 5, ORG, k * (.4 + .5 * abs(math.sin(t * 4 + i))))
    big(c, "¿CUÁNTO USA?", 1180, 520, 120, YEL, K(t, S("h2b") + .3) * OUT(t, a - .4)); T(c, "1 armario", x0 + 165, 165, 50, INK, k, anchor="c", font=FT, shadow=False); T(c, "=", 560, 560, 160, INK, K(t, a), anchor="c", font=FT, shadow=False)
    for i in range(n): casita(c, 720 + (i % 13) * 88, 330 + (i // 13) * 112, 66, [RED, TEAL, BLUE, VIO, GRD][(i * 3) % 5])
    if n: big(c, f"{n} CASAS", 1260, 190, 90, YEL, K(t, a))
    nota(c, "pico de consumo previsto para 2027 · AIE", K(t, a + 1))
@sc2("h3", "marfil")
def h3(c, t):
    a = w("h3", "cuarenta") - .5; f = .40 * eout(prog(t, a, a + 1)); cx, cy, R = 1330, 510, 300; hot = K(t, S("h3")) * OUT(t, a - .5)
    if t < a - .3:  # termómetro que sube
        g = clamp((t - S("h3")) / 2.6); x = 520; rr(c, x - 62, 170, 124, 540, 62, INK, hot); rr(c, x - 50, 182, 100, 516, 50, WH, hot); disc(c, x, 740, 108, INK, hot); disc(c, x, 740, 94, RED, hot); rr(c, x - 24, 650 - 420 * g, 48, 90 + 420 * g, 24, RED, hot); [line(c, [(x + 72, 250 + i * 84), (x + 110, 250 + i * 84)], INK, 8, hot) for i in range(5)]
        big(c, "EL CHIP SE FRENA", 1230, 380, 100, RED, K(t, w("h3", "frenarían") - .2) * hot, "para no quemarse"); preg(c, 1230, 720, 240, t, YEL, -1, t < w("h3", "frenarían"))
    else:
        k = K(t, a - .3); disc(c, cx + 8, cy + 12, R, INK, .2 * k); disc(c, cx, cy, R, WH, k); c.new_path(); c.move_to(cx, cy); c.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + PI2 * f); c.close_path(); c.set_source_rgba(*BLUE, k); c.fill(); disc(c, cx, cy, R * .58, CREAM, k); T(c, f"{int(round(f * 100))} %", cx, cy + 50, 140, SEA, k, anchor="c", font=FT, shadow=False); T(c, "ENFRIAR", 130, 400, 150, INK, k, font=FT, shadow=False); T(c, "llegó a costar hasta el 40 %", 135, 490, 52, INK, k, shadow=False); T(c, "de la electricidad del edificio", 135, 560, 52, INK, k, shadow=False)
sc3("h4", "rack", one("soplar"), ov(("tag", "frio", "AIRE FRÍO", w("h4", "frío"), B_, dict(dx=-90)), ("tag", "cal", "AIRE CALIENTE", w("h4", "caliente"), O_), ("stamp", "FUNCIONA", w("h4", "Funciona"), G_, dict(y=800, size=90))))
sc3(("h4", "Pero"), "obj", one("asado"), ov(("tag", "ab", "ABANICO", w("h4", "abanico"), Y_)), cut="whip")
sc3("h5", "rack", lambda r: dict(shot="placa", baja=r(w("h5", "plaquita") - .2), corre=r(w("h5", "corre") - .2)), ov(("tag", "placa", "PLACA DE METAL", w("h5", "plaquita"), Y_, dict(dx=-120, dy=140, hasta=w("h5", "corre"))), ("tag", "entra", "AGUA", w("h5", "líquido"), B_, dict(dx=-40)), ("tag", "sale", "SE LLEVA EL CALOR", w("h5", "lleva"), O_)))
sc3(("h5", "Por"), "obj", one("playa"), ov(("tag", "mar", "MEJOR", w("h5", "mar"), G_), ("tag", "vent", "PEOR", w("h5", "ventilador"), R_, dict(dx=-90))), cut="diag")
sc3("h6", "obj", lambda r: dict(shot="jacuzzi", temp=[[0, .5], [r(w("h6", "45") - .3), .6], [r(w("h6", "45") + .6), 2.0], [r(w("h6", "55")), 2.0], [r(w("h6", "55") + .7), 2.9]]), ov(("cnt", 45, w("h6", "45"), O_, dict(suf=" °C", lab="entra", x=420, size=150, v0=20)), ("cnt", 55, w("h6", "55"), R_, dict(suf=" °C", lab="sale", x=420, y=560, size=150, v0=45)), ("chip", "más caliente que un jacuzzi", w("h6", "jacuzzi") - .3, Y_, dict(x=1180)), ("nota", "NVIDIA, 2026")))
sc3("h7", "edif", one("cerrillos", agua=-3, aire=-3, plano=1), ov(("big", "ALCANZA CON EL AIRE", w("h7", "aire") - .2, G_, dict(size=100, hasta=w("h7", "Sin"))), ("chip", "sin heladeras gigantes", w("h7", "heladeras"), W_c, dict(x=620, y=230)), ("chip", "casi sin evaporar agua", w("h7", "evaporar"), B_, dict(x=1330, y=230))))
sc3("h8", "obj", one("botella"), ov(("big", "¿SE TOMA EL AGUA DEL MUNDO?", w("h8", "agua") - .5, Y_, dict(size=84)),))

# ============================ 6 AGUA
sc3("a1", "obj", one("botella", cam=[[0, [-4, 3, 8], [0, 2.1, 0], 44], [7, [1, 3.4, 6], [-1, 2.3, 0], 44]]), ov(("big", "1 PREGUNTA = 1 BOTELLA", w("a1", "botella") - .5, W_c, dict(size=90)), ("stamp", "¿VERDAD?", w("a1", "prueba"), R_, dict(x=1380, y=520, size=130))))
sc3("a2", "edif", lambda r: dict(shot="torre", vapor=r(w("a2", "evapora") - .4), suda=r(w("a2", "transpirando") - .2)), ov(("tag", "vos", "COMO VOS", w("a2", "vos"), Y_, dict(hasta=w("a2", "Echan"))), ("tag", "agua", "AGUA CALIENTE", w("a2", "torre"), O_, dict(dx=-200, dy=-120, hasta=w("a2", "Es"))), ("tag", "vapor", "SE EVAPORA", w("a2", "evapora"), B_, dict(dy=60)), ("chip", "barato, y ahorra electricidad", w("a2", "barato"), G_, dict(y=180, hasta=w("a2", "Pero")))))
sc3("a2b", "obj", lambda r: dict(shot="manta", t=[r(w("a2b", "hombros") - .3), r(w("a2b", "pies") - .2)], cam=[[0, [-4, 5, 7.6], [0, 1.4, 0], 44], [11, [4, 4.8, 7.6], [0, 1.4, 0], 44]]), ov(("chip", "menos agua", w("a2b", "agua"), B_, dict(x=600, size=64)), ("chip", "más electricidad", w("a2b", "electricidad"), O_, dict(x=1300, size=64)), ("big", "MANTA CORTA", w("a2b", "manta"), G_, dict(y=360, size=110, hasta=w("a2b", "pies") + .8))))
sc3("a3", "obj", lambda r: dict(shot="botella", gota=r(w("a3", "gota") - .3), cam=[[0, [-3.6, 3, 8.4], [-.2, 2.1, 0], 44], [5, [.6, 2.4, 5.6], [.9, 1.5, .4], 42], [12, [1.4, 2.8, 7.6], [0, 1.9, 0], 44]]), ov(("tag", "gota", "0,002 ml", w("a3", "sésamo") - .3, B_, dict(dy=-150, size=64)), ("cnt", 20, w("a3", "veinte"), Y_, dict(pre="menos de ", suf=" gotas", lab="sumando las centrales eléctricas", size=90, v0=0)), ("nota", "pregunta típica (mediana), julio de 2026 · OpenAI")))
@sc2("a4", "marfil")
def a4(c, t):
    paper(c, 330, 120, 900, 750, B(t, S("a4") - .2), -.02); T(c, "Informe", 60, 110, 80, INK, 1, font=FT, shadow=False)
    for i in range(12): rr(c, 60, 160 + i * 46, 780 - (i * 83) % 260, 16, 8, STEEL, .6)
    c.identity_matrix(); c.scale(l3.OW / W, l3.OH / H); x, y = 1180 + 70 * math.sin(t * .8), 590 + 30 * math.cos(t); line(c, [(x + 90, y + 90), (x + 240, y + 240)], INK, 44); disc(c, x, y, 170, INK); disc(c, x, y, 146, ICE, 1); T(c, "letra", x, y - 2, 70, INK, 1, anchor="c", font=FT, shadow=False); T(c, "chica", x, y + 64, 70, INK, 1, anchor="c", font=FT, shadow=False)
    for j, (s_, q, col) in enumerate([("dato de la propia empresa", "propia", YEL), ("nadie de afuera lo auditó", "auditó", ORG), ("no incluye fabricar los chips", "fabricar", RED), ("una tarea larga gasta mucho más", "larga", VIO)]): chip(c, s_, 110, 210 + j * 130, 54, col, K(t, w("a4", q) - .3), "l")
sc3("a5", "obj", one("piscinas", sale=.15, cam=[[0, [-8, 5, 24], [-2, 0, 10], 46], [4, [-18, 14, 34], [-2, 0, 2], 48], [10, [4, 30, 38], [0, 0, 0], 48], [16, [22, 12, 30], [2, 0, 2], 46]]), ov(("cnt", 1451, w("a5", "1.451"), G_, dict(suf=" centros", lab="Estados Unidos, 2024", hasta=w("a5", "Más"), size=110)), ("cnt", 157, w("a5", "ciento"), B_, dict(suf=" piscinas por día", lab="394 millones de litros, con sus centrales", size=110)), ("nota", "S. Ren, UC Riverside · estudio sin revisión por pares, dic. 2026")))
@sc2("a6", "agua")
def a6(c, t):
    for j, (n, q, col, gr) in enumerate([("ZONA LLUVIOSA", "lluviosa", BLUE, TEAL), ("ZONA SECA", "seca", ORG, h(0xd9a45a))]):
        k = K(t, w("a6", q) - .4); x = 90 + j * 890; panel(c, x, 170, 850, 660, k, 40, WH)
        if k < .05: continue
        c.save(); gq.rrect(c, x + 20, 190, 810, 620, 28); c.clip(); c.rectangle(x, 190, 850, 700); c.set_source_rgba(*(h(0xcfe6f2) if j == 0 else h(0xffe3b0)), k); c.fill(); c.rectangle(x, 640, 850, 200); c.set_source_rgba(*gr, k); c.fill(); lv = 120 if j == 0 else 120 * (1 - .75 * ease(prog(t, w("a6", "seca"), w("a6", "seca") + 2.4))); rr(c, x + 120, 800 - lv, 610, lv + 40, 30, BLUE, k)
        if j == 0: [line(c, [(x + (i * 97) % 850, 190 + ((i * 53 + t * 620) % 470)), (x + (i * 97) % 850 - 8, 222 + ((i * 53 + t * 620) % 470))], BLUE, 5, .8 * k) for i in range(34)]; [disc(c, x + 200 + i * 110, 260 + 20 * (i % 2), 80, WH, .9 * k) for i in range(5)]
        else: disc(c, x + 660, 320, 80, YEL, k); [line(c, [(x + 80 + i * 150, 660), (x + 130 + i * 150, 700), (x + 100 + i * 150, 740)], h(0x8a5a2c), 6, .7 * k) for i in range(5)]
        rr(c, x + 300, 520, 260, 130, 10, STEEL, k, INK, 6); rr(c, x + 300, 545, 260, 20, 4, TEAL, k); c.restore(); chip(c, n, x + 425, 190, 50, col, k, "c"); T(c, ["casi ni se nota", "puede ser todo"][j], x + 425, 480, 60, INK, K(t, w("a6", ["nota", "todo"][j]) - .3), anchor="c", font=FT, shadow=False)
    big(c, "¿DÓNDE?", W / 2, 470, 190, YEL, K(t, w("a6", "dónde") - .1) * OUT(t, w("a6", "lluviosa") - .6))
sc3("a7", "obj", one("vasos", toma=at("a7", "tercio", -1)), ov(("chip", "The Dalles, Oregón · 2024", w("a7", "Dalles"), G_, dict(size=50)), ("tag", "vaso", "1 DE CADA 3", w("a7", "Uno"), O_, dict(dy=-60)), ("nota", "agua usada por los centros de Google · OPB, 2026 (el alcalde disputa la cobertura)")))
sc3("a8", "edif", one("vecino", cam=[[0, [-6, 5, 14], [0, 2.6, -4], 46], [10, [4, 3.2, 10], [0, 2, 0], 46]]), ov(("stamp", "LA BOTELLA: MITO", w("a8", "mito"), R_, dict(size=96, hasta=w("a8", "Pero"))), ("stamp", "EL PROBLEMA: REAL", w("a8", "real"), G_, dict(size=96, hasta=w("a8", "vecino") - .3)), ("big", "ES DEL VECINO", w("a8", "vecino"), Y_)))

# ============================ 7 EL ENCHUFE
sc3("w1", "obj", one("tele", corre=at("w1", "quince", -.9)), ov(("tag", "reloj", "15 SEGUNDOS", w("w1", "quince"), Y_, dict(size=60, dx=-120, dy=-60)), ("nota", "0,33 Wh por pregunta típica · OpenAI, julio de 2026")))
sc3("w2", "obj", one("micro", sale=at("w2", "cincuenta", -1.6)), ov(("big", "50 PREGUNTAS", w("w2", "cincuenta"), Y_, dict(sub="= 1 minuto de microondas", hasta=w("w2", "aire"))), ("stamp", "MIRÁ EL AIRE ACONDICIONADO", w("w2", "acondicionado") - .4, B_, dict(size=80))))
@sc2("w3", "noche")
def w3(c, t):
    r = np.random.default_rng(3); n = int(min(240, 4 + max(0, t - S("w3")) ** 2.2 * 14))
    for i in range(n): x, y, q = r.random(3); s = 36 + 60 * q; preg(c, 60 + x * 1800, 140 + y * 760, s * B(t, S("w3") + min(5, (i / 14) ** .45) - .1, .3) + .5, t + i, [YEL, YEL, TEAL, ORG, PINK, BLUE][i % 6])
    big(c, "TODOS, TODO EL TIEMPO", W / 2, 330, 104, YEL, K(t, w("w3", "todos") - .2) * OUT(t, w("w3", "Y") - .1)); big(c, "Y LAS MÁQUINAS, SOLAS", W / 2, 330, 104, TEAL, K(t, w("w3", "solas") - .4))
sc3("w3b", "obj", one("bici", camion=at("w3b", "Pedir", .3)), ov(("tag", "bici", "TU RECETA", w("w3b", "bicicleta") - .4, Y_, dict(dx=-60)), ("cnt", 1000, w("w3b", "miles"), VIO, dict(pre="hasta ×", lab="la energía de un video, o más", hasta=w("w3b", "Tu") + .1)), ("tag", "camion", "UN VIDEO", w("w3b", "camión") - .4, VIO), ("nota", "AIE, 2026: de cientos a miles de veces más que un texto")))
@sc2("w4", "menta")
def w4(c, t):
    a = w("w4", "485") - .4; e = w("w4", "segundo") - .6
    if t < e:
        cnt(c, t, 560, 320, 190, 485, a + .4, 1, YEL, suf=" TWh", lab="centros de datos, 2025"); k = K(t, w("w4", "México") - .3)
        for j, (n, v, col, q) in enumerate([("México", 259, TEAL, "México"), ("3 Argentinas", 363, BLUE, "Argentinas"), ]): bar(c, 120, 540 + j * 180, 1640, 100, v / 485 * eout(prog(t, w("w4", q) - .3, w("w4", q) + .5)), col, n, str(v), K(t, w("w4", q) - .3))
        line(c, [(1760, 480), (1760, 840)], ORG, 10, k, [20, 18]); T(c, "485", 1740, 470, 50, ORG, k, anchor="r", font=FT, shadow=False)
    else:
        k = K(t, e); yr = 6.4 * eout(prog(t, w("w4", "seis") - .9, w("w4", "seis") + .2)); casita(c, 520, 760, 420, RED, k); reloj(c, 1350, 470, 220, (t - e) * 2.2, K(t, e + .1), WH, TEAL, 12, (t % 1)); big(c, "1 SEGUNDO", 1350, 820, 90, YEL, K(t, e + .2)); big(c, f"{num(yr, 1)} AÑOS", 520, 270, 120, TEAL, K(t, w("w4", "seis") - .9), "de una casa (200 kWh por mes)")
@sc2("w5", "marfil")
def w5(c, t):
    a = w("w5", "uno") - .3; k0 = OUT(t, w("w5", "tus") - .5, .3)
    if t < w("w5", "tus") - .2:
        for i in range(200):
            x, y = 130 + (i % 20) * 56, 180 + (i // 20) * 66; on = i < 3 and t > a; s = 46 * B(t, S("w5") + (i % 20) * .015 + (i // 20) * .03, .25); (rr(c, x + 23 - s / 2, y + 23 - s / 2, s, s, 10, ORG if on else MINT, k0, GRD if not on else INK, 3)) if s > 1 else None
        big(c, "1,5 %", 1560, 420, 170, ORG, K(t, a) * k0, "de la electricidad mundial"); 
        for s_, q in (("¿20 %?", "veinte"), ("¿LA MITAD?", "mitad")): stamp(c, s_, 1560, 720, prog(t, w("w5", q) - .2, w("w5", q) + .1) * OUT(t, w("w5", q) + .7, .2), RED, 100)
    for j, (s_, q, col) in enumerate([("tus fotos", "fotos", BLUE), ("tu banco", "banco", TEAL), ("tus series", "series", VIO)]):
        k = B(t, w("w5", q) - .3, .4)
        if k > .01: c.save(); c.translate(400 + j * 560, 500); c.scale(k, k); rr(c, -220, -230, 440, 460, 50, col); (rr(c, -130, -130, 260, 190, 20, WH), disc(c, 60, -80, 28, YEL), poly(c, [(-120, 50), (-40, -50), (20, 20), (60, -20), (120, 50)], GRD)) if j == 0 else (poly(c, [(-140, -60), (0, -150), (140, -60)], WH), [rr(c, -110 + i * 80, -40, 44, 100, 4, WH) for i in range(3)], rr(c, -140, 66, 280, 26, 4, WH)) if j == 1 else (rr(c, -150, -120, 300, 190, 20, WH), poly(c, [(-36, -75), (-36, 25), (56, -25)], VIO)); T(c, s_, 0, 180, 60, WH, 1, anchor="c", font=FT, shadow=False); c.restore()
@sc2("w6", "menta")
def w6(c, t):
    x0, y0, ww, hh = 190, 800, 1180, 560; a = w("w6", "2030") - .6; f = .5 * ease(prog(t, S("w6") - .2, S("w6") + 1.3)) + .5 * ease(prog(t, S("w6") + 2.2, a + 1.2)); Y = lambda v: y0 - v / 1000 * hh; panel(c, 110, 160, 1330, 710, 1); [line(c, [(x0, Y(v)), (x0 + ww, Y(v))], STEEL, 3, .5) for v in (250, 500, 750, 1000)]
    ys = [(2020, 270), (2022, 330), (2024, 415), (2025, 485), (2026, 560), (2028, 745), (2030, 950)]; X = lambda yr: x0 + (yr - 2020) / 10 * ww; pts = []
    for q in range(101): yr = 2020 + q / 10 * f; pts.append((X(yr), Y(float(np.interp(yr, *zip(*ys))))))
    poly(c, pts + [(pts[-1][0], y0), (x0, y0)], YEL, .5); past = [p_ for p_ in pts if p_[0] <= X(2025) + 1]; line(c, past, GRD, 14); (line(c, [p_ for p_ in pts if p_[0] >= X(2025) - 1], ORG, 14, 1, [26, 24]) if f > .5 else None); disc(c, *pts[-1], 20, INK); [T(c, str(yr), X(yr), y0 + 50, 38, INK, 1, anchor="c", shadow=False) for yr in (2020, 2025, 2030)]
    chip(c, "485 TWh", X(2025) - 60, Y(485) - 60, 44, GRD, K(t, S("w6") + 1.6), "c", WH); chip(c, "~950 TWh", X(2030) - 100, Y(950) - 50, 48, ORG, K(t, a + .9), "c"); big(c, "CASI EL DOBLE", 1655, 420, 50, ORG, K(t, w("w6", "doble") - .3)); big(c, "OTRO PAÍS ENTERO", 1655, 600, 42, YEL, K(t, w("w6", "entero") - .5)); nota(c, "2025–2030: proyección de la AIE (2026) · años previos aproximados")
sc3("w7", "obj", one("enchufe", chispa=at("w7", "mismo", -.3)), ov(("big", "AMONTONADO", w("w7", "amontonado"), O_, dict(hasta=w("w7", "Es"))), ("stamp", "EL MISMO ENCHUFE", w("w7", "mismo"), R_, dict(size=110))))

# ============================ 8 LA RED TIEMBLA
sc3("r1", "edif", lambda r: dict(shot="obra", fin=r(w("r1", "años")), cam=[[0, [-12, 7, 20], [0, 2.4, -3], 46], [7, [7, 6, 18], [0, 2.6, -3], 46]]), ov(("chip", "el edificio: un par de años", w("r1", "años"), G_, dict(size=60)), ("big", "LA RED: HASTA 10", w("r1", "diez"), O_, dict(y=400))))
sc3("r2", "obj", one("fila"), ov(("card", "conectarse a la red", "5 a 10 años", w("r2", "cinco"), O_, dict(x=80, y=150, w=560)), ("card", "un transformador grande", "2 a 3 años", w("r2", "transformador"), Y_, dict(x=680, y=150, w=560)), ("card", "una turbina de gas", "unos 5 años", w("r2", "turbina"), B_, dict(x=1280, y=150, w=560)), ("nota", "AIE, 2026")))
sc3("r3", "edif", one("gas", llega=at("r3", "instaló", -.5)), ov(("tag", "turb", "TURBINAS DE GAS", w("r3", "turbinas"), O_), ("chip", "Misisipi, EE.UU.", w("r3", "Misisipi"), W_c)))
@sc2("r4", "marfil")
def r4(c, t):
    for j, (q, ti, a, b_, col) in enumerate([("justicia", "LA DEMANDA", "funcionan sin permiso", "contaminan el aire", ORG), ("responde", "LA EMPRESA", "son equipos móviles", "no lo necesitan", BLUE)]):
        k = K(t, w("r4", q) - .6); x = 110 + j * 880; y = 210 + 40 * (1 - back(k)); panel(c, x, y, 820, 460, k); rr(c, x, y, 820, 110, 30, col, k); T(c, ti, x + 410, y + 78, 64, fgof(col), k, anchor="c", font=FT, shadow=False)
        for i, (s_, qq) in enumerate(((a, ["permiso", "móviles"][j]), (b_, ["aire", "necesitan"][j]))): kk = K(t, w("r4", qq) - .4); disc(c, x + 70, y + 215 + i * 120, 18, col, kk); T(c, s_, x + 115, y + 233 + i * 120, 56, INK, kk, shadow=False)
    stamp(c, "EL JUICIO SIGUE", W / 2, 770, prog(t, w("r4", "sigue") - .4, w("r4", "sigue") - .1), GRD, 90); nota(c, "NAACP contra xAI · el 30/10/2026 una jueza dejó avanzar el caso")
sc3("r5", "edif", one("nuclear", enc=at("r5", "encenderse", -.1), cam=[[0, [-15, 5, 24], [-7, 4, 0], 44], [5, [-7, 5, 22], [-4, 4.2, 0], 44], [10, [8, 6, 23], [5, 4.2, 0], 44], [16, [12, 7, 23], [6, 4.4, 0], 44]]), ov(("tag", "u2", "REACTOR 2: EL DEL ACCIDENTE", w("r5", "accidente"), R_, dict(dx=70, dy=-190, hasta=w("r5", "El"))), ("tag", "u1", "REACTOR 1: EL VECINO", w("r5", "vecino"), G_, dict(dx=-80, dy=-150, hasta=w("r5", "Para"))), ("chip", "Three Mile Island", w("r5", "Three"), W_c, dict(hasta=w("r5", "accidente"))), ("big", "PARA MICROSOFT, EN 2027", w("r5", "Microsoft"), Y_, dict(size=84, sub="es el objetivo; falta la autorización final"))))
sc3("r5b", "edif", lambda r: dict(shot="verde", noche=r(w("r5b", "tres") - .6), bat=r(w("r5b", "baterías") - .4), cam=[[0, [-14, 6, 18], [-2, 3, -2], 48], [15, [9, 7, 19], [0, 3, -3], 48]]), ov(("big", "SOL Y VIENTO", w("r5b", "viento") - .5, Y_, dict(hasta=w("r5b", "El", 0) if 0 else w("r5b", "problema"))), ("big", "3 DE LA MAÑANA", w("r5b", "tres"), INK, dict(hasta=w("r5b", "Por"))), ("tag", "bat", "BATERÍAS", w("r5b", "baterías"), G_)))
@sc2("r6", "noche")
def r6(c, t):
    X = mapa(c, 0, -78.2, 38.6, 190 + 4 * (t - S("r6")), .85); c.rectangle(0, 0, W, H); c.set_source_rgba(.04, .09, .11, .45); c.fill(); r = np.random.default_rng(8); z = w("r6", "desconectaron") - .5; f0 = w("r6", "falló") - .1; cx, cy = X(-77.45, 39.0)
    P_ = [(cx + r.normal() * 190, cy + r.normal() * 150) for _ in range(60)]; off = lambda i: t > z + (i % 30) * .05
    for i, (x, y) in enumerate(P_): line(c, [(cx - 560, cy + 260), (x, y)], YEL if not off(i) else STEEL, 3, .5 if not off(i) else .15); disc(c, x, y, 15, INK); disc(c, x, y, 11, YEL if not off(i) else RED); glow(c, x, y, 0, 50, YEL, .5) if not off(i) else None
    line(c, [(cx - 900, cy + 420), (cx - 560, cy + 260), (cx - 60, cy + 40)], ORG, 12 + 5 * math.sin(t * 40) * (f0 < t < f0 + 1.2), 1 if t < f0 or int(t * 12) % 2 else .3); (stamp(c, "FALLA", cx - 560, cy + 120, prog(t, f0, f0 + .3), RED, 80) if t < z else None); chip(c, "norte de Virginia · 22 de julio de 2026", 110, 200, 46, WH, K(t, S("r6") + .4), "l")
    cnt(c, t, 520, 380, 130, 3800, w("r6", "3.800"), 1, ORG, suf=" MW", lab="se desconectan casi a la vez"); nota(c, "PJM / Data Center Knowledge · puntos esquemáticos")
sc3("r7", "obj", one("soga", suelta=at("r7", "golpe", -.15)), ov(("tag", "dc", "CENTROS DE DATOS", S("r7") + .4, O_, dict(hasta=w("r7", "golpe"))), ("tag", "red", "LA RED", S("r7") + .8, G_, dict(dx=-80, hasta=w("r7", "golpe"))), ("cnt", 9, w("r7", "nueve"), Y_, dict(suf=" minutos", lab="para estabilizarla", hasta=w("r7", "No"))), ("chip", "no hubo apagón", w("r7", "apagón"), G_, dict(size=64, x=620)), ("chip", "cambian las reglas", w("r7", "reglas"), O_, dict(size=64, x=1330))))
sc3("r8", "obj", one("factura", pasa=at("r8", "paga", -1)), ov(("big", "¿QUIÉN LA PAGA?", w("r8", "paga") - .3, R_, dict(size=130))))

# ============================ 9 VECINO
sc3("v1", "edif", one("vecino"), ov(("chip", "a 3 cuadras", w("v1", "tres"), O_, dict(size=64, hasta=w("v1", "Qué"))), ("big", "¿QUÉ FIRMÁS?", w("v1", "firmás"), Y_, dict(size=140))))
sc3("v2", "edif", one("obra"), ov(("chip", "impuestos · inversión · trabajo", w("v2", "impuestos"), W_c, dict(size=56, hasta=w("v2", "Durante"))), ("cnt", 1500, w("v2", "quinientas"), Y_, dict(suf=" personas", lab="en el pico de la obra", hasta=w("v2", "Y", 0))), ("big", "HASTA 1/3 DE LOS INGRESOS", w("v2", "tercio"), G_, dict(size=84, sub="de algunos gobiernos locales de Virginia")), ("nota", "JLARC, Virginia, 2024")))
sc3("v3", "edif", one("obra", fin=at("v3", "después", -.2), cam=[[0, [10, 8, 20], [0, 2.2, -2], 46], [9, [-6, 5, 17], [0, 2.2, -2], 46]]), ov(("cnt", 50, w("v3", "cincuenta"), O_, dict(suf=" empleos fijos", lab="un edificio típico", v0=1500, hasta=w("v3", "queda"))), ("chip", "ruido", w("v3", "ruido"), R_, dict(x=560, size=70)), ("chip", "agua", w("v3", "agua"), B_, dict(x=960, size=70)), ("chip", "luz", w("v3", "luz"), Y_, dict(x=1360, size=70))))
sc3("v4", "obj", one("factura", s="FACTURA"), ov(("cnt", 29400, w("v4", "29.000"), R_, dict(pre="US$ ", suf=" millones", lab="sumados a los costos, según el auditor del mercado", size=96, hasta=w("v4", "Maryland") - .3)), ("big", "+10 a 20 US$ por mes", w("v4", "diez"), O_, dict(size=100, sub="Maryland, desde 2029, según su defensoría")), ("nota", "red PJM, 4 subastas")))
sc3("v5", "obj", one("factura", s="FACTURA", pasa=at("v5", "ayuda"), cam=[[0, [3.4, 3.2, 8.8], [0, 2.2, 0], 46], [12, [-4, 3.4, 9], [0, 2.2, 0], 46]]), ov(("tag", "dc", "TAMBIÉN PAGA", w("v5", "pagar"), G_, dict(dx=-60, hasta=w("v5", "Georgia"))), ("big", "−8,50 US$ por mes", w("v5", "aliviar"), G_, dict(size=100, sub="Georgia, 2029–2031, según el acuerdo", hasta=w("v5", "Depende"))), ("stamp", "DEPENDE DEL CONTRATO", w("v5", "contrato") - .4, O_, dict(size=96))))
@sc2("v6", "marfil")
def v6(c, t):
    a0 = S("v6") + .2; a = w("v6", "41") - .4; z = w("v6", "cuarenta") - .7 if 0 else V.w(ID["v6"], "cuarenta", 0) - .9; T(c, "3 DE NOVIEMBRE DE 2026", 110, 175, 56, GRD, K(t, S("v6")), font=FT, shadow=False)
    for i in range(41):
        x, y = 150 + (i % 14) * 120, 300 + (i // 14) * 190; k = B(t, a0 + i * .085, .3)
        if k <= .01: continue
        m = B(t, z + i * .018, .25); no = i == 40; c.save(); c.translate(x, y); c.scale(k, k); rr(c, -46, -20, 92, 84, 12, GRA); rr(c, -54, -34, 108, 24, 10, INK); rr(c, -28, -27, 56, 8, 4, WH); pp = -62 + 26 * ease(prog(t, a0 + i * .085 + .3, a0 + i * .085 + .8)); c.restore()
        if m > .01: c.save(); c.translate(x, y + 24); c.scale(m, m); disc(c, 0, 0, 33, ORG if not no else BLUE); line(c, [(-14, 0), (-4, 12), (16, -12)], WH, 9); c.restore()
    cnt(c, t, 1560, 215, 80, 41, a + .4, 1, GRA, suf=" votaciones"); big(c, "EN 40 GANÓ LIMITARLOS", W / 2, 560, 120, ORG, K(t, V.w(ID["v6"], "cuarenta", 0) - .1)); nota(c, "resultados no oficiales · Ballotpedia")
sc3("v7", "esp", lambda r: dict(shot="globo", lon=-98, giro=.0, pins=dict(vir=PN["vir"] + [.1, 0xff5a1f], tex=PN["tex"] + [.2, 0xff5a1f], ore=PN["ore"] + [.3, 0xff5a1f]), cam=[[0, [0, 14, 27], [0, 3, 0], 40], [r(w("v7", "mapa")), [0, 12, 26], [0, 2, 0], 40], [r(w("v7", "dónde")) + .4, [9, -7, 24], [2, -2, 0], 40]]), ov(("big", "¿DÓNDE?", w("v7", "dónde") - .2, Y_, dict(size=170))))

# ============================ 10 AMÉRICA LATINA
LP = dict(br=[-46.6, -23.5], cl=[-70.7, -33.4], mx=[-100.4, 20.6], ar=[-58.4, -34.6], co=[-74.1, 4.7], uy=[-55.9, -33.6], ce=[-38.9, -3.7])
sc3("l1", "esp", lambda r: dict(shot="globo", lon=-72, giro=0, ps=1.3, pins={k: v + [r(w("l1", "quinientos")) - .4 + i * .1, 0xffc21a] for i, (k, v) in enumerate(LP.items())}, cam=[[0, [0, 2, 30], [0, 0, 0], 40], [9, [1, -2, 23], [.5, -.6, 0], 40]]), ov(("cnt", 500, w("l1", "quinientos"), Y_, dict(pre="+", suf=" centros de datos", size=110, hasta=w("l1", "pero"))), ("card", "toda América Latina", "1.450 MW", w("l1", "tercio"), G_, dict(x=80, y=180)), ("card", "solo el norte de Virginia", "4.900 MW", w("l1", "Virginia"), O_, dict(x=80, y=400)), ("nota", "potencia instalada · El Tiempo, 2026")))
@sc2("l1b", "marfil")
def l1b(c, t):
    X = mapa(c, 0, -62, -14, 11.6, 1, (0, 0, 1060, H)); g = cairo.LinearGradient(860, 0, 1060, 0); g.add_color_stop_rgba(0, *CREAM, 0); g.add_color_stop_rgba(1, *h(0xfaf2e0), 1); c.set_source(g); c.rectangle(860, 0, 210, H); c.fill()
    big(c, "¿QUIÉN VA PRIMERO?", 1450, 500, 74, YEL, K(t, S("l1b")) * OUT(t, w("l1b", "Brasil") - .5))
    for j, (n, v, lo, la, q, col, d) in enumerate([("Brasil", 37.3, -50, -14, "Brasil", TEAL, 0), ("Chile", 11.6, -71, -33, "Chile", ORG, 0), ("México", 11.6, -101, 21, "México", BLUE, 0), ("Argentina", 8.2, -64, -36, "Argentina", YEL, 0), ("Colombia", 7.1, -74, 4, "Colombia", VIO, 0)]):
        t0 = w("l1b", q) - .2; k = B(t, t0, .5)
        if k < .01: continue
        x, y = X(lo, la); x = max(90, x); R = 22 * math.sqrt(v); disc(c, x, y, R * k + 6, WH, .95); disc(c, x, y, R * k, col, .92); T(c, f"{num(v, 1)}", x, y + 14, 40, fgof(col), min(1, k), anchor="c", font=FT, shadow=False); bar(c, 1130, 215 + j * 140, 640, 70, v / 37.3 * eout(prog(t, t0, t0 + .6)) * .98, col, n, f"{num(v, 1)} %", K(t, t0), 40, 46)
    T(c, "de los centros de la región · El Tiempo, 2026", 1770, 905, 26, GRA, 1, anchor="r", shadow=False)
sc3("l2", "edif", one("cerrillos", plano=1, agua=99, aire=99, cam=[[0, [13, 5, 19], [0, 2.6, 0], 46], [8, [-8, 5, 17], [0, 2.6, 0], 46]]), ov(("chip", "CANELONES, URUGUAY", w("l2", "Uruguay"), B_, dict(size=60)), ("cnt", 850, w("l2", "850"), Y_, dict(pre="US$ ", suf=" millones", lab="encendido el 17 de diciembre de 2026", y=400, size=110))))
sc3("l3", "edif", one("cerrillos", plano=1, agua=99, aire=at("l3", "aire", -.8)), ov(("big", "DISCUTIR SIRVE", w("l3", "discutir"), Y_, dict(hasta=w("l3", "achicó"))), ("chip", "se achicó", w("l3", "achicó"), O_, dict(size=64, x=620)), ("tag", "aire", "SE ENFRÍA CON AIRE", w("l3", "aire"), G_, dict(dy=-190)), ("nota", "y ~48.000 litros de agua por día, de la red · Infobae")))
sc3("l4", "edif", lambda r: dict(shot="cerrillos", agua=r(w("l4", "plan") - .2), aire=r(w("l4", "volvió") - .2), cam=[[0, [-13, 6, 20], [-1, 2.8, 0], 46], [16, [9, 7, 20], [0, 2.8, 0], 46]]), ov(("chip", "CERRILLOS, CHILE", w("l4", "Chile"), R_, dict(size=56, hasta=w("l4", "169") - .5)), ("cnt", 169, w("l4", "169"), B_, dict(suf=" litros por segundo", lab="el plan original", size=100, hasta=w("l4", "ganaron") - .5)), ("stamp", "GANARON", w("l4", "ganaron"), G_, dict(size=120, hasta=w("l4", "volvió") - .2)), ("chip", "con aire", w("l4", "aire"), G_, dict(size=60, x=460)), ("chip", "sin estudio de impacto", w("l4", "estudio"), O_, dict(size=60, x=1180)), ("tag", "gente", "EN CONTRA", w("l4", "contra") - .2, R_, dict(dy=-160))))
sc3("l5", "obj", lambda r: dict(shot="acuifero", t=[r(w("l5", "acuífero")) - .6, r(w("l5", "acuífero")) - .3, r(w("l5", "centros")) - .2], baja=r(w("l5", "entra") - 1)), ov(("chip", "QUERÉTARO, MÉXICO", w("l5", "Querétaro"), G_, dict(size=56, hasta=w("l5", "acuífero"))), ("tag", "agua", "ACUÍFERO", w("l5", "acuífero"), B_, dict(dy=-60, hasta=w("l5", "Ojo"))), ("tag", "campo", "CAMPO", w("l5", "todos") - .3, G_, dict(hasta=w("l5", "primero") - .5)), ("tag", "casas", "CASAS", w("l5", "todos"), Y_, dict(hasta=w("l5", "primero") - .5)), ("tag", "dc", "CENTROS", w("l5", "todos") + .3, O_, dict(hasta=w("l5", "primero") - .5)), ("big", "¿QUIÉN VA PRIMERO?", w("l5", "primero") - .2, Y_, dict(size=96, y=200)), ("nota", "GeoComunes / Conagua, 2026")))
sc3("l6", "edif", one("verde", costa=1), ov(("chip", "CEARÁ, BRASIL", w("l6", "Brasil"), G_, dict(size=56, hasta=w("l6", "noviembre") - .4)), ("tag", "dc", "TIKTOK: HASTA 300 MW", w("l6", "TikTok"), Y_, dict(dx=-60, hasta=w("l6", "noviembre") - .4)), ("big", "ORDEN DE CONSULTAR", w("l6", "consultar"), O_, dict(size=100, sub="a los pueblos indígenas de la zona"))))
sc3("l7", "obj", one("patagonia"), ov(("chip", "NEUQUÉN, ARGENTINA", w("l7", "Argentina"), B_, dict(size=56, hasta=w("l7", "25.000") - .5)), ("cnt", 25000, w("l7", "25.000"), Y_, dict(pre="hasta US$ ", suf=" millones", size=88, hasta=w("l7", "Cómo"))), ("chip", "carta de intención: sí", w("l7", "intención"), G_, dict(size=54, x=420)), ("chip", "contrato: no", w("l7", "contrato"), R_, dict(size=54, x=1050)), ("chip", "obra: no", w("l7", "obra"), R_, dict(size=54, x=1480)), ("nota", "BAE Negocios, oct.–dic. 2026")))
sc3("l8", "esp", lambda r: dict(shot="globo", lon=-66, giro=.02, ps=1.2, pins={k: v + [-5, 0x12b886] for k, v in LP.items()}, cam=[[0, [1, -1, 26], [0, -1, 0], 40], [12, [-2, 0, 31], [0, 0, 0], 40]]), ov(("chip", "energía limpia", w("l8", "limpia"), Y_, dict(x=420, size=60)), ("chip", "espacio", w("l8", "espacio"), G_, dict(x=960, size=60)), ("chip", "cables", w("l8", "cables"), B_, dict(x=1460, size=60)), ("big", "¿A CAMBIO DE QUÉ?", w("l8", "cambio"), O_, dict(y=420, hasta=w("l8", "Porque")))))

# ============================ 11 BOLSILLO
sc3("m1", "obj", one("pelea"), ov(("tag", "tel", "TU TELÉFONO", w("m1", "teléfono"), B_, dict(dx=-60, hasta=w("m1", "pieza"))), ("tag", "rack", "LA IA", w("m1", "IA"), O_, dict(dx=70, hasta=w("m1", "pieza"))), ("big", "LA MISMA PIEZA", w("m1", "misma"), Y_)))
sc3("m2", "obj", one("pelea", gana=at("m2", "compran", -.2), cam=[[0, [1, 2.4, 5], [0, 1.6, 0], 42], [8, [4, 3, 8.6], [.6, 1.7, 0], 44]]), ov(("tag", "mem", "MEMORIA", w("m2", "memoria"), G_, dict(dy=-200, size=56, hasta=w("m2", "compran"))), ("big", "COMPRAN POR ADELANTADO", w("m2", "adelantado") - .3, O_, dict(size=84))))
@sc2("m3", "menta")
def m3(c, t):
    a = w("m3", "quince") - .5; big(c, "4.000 MODELOS", W / 2, 260, 110, YEL, K(t, w("m3", "cuatro") - .2) * OUT(t, a - .1))
    for j in range(5):
        k = B(t, S("m3") + .2 + j * .12, .4)
        if k > .01: x = 290 + j * 330; hh = 430; c.save(); c.translate(x, 560); c.scale(k, k); c.rotate(.04 * math.sin(t * 2 + j)); rr(c, -108, -hh / 2 + 10, 232, hh, 36, INK, .2); rr(c, -116, -hh / 2, 232, hh, 36, GRA); rr(c, -102, -hh / 2 + 16, 204, hh - 32, 24, [ICE, YEL, MINT, PINK, CREAM][j]); up = eout(prog(t, a + j * .12, a + j * .12 + .5)); rr(c, -92, -30, 184, 84, 18, WH); T(c, f"{int(200 + 30 * up)}", 0, 30, 62, RED if up > .5 else INK, 1, anchor="c", font=FT, shadow=False); (arrow(c, 0, 140, 0, 90, RED, 14) if up > .5 else None); c.restore()
    big(c, "+15 %", W / 2, 260, 190, RED, K(t, a + .3)); chip(c, "sin cámara nueva · sin pantalla nueva", W / 2, 850, 50, WH, K(t, w("m3", "cámara") - .2), "c"); T(c, "Counterpoint, dic. 2026 · precio de ejemplo", 1810, 915, 25, GRA, 1, anchor="r", shadow=False)
sc3("m4", "obj", one("billetes"), ov(("chip", "5 empresas", w("m4", "Cinco"), W_c, dict(size=64, hasta=w("m4", "800.000") - .6)), ("cnt", 800000, w("m4", "800.000"), G_, dict(pre="US$ ", suf=" millones", lab="en 2026 (estimado)", size=110, d=1.4, hasta=w("m4", "Son") + .1)), ("big", "+2.000 MILLONES POR DÍA", w("m4", "dos"), Y_, dict(size=92)), ("nota", "Amazon, Alphabet, Meta, Microsoft y SpaceX · Business Insider, 30/10/2026")))
sc3("m5", "obj", one("vias", tren=at("m5", "trenes", -2)), ov(("big", "¿BURBUJA?", w("m5", "burbuja"), O_, dict(size=150, hasta=w("m5", "Unos"))), ("chip", "primero las vías", w("m5", "vías"), G_, dict(size=60, x=520, hasta=w("m5", "Otros"))), ("chip", "después los trenes", w("m5", "trenes"), Y_, dict(size=60, x=1380, hasta=w("m5", "Otros"))), ("big", "¿Y QUIÉN PAGA LA CUENTA?", w("m5", "cuenta") - .5, R_, dict(size=90))))
sc3("m6", "edif", one("fuera", cam=[[0, [-12, 5, 24], [0, 3, 0], 46], [3.6, [-6, 3, 18], [0, 5, 0], 46], [6, [-3, 1.6, 16], [0, 22, -8], 50]]), ov(("chip", "tierra", w("m6", "tierra"), O_, dict(x=520, size=70, hasta=w("m6", "lugar"))), ("chip", "energía", w("m6", "energía"), Y_, dict(x=960, size=70, hasta=w("m6", "lugar"))), ("chip", "permisos", w("m6", "permisos"), R_, dict(x=1420, size=70, hasta=w("m6", "lugar"))), ("big", "¿Y SI…?", w("m6", "arriba"), Y_, dict(size=150, y=420))))

# ============================ 12 ESPACIO
sc3("s1", "esp", lambda r: dict(shot="globo", lon=-75, sats=8, ts=.4, hero=r(w("s1", "espacio") - .6), cam=[[0, [-3, 3, 30], [1, 1, 0], 42], [6, [3, 4, 25], [1.5, 2, 4], 42]]), ov(("tag", "hero", "SERVIDORES", w("s1", "espacio"), Y_, dict(hasta=w("s1", "Pero"))), ("big", "YA EMPEZÓ", w("s1", "empezó"), G_)))
sc3("s2", "esp", lambda r: dict(shot="globo", lon=-40, sats=22, ts=.2, hero=r(w("s2", "octubre") - .3), sun=[.9, .3, .4], cam=[[0, [4, 6, 30], [0, 1, 0], 42], [10, [-2, 3, 25], [1, 2, 4], 42]]), ov(("chip", "sol casi siempre", w("s2", "sol"), Y_, dict(x=430, size=54, hasta=w("s2", "octubre") - .3)), ("chip", "sin vecinos", w("s2", "vecinos"), G_, dict(x=930, size=54, hasta=w("s2", "octubre") - .3)), ("chip", "sin facturas", w("s2", "facturas"), O_, dict(x=1380, size=54, hasta=w("s2", "octubre") - .3)), ("tag", "hero", "PROTOTIPO DE GOOGLE", w("s2", "Google"), Y_, dict(hasta=w("s2", "China") - .1)), ("big", "CHINA: UNOS 20", w("s2", "veintena") - .3, R_), ("nota", "ninguno es un centro de datos completo · satnetfacts, 6/12/2026")))
sc3("s3", "esp", lambda r: dict(shot="globo", lon=-60, enjambre=r(w("s3", "millón") - .6), ed=3.2), ov(("big", "1.000.000", w("s3", "millón"), Y_, dict(size=190, hasta=w("s3", "Hoy"))), ("cnt", 17000, w("s3", "17.000"), G_, dict(suf=" hoy", size=110, lab="sumando todos los países", hasta=w("s3", "astrónomos"))), ("chip", "los astrónomos: preocupados", w("s3", "oscuro") - .3, O_, dict(size=60))))
@sc2("s3b", "noche")
def s3b(c, t):
    a = w("s3b", "cincuenta") - .5; n = int(51 * clamp((t - a) / 1.2)); 
    if t < w("s3b", "permiso") - .3:
        for i in range(60 if 0 else 51):
            x, y = 560 + (i % 13) * 98, 250 + (i // 13) * 150; on = i < n
            if i < n: disc(c, x, y, 40, YEL); T(c, "17k", x, y + 11, 30, INK, 1, anchor="c", font=FT, shadow=False)
        disc(c, 280, 470, 130, TEAL, K(t, S("s3b"))); T(c, "hoy", 280, 440, 54, WH, K(t, S("s3b")), anchor="c", font=FT, shadow=False); T(c, "17.000", 280, 510, 70, WH, K(t, S("s3b")), anchor="c", font=FT, shadow=False); big(c, "MÁS DE 50 VECES", 1150, 850, 90, YEL, K(t, a + .6))
    else:
        k = B(t, w("s3b", "permiso") - .3, .4); c.save(); c.translate(W / 2 - 60, 490); c.rotate(-.03); c.scale(k, k); rr(c, -480, -290, 960, 580, 30, CREAM); T(c, "PERMISO", 0, -150, 120, INK, 1, anchor="c", font=FT, shadow=False); [rr(c, -380, -80 + i * 60, 760 - i * 130, 20, 10, STEEL) for i in range(3)]; T(c, "hasta 1.000.000 de satélites", 0, 150, 50, GRD, 1, anchor="c", shadow=False); c.restore(); stamp(c, "NO ES UNA FÁBRICA", 1150, 560, prog(t, w("s3b", "fábrica") - .3, w("s3b", "fábrica")), RED, 90); chip(c, "primeros lanzamientos: 2027 (objetivo)", W / 2, 840, 56, YEL, K(t, w("s3b", "primeros") - .2), "c")
sc3("s4", "esp", lambda r: dict(shot="radiador", abre=99, cam=[[0, [-9, 7, 17], [0, 4, 0], 46], [10, [7, 9, 17], [0, 4, 0], 46]]), ov(("big", "¿EL ESPACIO ENFRÍA?", w("s4", "enfría"), B_, dict(size=100, hasta=w("s4", "revés") - .4)), ("stamp", "AL REVÉS", w("s4", "revés"), R_, dict(size=150, hasta=w("s4", "Sin"))), ("chip", "sin aire", w("s4", "aire"), W_c, dict(size=64, x=640)), ("chip", "sin agua", w("s4", "agua"), B_, dict(size=64, x=1260)), ("big", "NADIE SE LLEVA EL CALOR", w("s4", "lleve"), O_, dict(size=84, y=400))))
sc3("s5", "obj", one("termo"), ov(("tag", "cafe", "CAFÉ", w("s5", "café"), O_, dict(dx=-170, hasta=w("s5", "Ahí"))), ("tag", "vacio", "VACÍO", w("s5", "vacío"), B_, dict(dx=150, hasta=w("s5", "Ahí"))), ("big", "VOS SOS EL CAFÉ", w("s5", "café", 1), Y_)))
sc3("s6", "esp", lambda r: dict(shot="radiador", abre=r(w("s6", "brillar") - .4), cancha=r(w("s6", "ocupan") - .2), rack=r(w("s6", "enfriar") - .2), cam=[[0, [-13, 12, 24], [0, 3, 0], 48], [7, [2, 15, 27], [0, 1.6, 0], 50], [15, [13, 12, 25], [0, 1, 0], 50]]), ov(("tag", "rad", "RADIADORES", w("s6", "paneles"), Y_, dict(dx=-90, hasta=w("s6", "ocupan"))), ("tag", "cancha", "CANCHA DE BÁSQUET", w("s6", "básquet"), O_, dict(dx=-40, dy=-130, hasta=w("s6", "alcanzarían"))), ("tag", "rack", "1 ARMARIO: ~120 kW", w("s6", "uno"), R_, dict(dy=-150)), ("card", "todos esos radiadores", "70 kW", w("s6", "alcanzarían"), B_, dict(x=80, y=170)), ("nota", "Estación Espacial: 6 paneles, ~475 m² · NASA · tamaños aproximados")))
sc3("s7", "esp", lambda r: dict(shot="globo", lon=-70, sats=26, ts=-9, hero=-9, cam=[[0, [2, 3, 25], [1.5, 2, 3], 42], [10, [0, 1, 33], [0, 0, 0], 42]]), ov(("big", "EXPERIMENTOS", w("s7", "experimentos"), Y_, dict(hasta=w("s7", "Hay"))), ("stamp", "TODAVÍA NO EXISTE", w("s7", "existe") - .4, R_, dict(size=110, hasta=w("s7", "Mientras") + .1))))

# ============================ 13 BUENAS NOTICIAS
@sc2("t1", "menta")
def t1(c, t):
    z = 1 - .55 * ease(prog(t, w("t1", "gasta") - .4, w("t1", "menos") + .4)); preg(c, 620, 500, 420 * (.7 + .3 * K(t, S("t1"))), t); rr(c, 1100, 250, 560, 420, 40, WH); rr(c, 1660, 400, 40, 120, 12, WH); rr(c, 1126, 276, 508 * z, 368, 26, ORG if z > .7 else TEAL); T(c, f"{int(z * 100)} %" if z < .99 else "100 %", 1380, 500, 110, INK, 1, anchor="c", font=FT, shadow=False) if 0 else None; big(c, "CADA VEZ GASTA MENOS", W / 2, 230, 90, TEAL, K(t, w("t1", "menos") - .5))
@sc2("t2", "marfil")
def t2(c, t):
    T(c, "Energía por pregunta (promedio)", 110, 190, 60, INK, K(t, S("t2")), font=FT, shadow=False); a = S("t2") + .5; b = w("t2", "bajó"); f = eout(prog(t, a, a + .7)); g = eout(prog(t, b, b + .8))
    for j, (n, v, col, q) in enumerate([("marzo", 3.95, ORG, f), ("julio", 2.90, TEAL, g)]): hh = 130 * v * q; x = 330 + j * 430; rr(c, x, 820 - hh, 300, max(4, hh), 24, col, min(1, q * 2)); T(c, f"{num(v, 2)} Wh", x + 150, 800 - hh, 62, INK, q, anchor="c", font=FT, shadow=False); T(c, n, x + 150, 872, 46, INK, q, anchor="c", shadow=False)
    big(c, "−27 %", 1450, 440, 200, TEAL, K(t, w("t2", "veintisiete") - .2), "en 4 meses"); chip(c, "mejores programas", 1450, 680, 52, YEL, K(t, w("t2", "programas") - .2), "c"); chip(c, "mejores chips", 1450, 790, 52, BLUE, K(t, w("t2", "chips") - .2), "c"); T(c, "OpenAI, 2026 (sin auditar)", 1810, 915, 25, GRA, 1, anchor="r", shadow=False)
@sc2("t3", "marfil")
def t3(c, t):
    a = w("t3", "diez") - .6
    for j, (s_, q) in enumerate([("la lámpara", "lámpara"), ("el auto", "auto")]):
        k = K(t, w("t3", q) - .3) * OUT(t, a - .5)
        if k > 0:
            x = 560 + j * 800; panel(c, x - 260, 280, 520, 520, k, 50)
            if j == 0: glow(c, x, 470, 0, 220, YEL, .8 * k); disc(c, x, 470, 110, YEL, k); rr(c, x - 48, 570, 96, 74, 14, STEEL, k); [line(c, [(x - 46, 590 + i * 20), (x + 46, 590 + i * 20)], GRA, 6, k) for i in range(3)]
            else: rr(c, x - 190, 470, 380, 120, 40, RED, k); rr(c, x - 110, 390, 220, 110, 40, RED, k); rr(c, x - 90, 408, 180, 70, 22, ICE, k); [(disc(c, x + q_ * 110, 596, 46, INK, k), disc(c, x + q_ * 110, 596, 20, STEEL, k)) for q_ in (-1, 1)]
            T(c, s_, x, 750, 56, INK, k, anchor="c", font=FT, shadow=False)
    big(c, "MÁS BARATO = SE USA MÁS", W / 2, 210, 86, YEL, K(t, w("t3", "Cuando")) * OUT(t, a - .4)); big(c, "¿SE ARREGLA SOLO?", W / 2, 480, 120, TEAL, K(t, S("t3")) * OUT(t, w("t3", "Cuando") - .2))
    if t > a - .2:
        for i in range(10): preg(c, 250 + (i % 5) * 350, 400 + (i // 5) * 270, 190 * B(t, a + i * .09, .35) + .5, t + i, [YEL, ORG, TEAL, BLUE, PINK][i % 5])
        big(c, "× 10", W / 2, 230, 150, RED, K(t, w("t3", "diez") - .1))
sc3("t4", "edif", one("finlandia", llega=at("t4", "casas", -.4), cam=[[0, [-17, 6, 17], [-6, 1.6, -2], 46], [13, [7, 6, 17], [3, 1.8, -1], 46]]), ov(("chip", "ESPOO, FINLANDIA", w("t4", "Finlandia"), B_, dict(size=56, hasta=w("t4", "calor", 1) if 0 else w("t4", "casas"))), ("tag", "tubo", "AGUA CALIENTE", w("t4", "llevar"), O_, dict(hasta=w("t4", "Cubriría"))), ("cnt", 40, w("t4", "40"), Y_, dict(suf=" %", lab="de la calefacción de 250.000 usuarios", size=140)), ("nota", "el calor llegaría desde 2027, cuando abran los edificios · Fortum / DCD, 2026")))
sc3("t5", "red", one("tortilla", vuelta=1, cam=[[0, [-5, 4, 8], [-1.2, 1.2, 0], 44], [4, [-3, 3.6, 8], [-.8, 1.3, 0], 44]]), ov(("chip", "una pregunta tonta en Lima", w("t5", "Lima") - .5, Y_, dict(size=60))))
sc3(("t5", "Finlandia", -.5), "obj", one("ducha"), ov(("tag", "ab", "ABUELA, EN FINLANDIA", w("t5", "abuela"), PINK, dict(hasta=w("t5", "Bueno"))), ("stamp", "BUENO, CASI", w("t5", "casi") - .2, O_, dict(size=110))), cut="whip")
@sc2("t6", "agua")
def t6(c, t):
    a = w("t6", "mil") - .4; n = int(1000 * clamp((t - a) / 1.1)) if t > a else 0; k = K(t, S("t6")); big(c, "¿CUÁNTO GASTA UN PRONÓSTICO?", W / 2, 460, 84, YEL, k * OUT(t, a - .3)); sol(c, W / 2 - 160, 700, 80 * (OUT(t, a - .3) + .01), t, OUT(t, a - .3)); [disc(c, W / 2 + 60 + q * 85, 720 - 30 * (q == 1), 78, WH, OUT(t, a - .3)) for q in range(3)]; T(c, "Método tradicional", 110, 210, 50, INK, K(t, a), font=FT, shadow=False)
    for i in range(n): x, y = 112 + (i % 50) * 22.6, 250 + (i // 50) * 30; c.rectangle(x, y, 17, 22)
    c.set_source_rgb(*ORG); c.fill(); T(c, "Modelo con IA", 1390, 210, 50, INK, K(t, a), font=FT, shadow=False); rr(c, 1390, 250, 17, 22, 3, GRD, K(t, a)); line(c, [(1500, 400), (1425, 290)], GRD, 8, K(t, a)); big(c, "1.000 VECES MENOS", 1480, 520, 62, TEAL, K(t, a + .7), "energía por pronóstico")
    disc(c, 1300, 760, 60, YEL, k) if 0 else None; nota(c, "Centro Europeo de pronóstico (ECMWF), modelo AIFS", K(t, a))
sc3(("t6", "No"), "obj", one("gato"), ov(("tag", "gato", "GATO ASTRONAUTA", w("t6", "gatos") - .3, Y_)), cut="circle")
@sc2("t6b", "marfil")
def t6b(c, t):
    a = w("t6b", "públicos") - .5; big(c, "¿Y VOS?", W / 2, 440, 170, YEL, K(t, S("t6b")) * OUT(t, a - .35, .25)); preg(c, W / 2, 680, 200 * OUT(t, a - .35, .25) + .5, t)
    if t > a - .3:
        panel(c, 420, 170, 1080, 680, K(t, a - .3), 40); rr(c, 420, 170, 1080, 120, 40, GRD, K(t, a - .3)); T(c, "DATOS PÚBLICOS", W / 2, 255, 80, WH, K(t, a - .3), anchor="c", font=FT, shadow=False)
        for j, (s_, q, col) in enumerate([("¿cuánta agua?", "agua", BLUE), ("¿cuánta luz?", "luz", YEL), ("¿de dónde sale?", "dónde", ORG)]): k = K(t, w("t6b", q) - .3); y = 400 + j * 145; rr(c, 480, y - 58, 92, 92, 18, WH, k, INK, 7); (line(c, [(500, y - 14), (522, y + 10), (560, y - 40)], col if col != YEL else GRD, 14, k) if t < w("t6b", "Hoy") else T(c, "?", 526, y + 18, 80, RED, k, anchor="c", font=FT, shadow=False)); T(c, s_, 620, y + 12, 74, INK, k, shadow=False)
        stamp(c, "NI SE PUBLICAN", W / 2, 560, prog(t, w("t6b", "publican") - .3, w("t6b", "publican")), RED, 130)
sc3("t7", "rack", one("frente", cam=[[0, [-2.6, 1.6, 6.8], [.4, 1.7, 0], 44], [5, [3, 1.8, 6], [1.2, 1.3, 1], 44]]), ov(("big", "¡RESPUESTA LISTA!", w("t7", "respuesta"), G_, dict(size=120, hasta=w("t7", "Es"))), ("big", "A CASA", w("t7", "volver") - .2, Y_, dict(size=150))))

# ============================ 14 VUELTA
sc3("z0", "rack", one("chip", entra=99, cam=[[0, [-3, 3.4, 5], [0, .3, 0], 42], [2, [2, 3, 5], [0, .4, 0], 42]]), ov(("big", "CHIP", w("z0", "Chip"), G_)))
sc3(("z0", "Armario"), "rack", one("frente"), ov(("big", "ARMARIO", w("z0", "Armario"), G_)), cut="whip")
sc3(("z0", "Cable"), "viaje", one("fibra"), ov(("big", "CABLE", w("z0", "Cable"), G_)), cut="whip")
sc3(("z0", "Océano"), "viaje", one("mar"), ov(("big", "OCÉANO", w("z0", "Océano"), G_)), cut="whip")
sc3(("z0", "Antena"), "viaje", one("antena", sale=-3), ov(("big", "ANTENA", w("z0", "Antena"), G_)), cut="whip")
sc3(("z0", "Y"), "viaje", lambda r: dict(shot="mano", sale=.2, resp=1, cam=[[0, [-2.6, 3.2, 7.4], [.6, 2.35, 0], 42], [8, [2.2, 2.6, 6.6], [.7, 2.2, .4], 42]]), ov(("stamp", "TODO ESO, PARA ESTO", w("z0", "Todo") + .5, O_, dict(size=90, y=220))), cut="zoom")
@sc2("z1", "menta")
def z1(c, t):
    a = w("z1", "ocho") - .6; v = KWS * V.total / 2400; f = clamp((t - a) / 1.4); n = int(260 * f); kk = K(t, S("z1") + .3) * OUT(t, a - .2); big(c, num(KWS * t) + " kWh", W / 2, 520, 150, TEAL, kk, "desde que le diste play") if kk > 0 else None
    for i in range(n): casita(c, 105 + (i % 26) * 68, 400 + (i // 26) * 52, 42, [RED, TEAL, BLUE, VIO, ORG, GRD][(i * 5) % 6])
    if f > 0: big(c, f"{num(round(v * min(1, f) / 100) * 100)} CASAS", 640, 270, 140, YEL, K(t, a), "durante un año entero")
    T(c, "casa de 200 kWh por mes · consumo mundial 2025, AIE · cuenta de GeoQuark", 60, 945, 25, GRA, K(t, a), shadow=False)
sc3("z2", "edif", one("termica", calor=-3, cam=[[0, [-14, 7, 20], [-1, 3, 0], 44], [6, [0, 8, 19], [0, 3.4, 0], 44]]), ov(("big", "1 · LA NUBE ES UN EDIFICIO", w("z2", "Uno"), Y_, dict(size=90)), ("chip", "pesa", w("z2", "Pesa"), W_c, dict(x=560, y=380, size=60)), ("chip", "hace ruido", w("z2", "ruido"), B_, dict(x=930, y=380, size=60)), ("chip", "se calienta", w("z2", "calienta"), O_, dict(x=1360, y=380, size=60))))
sc3(("z2", "Dos"), "obj", one("micro", sale=.1), ov(("big", "2 · POQUITO × MUCHÍSIMOS", w("z2", "Dos"), G_, dict(size=90)), ("chip", "y el impacto lo siente el vecino", w("z2", "vecino") - .6, O_, dict(y=380, size=60))), cut="up")
sc3("z3", "edif", one("verde", noche=99, cam=[[0, [12, 8, 20], [0, 3, -3], 48], [11, [-10, 6, 18], [-1, 3, -2], 48]]), ov(("big", "3 · TODAVÍA SE PUEDE ELEGIR", w("z3", "elegir") - .3, Y_, dict(size=88)), ("chip", "dónde", w("z3", "Dónde"), W_c, dict(x=330, y=380, size=54)), ("chip", "con qué agua", w("z3", "agua"), B_, dict(x=700, y=380, size=54)), ("chip", "qué energía", w("z3", "energía"), G_, dict(x=1140, y=380, size=54)), ("chip", "quién paga", w("z3", "paga"), O_, dict(x=1560, y=380, size=54))))
def zz(c, t, A):
    for j, (s_, q, col) in enumerate([("SÍ", "sí", TEAL), ("NO", "no", RED), ("SÍ, PERO…", "pero", YEL)]):
        big(c, s_, [420, 900, 1440][j], 330, 130, col, K(t, w("z4", q) - .1))
    chip(c, "te leo y te respondo en los comentarios", W / 2, 520, 60, WH, K(t, w("z4", "comentarios") - .2), "c")
sc3("z4", "edif", one("vecino", cam=[[0, [4, 3.4, 12], [0, 1.6, 0], 46], [12, [-4, 2.8, 9.6], [0, 1.4, 0], 46]]), zz)
LOGO = cv2.imread(os.path.join(HERE, "..", "..", "tools", "assets", "logo_perfil.png"), cv2.IMREAD_UNCHANGED)
def fin(c, t, A):
    a = w("z5", "suscribite") - .3; k = B(t, S("z5") + .2, .5)
    if k > .01:
        R = 150 * k; im = cv2.resize(LOGO, (300, 300), interpolation=cv2.INTER_AREA); im = im if im.shape[2] == 4 else cv2.cvtColor(im, cv2.COLOR_BGR2BGRA); im = np.ascontiguousarray(im); im[..., 3] = 255; sf = cairo.ImageSurface.create_for_data(im, cairo.FORMAT_ARGB32, 300, 300); disc(c, W / 2, 290, R + 12, WH); c.save(); c.translate(W / 2, 290); c.scale(k, k); c.new_path(); c.arc(0, 0, 150, 0, PI2); c.clip(); c.set_source_surface(sf, -150, -150); c.paint(); c.restore()
    T(c, "GeoQuark", W / 2, 570, 150, INK, K(t, S("z5") + .4), anchor="c", font=FT, shadow=False); pu = 1 + .05 * math.sin(t * 6); kk = B(t, a, .4)
    if kk > .01: c.save(); c.translate(W / 2, 720); c.scale(kk * pu, kk * pu); rr(c, -290, -70, 590, 140, 70, INK, .2); rr(c, -295, -75, 590, 140, 70, RED); T(c, "SUSCRIBITE", 0, 24, 84, WH, 1, anchor="c", font=FT, shadow=False); c.restore()
    preg(c, 340 + 40 * math.sin(t * 2), 640, 260, t, YEL, 1); preg(c, 1580 - 40 * math.sin(t * 2), 640, 260, t + 1, TEAL, -1)
put("z5", dict(d=lambda c, t: fin(c, t, None), bg="menta"))
