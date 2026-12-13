import sys, math, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import numpy as np, cairocffi as cairo, cv2
import gq
from gq import ease, eout, prog, clamp, text, chip, glow, YELLOW, CYAN, WHITE, RED

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080
BLUE = (0.35, 0.62, 1.0); CRED = (1.0, 0.33, 0.30)
SPOKEN = [
    "En abril de dos mil veintiséis, cuatro astronautas viajaron alrededor de la Luna. Fueron los humanos que más lejos llegaron en toda la historia.",
    "Pero esto no es solo un viaje. Es el comienzo de una nueva carrera espacial. Y esta vez, el rival no es la Unión Soviética: es China.",
    "Para entender por qué, hay que volver atrás. Entre mil novecientos sesenta y nueve y mil novecientos setenta y dos, doce astronautas de Estados Unidos caminaron sobre la Luna. Después... nadie volvió por más de cincuenta años.",
    "Eso cambió con Artemis dos. El primero de abril de dos mil veintiséis, el cohete SLS despegó desde Florida con la cápsula Orión y cuatro tripulantes: Reid Wiseman, Victor Glover, Christina Koch, y el canadiense Jeremy Hansen.",
    "Durante diez días dieron la vuelta a la Luna, superaron el récord de distancia del Apolo trece, y volvieron al océano Pacífico el diez de abril.",
    "Y ojo, que Argentina también estuvo ahí: en ese mismo cohete viajó ATENEA, un microsatélite hecho por la CONAE y universidades argentinas. Fue el único desarrollo latinoamericano de la misión.",
    "¿Y cuándo se vuelve a pisar la Luna? Ahí el plan cambió. En febrero de dos mil veintiséis, la NASA decidió que Artemis tres no aterrice: será una prueba en órbita de la Tierra, prevista para dos mil veintisiete, para ensayar el acople con los módulos de alunizaje de SpaceX y de Blue Origin.",
    "El alunizaje pasó a Artemis cuatro, previsto para dos mil veintiocho. Y una pieza clave es Starship, la nave de SpaceX, que todavía tiene que demostrar algo muy difícil: recargar combustible en órbita.",
    "Del otro lado está China. Su objetivo oficial es llevar astronautas a la Luna antes de dos mil treinta.",
    "Su plan usa dos cohetes Larga Marcha diez: uno lleva el módulo de alunizaje Lanyue, y el otro, la nave tripulada Mengzhou. Se encuentran en órbita lunar, los astronautas cambian de nave, y bajan.",
    "Y no es solo un dibujo: en febrero de dos mil veintiséis, China ya hizo volar una versión de prueba del Larga Marcha diez, con una cápsula Mengzhou sin tripulación. Y antes, había probado el alunizaje y el despegue de Lanyue en la Tierra.",
    "Ahora, la pregunta importante: ¿por qué todos quieren ir al mismo lugar? El polo sur de la Luna.",
    "Ahí hay cráteres que nunca reciben la luz del Sol, y los científicos creen que guardan hielo de agua. Y agua significa tres cosas: agua para beber, oxígeno para respirar, e hidrógeno y oxígeno para fabricar combustible de cohete.",
    "Quien pueda usar esos recursos, tiene una estación de servicio en el camino hacia el resto del sistema solar.",
    "Por eso, la competencia ya no es por plantar una bandera, sino por quedarse. Estados Unidos presentó en dos mil veintiséis su plan Moon Base: una base permanente cerca del polo sur, que empieza con misiones robóticas.",
    "Y China, junto con Rusia, impulsa la Estación Internacional de Investigación Lunar, con una primera versión prevista para dos mil treinta y cinco, en la misma zona.",
    "Y acá entra la geopolítica: alrededor de cada proyecto se formó un bloque de países.",
    "Los Acuerdos Artemis, impulsados por Estados Unidos, ya superan los setenta y cinco países firmantes. Entre ellos, Argentina, que firmó en dos mil veintitrés.",
    "El proyecto chino-ruso suma menos socios, pero con presencia en Asia, en África, y también en América Latina, como Venezuela y Nicaragua.",
    "Entonces, ¿quién va a llegar primero? Todavía nadie lo sabe. Estados Unidos tiene la experiencia y una industria privada muy fuerte. China tiene un plan propio y, según su agencia espacial, viene cumpliendo los pasos previstos.",
    "Lo seguro es que en los próximos años, la Luna deja de ser un recuerdo del siglo veinte, y pasa a ser un territorio en disputa.",
    "Si te gustó, suscribite a GeoCuark, y contame en los comentarios: ¿quién creés que llega primero?",
]
def C(*pairs): return [(p, None) if isinstance(p, str) else p for p in pairs]
CAPS = [
    C("En abril de 2026,", "cuatro astronautas viajaron alrededor de la Luna.", "Fueron los humanos que más lejos", "llegaron en toda la historia."),
    C("Pero esto no es solo un viaje.", "Es el comienzo de una nueva carrera espacial.", "Y esta vez, el rival", "no es la Unión Soviética: es China."),
    C("Para entender por qué, hay que volver atrás.", ("Entre 1969 y 1972,", "Entre mil novecientos sesenta y nueve y mil novecientos setenta y dos,"), "doce astronautas de Estados Unidos", "caminaron sobre la Luna.", "Después... nadie volvió", "por más de cincuenta años."),
    C("Eso cambió con Artemis II.", ("El 1 de abril de 2026,", "El primero de abril de dos mil veintiséis,"), "el cohete SLS despegó desde Florida", "con la cápsula Orión y cuatro tripulantes:", "Reid Wiseman, Victor Glover, Christina Koch", "y el canadiense Jeremy Hansen."),
    C("Durante diez días dieron la vuelta a la Luna,", ("superaron el récord de distancia del Apolo 13,", "superaron el récord de distancia del Apolo trece,"), "y volvieron al océano Pacífico", "el 10 de abril."),
    C("Y ojo, que Argentina también estuvo ahí:", "en ese mismo cohete viajó ATENEA,", "un microsatélite hecho por la CONAE", "y universidades argentinas.", "Fue el único desarrollo latinoamericano", "de la misión."),
    C("¿Y cuándo se vuelve a pisar la Luna?", "Ahí el plan cambió.", ("En febrero de 2026, la NASA decidió", "En febrero de dos mil veintiséis, la NASA decidió"), "que Artemis III no aterrice:", "será una prueba en órbita de la Tierra,", ("prevista para 2027,", "prevista para dos mil veintisiete,"), "para ensayar el acople con los módulos", "de alunizaje de SpaceX y de Blue Origin."),
    C("El alunizaje pasó a Artemis IV,", ("previsto para 2028.", "previsto para dos mil veintiocho."), "Y una pieza clave es Starship, la nave de SpaceX,", "que todavía tiene que demostrar algo muy difícil:", "recargar combustible en órbita."),
    C("Del otro lado está China.", "Su objetivo oficial es llevar astronautas", ("a la Luna antes de 2030.", "a la Luna antes de dos mil treinta.")),
    C(("Su plan usa dos cohetes Larga Marcha 10:", "Su plan usa dos cohetes Larga Marcha diez:"), "uno lleva el módulo de alunizaje Lanyue,", "y el otro, la nave tripulada Mengzhou.", "Se encuentran en órbita lunar,", "los astronautas cambian de nave, y bajan."),
    C("Y no es solo un dibujo:", ("en febrero de 2026, China ya hizo volar", "en febrero de dos mil veintiséis, China ya hizo volar"), ("una versión de prueba del Larga Marcha 10,", "una versión de prueba del Larga Marcha diez,"), "con una cápsula Mengzhou sin tripulación.", "Y antes, había probado el alunizaje", "y el despegue de Lanyue en la Tierra."),
    C("Ahora, la pregunta importante:", "¿por qué todos quieren ir al mismo lugar?", "El polo sur de la Luna."),
    C("Ahí hay cráteres que nunca", "reciben la luz del Sol,", "y los científicos creen que guardan hielo de agua.", "Y agua significa tres cosas:", "agua para beber, oxígeno para respirar,", "e hidrógeno y oxígeno", "para fabricar combustible de cohete."),
    C("Quien pueda usar esos recursos,", "tiene una estación de servicio", "en el camino hacia el resto del sistema solar."),
    C("Por eso, la competencia ya no es", "por plantar una bandera, sino por quedarse.", ("Estados Unidos presentó en 2026", "Estados Unidos presentó en dos mil veintiséis"), "su plan Moon Base:", "una base permanente cerca del polo sur,", "que empieza con misiones robóticas."),
    C("Y China, junto con Rusia, impulsa", "la Estación Internacional de Investigación Lunar,", ("con una primera versión prevista para 2035,", "con una primera versión prevista para dos mil treinta y cinco,"), "en la misma zona."),
    C("Y acá entra la geopolítica:", "alrededor de cada proyecto", "se formó un bloque de países."),
    C("Los Acuerdos Artemis, impulsados por Estados Unidos,", ("ya superan los 75 países firmantes.", "ya superan los setenta y cinco países firmantes."), ("Entre ellos, Argentina, que firmó en 2023.", "Entre ellos, Argentina, que firmó en dos mil veintitrés.")),
    C("El proyecto chino-ruso suma menos socios,", "pero con presencia en Asia, en África,", "y también en América Latina,", "como Venezuela y Nicaragua."),
    C("Entonces, ¿quién va a llegar primero?", "Todavía nadie lo sabe.", "Estados Unidos tiene la experiencia", "y una industria privada muy fuerte.", "China tiene un plan propio y,", "según su agencia espacial,", "viene cumpliendo los pasos previstos."),
    C("Lo seguro es que en los próximos años,", ("la Luna deja de ser un recuerdo del siglo XX,", "la Luna deja de ser un recuerdo del siglo veinte,"), "y pasa a ser un territorio en disputa."),
    C("Si te gustó, suscribite a GeoQuark,", "y contame en los comentarios:", "¿quién creés que llega primero?"),
]
HL = {"2026,", "Luna.", "China.", "1969", "1972,", "doce", "cincuenta", "Artemis", "II.", "SLS", "Orión", "récord", "Argentina", "ATENEA,", "CONAE", "latinoamericano", "III", "2027,", "IV,", "2028.", "Starship,", "combustible", "2030.", "Lanyue,", "Mengzhou.", "Mengzhou", "polo", "sur", "hielo", "agua.", "agua", "oxígeno", "Moon", "Base:", "2035,", "geopolítica:", "bloque", "75", "Venezuela", "Nicaragua.", "primero?", "disputa.", "GeoQuark,", "quedarse."}

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, lead=0.6, gap=0.45, tail=3.0)
S = tl.starts; E = [tl.E(i) for i in range(len(durs))]; TOTAL = tl.total
caps = gq.Captions(tl, CAPS, HL, size=52, y=990, maxw=1500)
BG = gq.background(W, H, seed=21)

def line_at(t):
    i = 0
    for k, s in enumerate(S):
        if t >= s - 0.3: i = k
    return i

# ---------- assets
GB = gq.Globe(300, lat0=25, light=(-0.7, 0.35, 0.6), borders=0.35)
USA = gq.country_mask(isos=["USA"]); CHN = gq.country_mask(isos=["CHN"]); ARGm = gq.country_mask(isos=["ARG"])
GB.add_overlay(USA, (1.0, 0.6, 0.25), 0.0); GB.add_overlay(CHN, (0.25, 0.28, 0.95), 0.0); GB.add_overlay(ARGm, (1.0, 0.85, 0.35), 0.0)
GS = gq.Globe(150, lat0=20, light=(0.6, 0.3, 0.7), borders=0.0)
MS = gq.Moon(58, light=(-0.6, 0.3, 0.7))
MB = gq.Moon(390, light=(0.75, 0.45, 0.45), lat0=-62)
ART = ["USA", "CAN", "GBR", "JPN", "AUS", "ITA", "ARE", "UKR", "KOR", "NZL", "BRA", "POL", "MEX", "ISR", "ROU", "SAU", "COL", "FRA", "RWA", "NGA", "CZE", "ESP", "ECU", "IND", "ARG", "DEU", "PER", "NLD", "BEL", "GRC", "SWE", "CHE", "DNK", "NOR", "FIN", "PAN", "ISL", "BGR", "AGO", "LTU", "SVN", "SVK", "AUT", "EST", "ARM", "CYP", "BGD"]
ILRS = ["CHN", "RUS", "BLR", "PAK", "AZE", "VEN", "ZAF", "EGY", "NIC", "SRB", "KAZ"]
MAPW = 1500
MAP_BASE, (LT, LB) = gq.world_map(MAPW)
MAP_A, _ = gq.world_map(MAPW, [(gq.country_mask(isos=ART), (1.0, 0.6, 0.28))])
MAP_AI, _ = gq.world_map(MAPW, [(gq.country_mask(isos=ART), (1.0, 0.6, 0.28)), (gq.country_mask(isos=ILRS), (0.28, 0.3, 0.95))])
MAP_H = MAP_BASE.shape[0]
def map_xy(lon, lat, x0, y0):
    return x0 + (lon + 180) / 360 * MAPW, y0 + (LT - lat) / (LT - LB) * MAP_H

# ---------- helpers
def title(ctx, s_, t, a, b, col=WHITE, size=64, y=120, sub=None):
    k = eout(prog(t, a, a + 0.4)) * (1 - ease(prog(t, b - 0.3, b)))
    if k <= 0: return
    text(ctx, s_, W / 2, y + (1 - k) * 24, size, (*col, k))
    if sub: text(ctx, sub, W / 2, y + 52, 30, (0.8, 0.85, 1, 0.9 * k), font=gq.FONT2)

def section(ctx, s_, t, a, b):
    k = eout(prog(t, a, a + 0.4)) * (1 - ease(prog(t, b - 0.3, b)))
    if k > 0: chip(ctx, s_, 60, 60, 26, (1, 1, 1), alpha=0.9 * k, anchor="l")

def card(ctx, x, y, w, h, lab, val, col, k, unit=None, valsize=64):
    if k <= 0: return
    gq.rrect(ctx, x, y + (1 - k) * 20, w, h, 24); ctx.set_source_rgba(1, 1, 1, 0.07 * k); ctx.fill_preserve()
    ctx.set_source_rgba(*col, 0.55 * k); ctx.set_line_width(3); ctx.stroke()
    yy = y + (1 - k) * 20
    text(ctx, lab, x + w / 2, yy + 44, 24, (0.8, 0.85, 1, k), font=gq.FONT2, shadow=False)
    text(ctx, val, x + w / 2, yy + 44 + valsize * 1.05, valsize, (*col, k))
    if unit: text(ctx, unit, x + w / 2, yy + h - 22, 22, (0.8, 0.85, 1, 0.8 * k), font=gq.FONT2, shadow=False)

def bez(p0, p1, p2, p3, n=80):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3

EX, EY, MX, MY = 430, 560, 1500, 520
def free_return():
    p0 = np.array([EX + 120, EY - 90.]); pa = np.array([MX, MY - 110.])
    s1 = bez(p0, np.array([EX + 520, EY - 330.]), np.array([MX - 300, MY - 160.]), pa)
    ang = np.linspace(-math.pi / 2, math.pi / 2, 60); arc = np.stack([MX + 110 * np.cos(ang), MY + 110 * np.sin(ang)], 1)
    s3 = bez(np.array([MX, MY + 110.]), np.array([MX - 300, MY + 180.]), np.array([EX + 520, EY + 330.]), np.array([EX + 120, EY + 90.]))
    return np.vstack([s1, arc, s3])
PATH = free_return()

def draw_poly(ctx, pts, k, col, width=4, dash=None, head=True):
    ctx.new_path(); n = max(2, int(len(pts) * k))
    if dash: ctx.set_dash(dash)
    ctx.set_line_width(width); ctx.set_source_rgba(*col, 0.9); ctx.move_to(*pts[0])
    for p in pts[1:n]: ctx.line_to(*p)
    ctx.stroke(); ctx.set_dash([])
    if head:
        glow(ctx, pts[n - 1][0], pts[n - 1][1], 0, 30, (1, 0.95, 0.8), 0.9)
        ctx.set_source_rgb(1, 1, 1); ctx.arc(pts[n - 1][0], pts[n - 1][1], 7, 0, 2 * math.pi); ctx.fill()

def rocket(ctx, x, y, ang, sc, col=(0.92, 0.92, 0.95), a=1.0, flame=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(sc, sc)
    if flame:
        glow(ctx, 0, 70, 0, 50, (1, 0.6, 0.2), 0.9 * a)
    ctx.set_source_rgba(*col, a)
    ctx.move_to(0, -70); ctx.curve_to(18, -50, 18, -20, 16, 40); ctx.line_to(-16, 40); ctx.curve_to(-18, -20, -18, -50, 0, -70); ctx.fill()
    ctx.move_to(-16, 20); ctx.line_to(-30, 50); ctx.line_to(-16, 44); ctx.fill(); ctx.move_to(16, 20); ctx.line_to(30, 50); ctx.line_to(16, 44); ctx.fill()
    ctx.restore()

def icon_drop(ctx, x, y, s, col, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.move_to(0, -40); ctx.curve_to(30, -5, 28, 30, 0, 30); ctx.curve_to(-28, 30, -30, -5, 0, -40)
    ctx.set_source_rgba(*col, a); ctx.fill(); ctx.restore()

def frame(t):
    arr = BG.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = line_at(t)
    # ================= A: hook (L0-L1) — trajectory, then USA vs China globe
    if t < S[2] + 0.3:
        kA = 1 - ease(prog(t, S[1] - 0.2, S[1] + 0.6))
        if kA > 0:
            gq.paint_globe(ctx, GS, EX, EY, -80 + t * 3, alpha=kA)
            MS.paint(ctx, MX, MY, kA, 1.2)
            ctx.save(); ctx.push_group(); draw_poly(ctx, PATH, ease(prog(t, 0.5, S[1] - 0.5)), YELLOW, 4); ctx.pop_group_to_source(); ctx.paint_with_alpha(kA); ctx.restore()
            if t > 2.2:
                kk = ease(prog(t, 2.2, 2.8)) * kA
                chip(ctx, "ARTEMIS II · ABRIL 2026", MX - 40, MY + 200, 28, YELLOW, alpha=kk)
        kB = ease(prog(t, S[1] - 0.2, S[1] + 0.6)) * (1 - ease(prog(t, S[2] - 0.3, S[2] + 0.3)))
        if kB > 0:
            ov = [ease(prog(t, S[1] + 1.0, S[1] + 2.0)) * 0.8, ease(prog(t, S[1] + 4.6, S[1] + 5.6)) * 0.8, 0]
            lon = -100 + (t - S[1]) * 32
            glow(ctx, W / 2, 560, 290, 400, (0.3, 0.6, 1.0), 0.4 * kB)
            gq.paint_globe(ctx, GB, W / 2, 560, lon, alpha=kB, overlay_alphas=ov)
            title(ctx, "LA NUEVA CARRERA A LA LUNA", t, S[1] + 0.2, S[2], YELLOW, 72, 130)
            if t > S[1] + 1.2: chip(ctx, "ESTADOS UNIDOS", 380, 560, 34, BLUE, fg=(1, 1, 1), alpha=kB * ease(prog(t, S[1] + 1.2, S[1] + 1.6)))
            if t > S[1] + 4.8: chip(ctx, "CHINA", 1540, 560, 34, CRED, fg=(1, 1, 1), alpha=kB * ease(prog(t, S[1] + 4.8, S[1] + 5.2)))
    # ================= B: Apollo timeline (L2)
    if S[2] - 0.3 <= t < S[3] + 0.3:
        k = ease(prog(t, S[2], S[2] + 0.5)) * (1 - ease(prog(t, S[3] - 0.3, S[3] + 0.3)))
        section(ctx, "1 · LA HISTORIA", t, S[2], S[3] + 0.3)
        x0, x1, yl = 220, 1700, 560
        def X(yr): return x0 + (yr - 1960) / (2030 - 1960) * (x1 - x0)
        ctx.set_source_rgba(1, 1, 1, 0.35 * k); ctx.set_line_width(4); ctx.move_to(x0, yl); ctx.line_to(x1, yl); ctx.stroke()
        for yr in range(1960, 2031, 10):
            ctx.set_source_rgba(1, 1, 1, 0.5 * k); ctx.move_to(X(yr), yl - 10); ctx.line_to(X(yr), yl + 10); ctx.stroke()
            text(ctx, str(yr), X(yr), yl + 50, 26, (0.8, 0.85, 1, 0.8 * k), font=gq.FONT2, shadow=False)
        ka = ease(prog(t, S[2] + 2.5, S[2] + 3.2)) * k
        gq.rrect(ctx, X(1969), yl - 30, X(1972) - X(1969), 60, 12); ctx.set_source_rgba(*YELLOW, 0.9 * ka); ctx.fill()
        text(ctx, "APOLO", (X(1969) + X(1972)) / 2, yl - 60, 34, (*YELLOW, ka))
        for j in range(12):
            kj = ease(prog(t, S[2] + 4.5 + j * 0.15, S[2] + 4.8 + j * 0.15)) * k
            gq.figure(ctx, 330 + j * 46, 360, 0.42, 0, 0, kj)
        if t > S[2] + 4.5: text(ctx, "12 astronautas caminaron sobre la Luna", W / 2 - 300, 450, 30, (1, 1, 1, k * ease(prog(t, S[2] + 5, S[2] + 5.5))), font=gq.FONT2)
        kg = ease(prog(t, S[2] + 9.0, S[2] + 10.5)) * k
        if kg > 0:
            xa, xb = X(1972), X(1972) + (X(2026) - X(1972)) * kg
            ctx.set_source_rgba(*CRED, 0.9 * k); ctx.set_line_width(8); ctx.set_dash([14, 10]); ctx.move_to(xa, yl); ctx.line_to(xb, yl); ctx.stroke(); ctx.set_dash([])
            text(ctx, "+50 AÑOS SIN VOLVER", (xa + X(2026)) / 2, yl - 60, 40, (*CRED, kg))
            if kg >= 1:
                glow(ctx, X(2026), yl, 0, 40, (0.4, 0.9, 1), k); chip(ctx, "2026", X(2026), yl + 100, 30, CYAN, alpha=k)
    # ================= C: Artemis II mission (L3-L4)
    if S[3] - 0.3 <= t < S[5] + 0.3:
        k = ease(prog(t, S[3], S[3] + 0.6)) * (1 - ease(prog(t, S[5] - 0.3, S[5] + 0.3)))
        section(ctx, "2 · ARTEMIS II", t, S[3], S[5] + 0.3)
        gq.paint_globe(ctx, GS, EX, EY, -80 + t * 3, alpha=k); MS.paint(ctx, MX, MY, k, 1.2)
        kp = ease(prog(t, S[3] + 1.5, S[4] + 3.5))
        ctx.save(); ctx.push_group(); draw_poly(ctx, PATH, kp, CYAN, 4); ctx.pop_group_to_source(); ctx.paint_with_alpha(k); ctx.restore()
        crew = ["Reid Wiseman", "Victor Glover", "Christina Koch", "Jeremy Hansen (Canadá)"]
        for j, nm in enumerate(crew):
            kc = ease(prog(t, S[3] + 6.5 + j * 1.1, S[3] + 6.9 + j * 1.1)) * (1 - ease(prog(t, S[4] - 0.3, S[4])))
            if kc > 0: chip(ctx, nm, 700 + (j % 2) * 380, 860 + (j // 2) * 0 - 0, 26, (1, 1, 1), alpha=kc * k) if False else chip(ctx, nm, 520 + j * 300, 830, 24, (1, 1, 1), alpha=kc * k)
        cards = [("DESPEGUE", "1/4", (0.6, 0.9, 1), S[3] + 2.0, "2026"), ("DURACIÓN", "10", YELLOW, S[4] + 0.3, "días"),
                 ("RÉCORD", "Más lejos", (1, 0.6, 0.35), S[4] + 2.5, "que Apolo 13"), ("REGRESO", "10/4", (0.6, 0.9, 1), S[4] + 5.0, "Pacífico")]
        for j, (lab, val, col, at, unit) in enumerate(cards):
            if t >= S[4] - 0.3 or j == 0:
                kc = eout(prog(t, at, at + 0.4)) * k
                if j == 0 and t < S[4]: kc *= 1 - ease(prog(t, S[3] + 6.2, S[3] + 6.5))
                card(ctx, 360 + j * 310, 730, 280, 170, lab, val, col, kc, unit, 48)
    # ================= D: ATENEA (L5)
    if S[5] - 0.3 <= t < S[6] + 0.3:
        k = ease(prog(t, S[5], S[5] + 0.6)) * (1 - ease(prog(t, S[6] - 0.3, S[6] + 0.3)))
        section(ctx, "ARGENTINA EN ARTEMIS II", t, S[5], S[6] + 0.3)
        ova = ease(prog(t, S[5] + 0.8, S[5] + 1.6)) * 0.85
        glow(ctx, 620, 560, 290, 400, (0.3, 0.6, 1.0), 0.4 * k)
        gq.paint_globe(ctx, GB, 620, 560, -64, alpha=k, overlay_alphas=[0, 0, ova])
        dx, dy, z = GB.project(-64, -36, -64)
        if ova > 0.3: chip(ctx, "ARGENTINA", 620 + dx - 260, 560 + dy, 30, YELLOW, alpha=k, anchor="l")
        # cubesat
        kc = ease(prog(t, S[5] + 2.0, S[5] + 2.6)) * k
        if kc > 0:
            cx_, cy_ = 1330, 470 + 10 * math.sin(t * 1.5)
            ctx.save(); ctx.translate(cx_, cy_); ctx.rotate(0.25 * math.sin(t * 0.7))
            ctx.set_source_rgba(0.35, 0.6, 0.95, kc); ctx.rectangle(-230, -40, 140, 80); ctx.fill(); ctx.rectangle(90, -40, 140, 80); ctx.fill()
            ctx.set_source_rgba(0.85, 0.87, 0.9, kc); gq.rrect(ctx, -80, -110, 160, 220, 10); ctx.fill()
            ctx.set_source_rgba(0.2, 0.2, 0.25, kc); ctx.set_line_width(2)
            for gy in (-55, 0, 55): ctx.move_to(-80, gy); ctx.line_to(80, gy); ctx.stroke()
            ctx.restore()
            text(ctx, "ATENEA", 1330, 700, 64, (*YELLOW, kc))
            text(ctx, "CubeSat 12U · CONAE + universidades argentinas", 1330, 748, 26, (0.85, 0.9, 1, kc), font=gq.FONT2)
        kl = ease(prog(t, S[5] + 7.5, S[5] + 8.0)) * k
        if kl > 0: chip(ctx, "ÚNICO DESARROLLO LATINOAMERICANO DE LA MISIÓN", W / 2, 860, 28, YELLOW, alpha=kl)
    # ================= E: Artemis III/IV timeline + Starship refuel (L6-L7)
    if S[6] - 0.3 <= t < S[8] + 0.3:
        k = ease(prog(t, S[6], S[6] + 0.5)) * (1 - ease(prog(t, S[8] - 0.3, S[8] + 0.3)))
        section(ctx, "3 · EL PLAN DE LA NASA", t, S[6], S[8] + 0.3)
        steps = [("ARTEMIS II", "2026", "Vuelta a la Luna", (0.6, 0.9, 1), S[6] + 0.5, "✓"),
                 ("ARTEMIS III", "2027", "Prueba en órbita terrestre", YELLOW, S[6] + 6.5, ""),
                 ("ARTEMIS IV", "2028", "Alunizaje previsto", (1, 0.6, 0.35), S[7] + 0.2, "")]
        for j, (nm, yr, desc, col, at, mk) in enumerate(steps):
            kc = eout(prog(t, at, at + 0.5)) * k
            if kc <= 0: continue
            x = 260 + j * 500; y = 300 if t < S[7] + 3 else 230
            gq.rrect(ctx, x, y, 420, 200, 26); ctx.set_source_rgba(1, 1, 1, 0.07 * kc); ctx.fill_preserve(); ctx.set_source_rgba(*col, 0.6 * kc); ctx.set_line_width(3); ctx.stroke()
            text(ctx, nm, x + 210, y + 60, 40, (*col, kc)); text(ctx, yr, x + 210, y + 130, 60, (1, 1, 1, kc)); text(ctx, desc, x + 210, y + 175, 24, (0.85, 0.9, 1, kc), font=gq.FONT2, shadow=False)
            if j < 2:
                ctx.set_source_rgba(1, 1, 1, 0.4 * kc); ctx.set_line_width(4); ctx.move_to(x + 430, y + 100); ctx.line_to(x + 490, y + 100); ctx.stroke()
        # landers docking diagram for Artemis III
        if S[6] + 9 <= t < S[7]:
            kd = ease(prog(t, S[6] + 9, S[6] + 9.6)) * (1 - ease(prog(t, S[7] - 0.3, S[7])))
            ox = 760 + 140 * ease(prog(t, S[6] + 10, S[6] + 12))
            ctx.set_source_rgba(0.9, 0.9, 0.95, kd); gq.rrect(ctx, ox - 60, 650, 120, 70, 14); ctx.fill()
            text(ctx, "ORIÓN", ox, 760, 24, (1, 1, 1, kd), font=gq.FONT2, shadow=False)
            for jj, (nm, xx) in enumerate((("SpaceX", 1060), ("Blue Origin", 1300))):
                ctx.set_source_rgba(*(BLUE if jj == 0 else (0.6, 0.8, 1)), kd); gq.rrect(ctx, xx - 50, 610, 100, 150, 20); ctx.fill()
                text(ctx, nm, xx, 795, 24, (1, 1, 1, kd), font=gq.FONT2, shadow=False)
        # Starship refuel
        if t >= S[7] + 3:
            kr = ease(prog(t, S[7] + 3.2, S[7] + 3.8)) * k
            def ship(x, y, a_):
                ctx.save(); ctx.translate(x, y); ctx.rotate(math.pi / 2)
                ctx.set_source_rgba(0.85, 0.87, 0.92, a_); gq.rrect(ctx, -26, -150, 52, 300, 26); ctx.fill()
                ctx.move_to(-26, 120); ctx.line_to(-46, 150); ctx.line_to(-26, 150); ctx.fill(); ctx.move_to(26, 120); ctx.line_to(46, 150); ctx.line_to(26, 150); ctx.fill()
                ctx.restore()
            ship(700, 680, kr); ship(1220, 680, kr)
            text(ctx, "Starship tanque", 700, 760, 26, (0.85, 0.9, 1, kr), font=gq.FONT2, shadow=False)
            text(ctx, "Starship lunar", 1220, 760, 26, (0.85, 0.9, 1, kr), font=gq.FONT2, shadow=False)
            for j in range(6):
                ph = ((t * 1.2 + j / 6) % 1)
                ctx.set_source_rgba(0.4, 0.9, 1, kr * (1 - abs(ph - 0.5) * 2)); ctx.arc(860 + ph * 200, 680, 10, 0, 2 * math.pi); ctx.fill()
            kt = ease(prog(t, S[7] + 7.5, S[7] + 8)) * k
            if kt > 0: chip(ctx, "RECARGA DE COMBUSTIBLE EN ÓRBITA: AÚN SIN DEMOSTRAR", W / 2, 600, 26, YELLOW, alpha=kt)
    # ================= F: China (L8-L10)
    if S[8] - 0.3 <= t < S[11] + 0.3:
        k = ease(prog(t, S[8], S[8] + 0.5)) * (1 - ease(prog(t, S[11] - 0.3, S[11] + 0.3)))
        section(ctx, "4 · EL PLAN DE CHINA", t, S[8], S[11] + 0.3)
        if t < S[9] + 0.3:
            kk = k * (1 - ease(prog(t, S[9] - 0.3, S[9] + 0.3)))
            glow(ctx, W / 2, 540, 290, 400, (1, 0.4, 0.3), 0.3 * kk)
            gq.paint_globe(ctx, GB, W / 2, 540, 105, alpha=kk, overlay_alphas=[0, 0.8 * ease(prog(t, S[8] + 0.6, S[8] + 1.4)), 0])
            card(ctx, 1380, 380, 360, 200, "OBJETIVO", "< 2030", CRED, eout(prog(t, S[8] + 3.0, S[8] + 3.5)) * kk, "astronautas en la Luna", 60)
        else:
            kk = ease(prog(t, S[9], S[9] + 0.5)) * k
            ex, ey, mx, my = 330, 620, 1560, 480
            gq.paint_globe(ctx, GS, ex, ey, 105, alpha=kk); MS.paint(ctx, mx, my, kk, 1.4)
            ctx.new_path(); ctx.save(); ctx.translate(mx, my); ctx.scale(1, 0.35); ctx.arc(0, 0, 170, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.3 * kk); ctx.set_line_width(2); ctx.stroke()
            pA = bez(np.array([ex + 120, ey - 80.]), np.array([ex + 500, ey - 380.]), np.array([mx - 420, my - 220.]), np.array([mx - 170, my]))
            pB = bez(np.array([ex + 130, ey + 40.]), np.array([ex + 560, ey + 240.]), np.array([mx - 420, my + 200.]), np.array([mx - 120, my + 50.]))
            k1 = ease(prog(t, S[9] + 1.5, S[9] + 4.5)); k2 = ease(prog(t, S[9] + 4.0, S[9] + 7.0))
            ctx.save(); ctx.push_group()
            if k1 > 0: draw_poly(ctx, pA, k1, CRED, 4, [12, 10])
            if k2 > 0: draw_poly(ctx, pB, k2, YELLOW, 4, [12, 10])
            ctx.pop_group_to_source(); ctx.paint_with_alpha(kk); ctx.restore()
            if k1 > 0: chip(ctx, "LANYUE (módulo lunar)", 820, 300, 26, CRED, fg=(1, 1, 1), alpha=kk * min(1, k1 * 3))
            if k2 > 0: chip(ctx, "MENGZHOU (tripulada)", 860, 820, 26, YELLOW, alpha=kk * min(1, k2 * 3))
            rocket(ctx, ex + 60, ey - 190 - 40 * k1, 0.3, 0.6, a=kk * (1 - k1 * 0.8)); rocket(ctx, ex + 200, ey - 120 - 40 * k2, 0.6, 0.6, a=kk * (1 - k2 * 0.8))
            kd = ease(prog(t, S[9] + 8.0, S[9] + 9.5))
            if kd > 0:
                glow(ctx, mx - 140, my + 20, 0, 60, (1, 0.9, 0.6), 0.8 * kd * kk)
                chip(ctx, "ENCUENTRO EN ÓRBITA LUNAR", mx - 140, my - 230, 26, (1, 1, 1), alpha=kd * kk)
                ly = my + 20 + 60 * ease(prog(t, S[9] + 10.5, S[9] + 12))
                ctx.set_source_rgba(*CRED, kk * kd); ctx.arc(mx - 40, ly, 10, 0, 2 * math.pi); ctx.fill()
            if t >= S[10]:
                kc = ease(prog(t, S[10] + 0.3, S[10] + 0.8)) * k
                ctx.set_source_rgba(0, 0, 0.02, 0.55 * kc); ctx.paint()
                card(ctx, 360, 330, 560, 240, "FEB 2026 · VUELO DE PRUEBA", "Larga Marcha 10", CRED, kc, "con cápsula Mengzhou sin tripulación", 50)
                card(ctx, 1000, 330, 560, 240, "ANTES · EN TIERRA", "Lanyue", YELLOW, eout(prog(t, S[10] + 8.5, S[10] + 9.0)) * k, "prueba de alunizaje y despegue", 50)
            title(ctx, "DOS LANZAMIENTOS", t, S[9] + 0.2, S[10], CRED, 60, 120)
    # ================= G/H: Moon south pole (L11-L15)
    if S[11] - 0.3 <= t < S[16] + 0.3:
        k = ease(prog(t, S[11], S[11] + 0.6)) * (1 - ease(prog(t, S[16] - 0.3, S[16] + 0.3)))
        section(ctx, "5 · EL POLO SUR LUNAR", t, S[11], S[16] + 0.3)
        mx, my = 760, 560
        zoom = 1 + 0.08 * ease(prog(t, S[11], S[13]))
        glow(ctx, mx, my, 380, 470, (0.8, 0.85, 1), 0.15 * k)
        MB.paint(ctx, mx, my, k, zoom)
        dx, dy, z = MB.project(0, -90)
        px, py = mx + dx * zoom, my + dy * zoom
        kp = ease(prog(t, S[11] + 3.5, S[11] + 4.2)) * k
        if kp > 0:
            ctx.set_source_rgba(*CYAN, kp); ctx.set_line_width(4); ctx.new_path(); ctx.arc(px, py, 60 + 6 * math.sin(t * 3), 0, 2 * math.pi); ctx.stroke()
            chip(ctx, "POLO SUR", px, py + 110, 28, CYAN, alpha=kp * (1 - ease(prog(t, S[14], S[14] + 0.4))))
        # shadowed craters with ice
        ki = ease(prog(t, S[12] + 1.0, S[12] + 1.8)) * k * (1 - ease(prog(t, S[14], S[14] + 0.5)))
        if ki > 0:
            for j, (ox, oy, r) in enumerate(((-40, -10, 26), (35, 15, 20), (5, -45, 16), (-10, 40, 14))):
                ctx.set_source_rgba(0, 0, 0, 0.85 * ki); ctx.arc(px + ox, py + oy, r, 0, 2 * math.pi); ctx.fill()
                kk = ease(prog(t, S[12] + 3.5 + j * 0.3, S[12] + 4.0 + j * 0.3)) * ki
                glow(ctx, px + ox, py + oy, 0, r * 1.2, (0.5, 0.9, 1), 0.9 * kk)
            text(ctx, "HIELO DE AGUA", px, py - 90, 30, (*CYAN, ki * ease(prog(t, S[12] + 4, S[12] + 4.5))))
        # three uses
        if S[12] + 6 <= t < S[14]:
            kc = k * (1 - ease(prog(t, S[14] - 0.4, S[14])))
            uses = [("AGUA", "para beber", (0.45, 0.8, 1), S[12] + 7.0), ("OXÍGENO", "para respirar", (0.7, 0.95, 1), S[12] + 8.6), ("COMBUSTIBLE", "hidrógeno + oxígeno", (1, 0.65, 0.3), S[12] + 10.4)]
            for j, (a_, b_, col, at) in enumerate(uses):
                kj = eout(prog(t, at, at + 0.4)) * kc
                if kj <= 0: continue
                y = 260 + j * 190
                gq.rrect(ctx, 1260, y, 520, 150, 24); ctx.set_source_rgba(1, 1, 1, 0.07 * kj); ctx.fill_preserve(); ctx.set_source_rgba(*col, 0.6 * kj); ctx.set_line_width(3); ctx.stroke()
                if j == 2: rocket(ctx, 1340, y + 75, 0, 0.6, col=col, a=kj, flame=False)
                else: icon_drop(ctx, 1340, y + 80, 1.0, col, kj)
                text(ctx, a_, 1420, y + 70, 46, (*col, kj), anchor="l"); text(ctx, b_, 1420, y + 115, 26, (0.85, 0.9, 1, kj), anchor="l", font=gq.FONT2, shadow=False)
        if S[13] <= t < S[14]:
            kc = eout(prog(t, S[13] + 0.2, S[13] + 0.6)) * k * (1 - ease(prog(t, S[14] - 0.3, S[14])))
            chip(ctx, "UNA ESTACIÓN DE SERVICIO EN EL ESPACIO", W / 2, 150, 32, YELLOW, alpha=kc)
        # bases
        if t >= S[14]:
            kb = ease(prog(t, S[14] + 5.0, S[14] + 5.6)) * k
            kc2 = ease(prog(t, S[15] + 0.5, S[15] + 1.1)) * k
            for (bx, by, col, nm, sub, kk) in ((px - 70, py - 20, BLUE, "MOON BASE", "EE.UU. · misiones robóticas primero", kb),
                                               (px + 70, py + 25, CRED, "ILRS", "China + Rusia · 1.ª versión ~2035", kc2)):
                if kk <= 0: continue
                glow(ctx, bx, by, 0, 50, col, 0.8 * kk); ctx.set_source_rgba(1, 1, 1, kk); ctx.arc(bx, by, 9, 0, 2 * math.pi); ctx.fill()
                lx = 1260; ly = 380 if col == BLUE else 620
                ctx.set_source_rgba(*col, 0.7 * kk); ctx.set_line_width(3); ctx.move_to(bx, by); ctx.line_to(lx - 20, ly); ctx.stroke()
                gq.rrect(ctx, lx, ly - 80, 560, 160, 24); ctx.set_source_rgba(1, 1, 1, 0.07 * kk); ctx.fill_preserve(); ctx.set_source_rgba(*col, 0.7 * kk); ctx.stroke()
                text(ctx, nm, lx + 30, ly - 10, 52, (*col, kk), anchor="l"); text(ctx, sub, lx + 30, ly + 40, 26, (0.85, 0.9, 1, kk), anchor="l", font=gq.FONT2, shadow=False)
            title(ctx, "NO SE TRATA DE LLEGAR, SINO DE QUEDARSE", t, S[14] + 0.2, S[16], WHITE, 52, 120)
    # ================= I: blocs map (L16-L18)
    if S[16] - 0.3 <= t < S[19] + 0.3:
        k = ease(prog(t, S[16], S[16] + 0.6)) * (1 - ease(prog(t, S[19] - 0.3, S[19] + 0.3)))
        section(ctx, "6 · LOS BLOQUES", t, S[16], S[19] + 0.3)
        x0, y0 = (W - MAPW) / 2, 190
        base = MAP_BASE if t < S[17] + 0.5 else (MAP_A if t < S[18] + 0.5 else MAP_AI)
        sm = gq.surface(base); ctx.set_source_surface(sm, x0, y0); ctx.paint_with_alpha(k * 0.95); sm.finish()
        if S[17] <= t < S[17] + 0.5:
            sm = gq.surface(MAP_A); ctx.set_source_surface(sm, x0, y0); ctx.paint_with_alpha(k * ease(prog(t, S[17], S[17] + 0.5))); sm.finish()
        if S[18] <= t < S[18] + 0.5:
            sm = gq.surface(MAP_AI); ctx.set_source_surface(sm, x0, y0); ctx.paint_with_alpha(k * ease(prog(t, S[18], S[18] + 0.5))); sm.finish()
        ka = ease(prog(t, S[17] + 0.3, S[17] + 0.8)) * k
        if ka > 0:
            card(ctx, 90, 720 - 0, 330, 150, "ACUERDOS ARTEMIS", "75+", BLUE, ka, "países · liderado por EE.UU.", 52)
            if t > S[17] + 5.0:
                axy = map_xy(-64, -36, x0, y0); ke = ease(prog(t, S[17] + 5.0, S[17] + 5.5)) * k
                glow(ctx, axy[0], axy[1], 0, 40, (1, 0.85, 0.4), 0.9 * ke); chip(ctx, "ARGENTINA · 2023", axy[0] + 40, axy[1] + 30, 24, YELLOW, alpha=ke, anchor="l")
        kb = ease(prog(t, S[18] + 0.3, S[18] + 0.8)) * k
        if kb > 0:
            card(ctx, 1500, 720, 330, 150, "ILRS", "China + Rusia", CRED, kb, "+ socios en Asia, África y América", 40)
            if t > S[18] + 5.0:
                ke = ease(prog(t, S[18] + 5.0, S[18] + 5.5)) * k
                for nm, lon, lat in (("VENEZUELA", -66, 7), ("NICARAGUA", -85, 13)):
                    p = map_xy(lon, lat, x0, y0); glow(ctx, p[0], p[1], 0, 30, (1, 0.4, 0.35), 0.9 * ke)
                    chip(ctx, nm, p[0] - 20, p[1] - 34 if nm == "NICARAGUA" else p[1] + 30, 22, CRED, fg=(1, 1, 1), alpha=ke, anchor="r")
        if t > S[17] + 0.5: text(ctx, "Mapa: algunos de los firmantes", x0 + MAPW, y0 - 14, 20, (0.7, 0.75, 0.9, 0.8 * k), anchor="r", font=gq.FONT2, shadow=False)
    # ================= J: versus + closing (L19-L20)
    if S[19] - 0.3 <= t < S[21] + 0.3:
        k = ease(prog(t, S[19], S[19] + 0.6)) * (1 - ease(prog(t, S[21] - 0.3, S[21] + 0.3)))
        section(ctx, "7 · ¿QUIÉN LLEGA PRIMERO?", t, S[19], S[21] + 0.3)
        if t < S[20] + 0.3:
            kk = k * (1 - ease(prog(t, S[20] - 0.3, S[20] + 0.3)))
            for side, (x, col, nm, pts, at) in enumerate(((260, BLUE, "ESTADOS UNIDOS", ["Experiencia (Apolo, Artemis II)", "Industria privada: SpaceX, Blue Origin", "Alunizaje previsto: 2028"], S[19] + 4.0),
                                                           (1000, CRED, "CHINA", ["Plan propio, paso a paso", "Larga Marcha 10 · Mengzhou · Lanyue", "Objetivo: antes de 2030"], S[19] + 9.0))):
                kc = eout(prog(t, at, at + 0.5)) * kk
                if kc <= 0: continue
                gq.rrect(ctx, x, 230, 660, 460, 30); ctx.set_source_rgba(1, 1, 1, 0.06 * kc); ctx.fill_preserve(); ctx.set_source_rgba(*col, 0.7 * kc); ctx.set_line_width(4); ctx.stroke()
                text(ctx, nm, x + 330, 320, 56, (*col, kc))
                for j, p in enumerate(pts):
                    text(ctx, "•  " + p, x + 60, 430 + j * 80, 30, (1, 1, 1, kc), anchor="l", font=gq.FONT2, shadow=False)
            title(ctx, "TODAVÍA NADIE LO SABE", t, S[19] + 1.5, S[20], YELLOW, 60, 140)
        else:
            kk = ease(prog(t, S[20], S[20] + 0.8)) * k
            MB.paint(ctx, W / 2, 1180, kk, 1.6)
            title(ctx, "LA LUNA:", t, S[20] + 0.3, S[21] + 0.3, WHITE, 70, 260)
            title(ctx, "TERRITORIO EN DISPUTA", t, S[20] + 4.0, S[21] + 0.3, YELLOW, 90, 380)
    # ================= K: end card
    if t >= S[21] - 0.2:
        k = eout(prog(t, S[21], S[21] + 0.5))
        ctx.save(); ctx.set_source_rgba(0.02, 0.03, 0.07, 0.9 * k); ctx.paint(); ctx.restore()
        D = 420; sc = 0.7 + 0.3 * k
        glow(ctx, W / 2, 400, D * 0.3, D * 0.8, (0.2, 0.8, 1), 0.35 * k)
        ctx.save(); ctx.translate(W / 2, 400); ctx.scale(sc, sc); ctx.rotate(0.04 * (t - S[21])); ctx.set_source_surface(gq.logo_surface(D), -D / 2, -D / 2); ctx.paint_with_alpha(k); ctx.restore()
        gq.wordmark(ctx, W / 2, 720, 96, k)
        kb = eout(prog(t, S[21] + 1.0, S[21] + 1.4))
        if kb > 0:
            gq.rrect(ctx, W / 2 - 170, 800, 340, 76, 38); ctx.set_source_rgba(0.9, 0.15, 0.15, kb); ctx.fill()
            text(ctx, "SUSCRIBITE", W / 2, 852, 38, (1, 1, 1, kb), shadow=False)
    caps.draw(ctx, t, W)
    fo = min(prog(t, 0, 0.5), 1 - prog(t, TOTAL - 0.8, TOTAL))
    if fo < 1:
        ctx.identity_matrix(); ctx.set_source_rgba(0, 0, 0, 1 - fo); ctx.paint()
    sf.flush(); return arr

if __name__ == "__main__":
    mode = sys.argv[1]
    bounds = [0] + S[1:] + [TOTAL]
    if mode == "stills":
        ts = [float(x) for x in sys.argv[2:]]
        ims = [cv2.resize(frame(tt)[..., :3], (640, 360)) for tt in ts]
        while len(ims) % 3: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.path.join(OUT, "sheet.jpg"), np.vstack([np.hstack(ims[i:i + 3]) for i in range(0, len(ims), 3)]))
        print([round(x, 2) for x in S], round(TOTAL, 2))
    elif mode == "render":
        only = set(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 else None
        files = gq.render(frame, W, H, TOTAL, bounds, OUT, "long", only=only)
    elif mode == "final":
        files = [os.path.join(OUT, "scenes", f"s{i:02d}.mp4") for i in range(len(bounds) - 1)]
        gq.mix_audio(tl, os.path.join(OUT, "aud"), os.path.join(OUT, "mix.wav"), music_level=0.7, mood="epic",
                     sfx=[("whoosh", 0.2, 0.2), ("boom", S[1] + 4.6, 0.35), ("whoosh", S[3] - 0.3, 0.2), ("ding", S[5] + 2.0, 0.15), ("whoosh", S[8] - 0.3, 0.2),
                          ("whoosh", S[11] - 0.3, 0.2), ("ding", S[12] + 4.0, 0.12), ("whoosh", S[16] - 0.3, 0.2), ("boom", S[20] + 4.0, 0.3), ("ding", S[21], 0.2)], seed=7)
        gq.assemble(files, os.path.join(OUT, "mix.wav"), os.path.join(OUT, "GeoQuark - La nueva carrera a la Luna.mp4"))
        print("done", TOTAL)
