#!/usr/bin/env python3
"""Revisión semanal: ranking de reels por red a partir de lo que devuelve Windsor.

Uso:  python3 tools/semana.py stats/<fecha>
La carpeta tiene que tener instagram.json, facebook.json y youtube.json tal como
los guarda get_data (con `_save_result_to_file`). Campos que hay que pedir:
  instagram: media_id, timestamp, media_caption, media_reach, media_views,
             media_reel_avg_watch_time, media_reel_skip_rate, media_like_count,
             media_comments_count, media_saved, media_shares
  facebook_organic: video_post_id, post_created_time, reels_description,
             fb_reels_total_plays, post_video_avg_time_watched, post_video_followers,
             post_video_social_actions_comment, post_video_social_actions_share
  youtube: video, video_title, published_at, video_length, video_view_count,
             estimated_minutes_watched, average_view_duration,
             average_view_percentage, subscribers_gained
Imprime: tabla por reel (IG y FB emparejados por orden de publicación), los 3
mejores y peores, y la relación entre "skip rate"/tiempo medio y las vistas.
Las horas se muestran en hora Argentina (UTC-3).
"""
import json, sys, math, statistics as st
from pathlib import Path


def load(p):
    return json.load(open(p))["data"]


def corr(a, b):
    if len(a) < 3:
        return float("nan")
    ma, mb = st.mean(a), st.mean(b)
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / den if den else float("nan")


def arg(ts):
    h = (int(ts[11:13]) - 3) % 24
    return ts[5:10], h


def main(d):
    d = Path(d)
    ig = sorted(load(d / "instagram.json"), key=lambda r: r["timestamp"])
    fb = sorted(load(d / "facebook.json"), key=lambda r: r["post_created_time"])
    rows = []
    for a in ig:
        cap = (a.get("media_caption") or "").split("\n")[0][:48]
        # emparejar con el reel de FB publicado a menos de 10 min
        b = next((x for x in fb if abs(_mins(x["post_created_time"]) - _mins(a["timestamp"])) < 10), {})
        day, h = arg(a["timestamp"])
        from datetime import datetime, timedelta, timezone
        full = datetime.fromisoformat(a["timestamp"].replace("+0000", "+00:00")).astimezone(timezone(timedelta(hours=-3))).date().isoformat()
        rows.append(dict(t=cap, d=day, h=h, full=full, igv=a.get("media_views") or 0,
                         igw=(a.get("media_reel_avg_watch_time") or 0) / 1000,
                         sk=a.get("media_reel_skip_rate") or 0, lk=a.get("media_like_count") or 0,
                         fbv=b.get("fb_reels_total_plays") or 0,
                         fbw=(b.get("post_video_avg_time_watched") or 0) / 1000,
                         fbf=b.get("post_video_followers") or 0))
    print(f"{'día':5} {'h':>2}  {'IG vistas':>9} {'IG s':>5} {'skip':>5} {'likes':>5} | {'FB plays':>8} {'FB s':>5} {'seg':>3}  reel")
    for r in rows:
        print(f"{r['d']} {r['h']:02d}  {r['igv']:9d} {r['igw']:5.1f} {r['sk']:5.2f} {r['lk']:5d} | {r['fbv']:8d} {r['fbw']:5.1f} {r['fbf']:3d}  {r['t']}")
    ok = [r for r in rows if r['igw'] < 100]  # descarta lecturas rotas
    score = lambda r: r['igv'] + r['fbv']
    s = sorted(ok, key=score, reverse=True)
    print("\nTOP 3:", *[f"{r['t']} ({r['igv']} IG / {r['fbv']} FB)" for r in s[:3]], sep="\n  ")
    print("BOTTOM 3:", *[f"{r['t']} ({r['igv']} IG / {r['fbv']} FB)" for r in s[-3:]], sep="\n  ")
    print(f"\ncorrelación skip rate ~ vistas IG: {corr([r['sk'] for r in ok], [r['igv'] for r in ok]):+.2f}")
    print(f"correlación tiempo medio ~ vistas IG: {corr([r['igw'] for r in ok], [r['igv'] for r in ok]):+.2f}")
    print(f"correlación tiempo medio ~ plays FB: {corr([r['fbw'] for r in ok], [r['fbv'] for r in ok]):+.2f}")
    # --- semana vs. semana anterior (por fecha de publicación, hora Argentina) ---
    # La carpeta se llama como el día de la revisión; ese día no cuenta (reels muy nuevos).
    from datetime import date, timedelta
    try:
        hoy = date.fromisoformat(d.name)
        def wk(r):
            f = date.fromisoformat(r["full"])
            k = (hoy - f).days
            return "esta" if 1 <= k <= 7 else ("anterior" if 8 <= k <= 14 else None)
        print("\nSEMANA (7 días hasta ayer) vs. ANTERIOR — medianas por reel")
        for w in ("esta", "anterior"):
            rs = [r for r in rows if wk(r) == w]
            if rs:
                print(f"  {w:9} {len(rs):2d} reels · IG mediana {st.median(r['igv'] for r in rs):6.0f} "
                      f"(≥1.000: {sum(r['igv'] >= 1000 for r in rs)}) · FB mediana {st.median(r['fbv'] for r in rs):6.0f} "
                      f"· seguidores FB por reels {sum(r['fbf'] for r in rs)}")
        # región: el público responde a Cono Sur (Chile/Argentina/Bolivia...) más que a Centroamérica
        reg = {"cono sur": ["chile", "argentin", "bolivia", "uruguay", "malvinas", "paraguay", "patagonia", "brasil"],
               "andes/centro": ["ecuador", "perú", "peru", "colombia", "nicaragua", "costa rica", "guatemala", "belice", "venezuela", "esequibo", "cuba", "panamá"]}
        rs = [r for r in rows if wk(r) in ("esta", "anterior")]
        for k, ws in reg.items():
            g = [r for r in rs if any(x in r["t"].lower() for x in ws)]
            if g:
                print(f"  tema {k:12} {len(g):2d} reels · IG mediana {st.median(r['igv'] for r in g):6.0f} · FB mediana {st.median(r['fbv'] for r in g):6.0f}")
    except ValueError:
        pass
    p = d / "youtube.json"
    if p.exists():
        yt = load(p)
        sh = [v for v in yt if _secs(v["video_length"]) < 180]
        lo = [v for v in yt if _secs(v["video_length"]) >= 180]
        print(f"\nYouTube: {len(sh)} Shorts = {sum(v['video_view_count'] for v in sh)} vistas · "
              f"{len(lo)} largos = {sum(v['video_view_count'] for v in lo)} vistas, "
              f"{sum(v.get('estimated_minutes_watched') or 0 for v in lo)} min vistos")
        for v in sorted(lo, key=lambda v: v["published_at"]):
            print(f"  largo {v['published_at'][:10]} {v['video_view_count']:5d} vistas  {v['video_title'][:60]}")


def _mins(ts):
    from datetime import datetime
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).timestamp() / 60


def _secs(l):
    h, m, s = (int(x) for x in l.split(":"))
    return h * 3600 + m * 60 + s


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else sorted(Path("stats").iterdir())[-1])
