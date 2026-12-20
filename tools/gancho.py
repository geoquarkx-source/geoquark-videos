#!/usr/bin/env python3
"""Hoja del gancho: los cuadros 0,1 · 1,0 · 2,0 · 3,0 s de un reel, uno al lado del otro,
con la checklist de la revisión semanal del 20/12 abajo.

Uso:  python3 tools/gancho.py videos/<reel>.mp4 [salida.png]
      python3 tools/gancho.py a.mp4 b.mp4 ... --comparar salida.png   (una fila por video)

Por qué: en Instagram lo que separa un reel de ~1.200 vistas de uno de ~200 es cuánta
gente lo saltea al principio (skip rate 0,30 contra 0,42). Antes de publicar, mirar esta
hoja como si fuera el celular: ¿en el cuadro 0 se entiende QUÉ PAÍS y QUÉ CONFLICTO?
"""
import subprocess, sys, tempfile, os

T = [0.1, 1.0, 2.0, 3.0]
CHECK = ["1 pais/lugar nombrado en el cartel", "2 conflicto o castigo en 5 palabras",
         "3 UN objeto protagonista grande", "4 nada de formulas ni texto chico",
         "5 sin 'PARTE 1' tapando el gancho"]


def strip(mp4, out, w=270, h=480):
    tmp = tempfile.mkdtemp()
    ins = []
    for i, t in enumerate(T):
        p = os.path.join(tmp, f"{i}.png")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", mp4, "-frames:v", "1",
                        "-vf", f"scale={w}:{h},drawtext=text='{t:.1f} s':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6",
                        p], check=True)
        ins += ["-i", p]
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", f"hstack={len(T)}", out], check=True)
    return out


def main(argv):
    if "--comparar" in argv:
        k = argv.index("--comparar")
        vids, out = argv[:k], argv[k + 1]
        tmp = tempfile.mkdtemp()
        rows = [strip(v, os.path.join(tmp, f"r{i}.png")) for i, v in enumerate(vids)]
        ins = sum((["-i", r] for r in rows), [])
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", f"vstack={len(rows)}", out], check=True)
    else:
        mp4 = argv[0]
        out = argv[1] if len(argv) > 1 else os.path.splitext(mp4)[0] + "-gancho.png"
        tmp = strip(mp4, tempfile.mktemp(suffix=".png"))
        l1, l2 = "  ·  ".join(CHECK[:3]), "  ·  ".join(CHECK[3:])
        dt = "drawtext=text='{}':x=10:y=h-{}:fontsize=17:fontcolor=black"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-vf",
                        "pad=iw:ih+70:0:0:white," + dt.format(l1, 60) + "," + dt.format(l2, 32),
                        out], check=True)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1:])
