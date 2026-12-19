/**
 * ════════════════════════════════════════════════════════════════════
 *  GeoQuark · Piloto automático en Google Apps Script (gratis, sin Claude)
 * ════════════════════════════════════════════════════════════════════
 *
 *  Qué hace, todos los días y solo:
 *   • 10:00  Sube a YouTube los Shorts que faltan (hasta ~6 por día, el cupo gratis
 *            de la API) y los programa en horarios separados. Te avisa por mail.
 *   • 15:00  Reintento silencioso: si a la mañana algo falló, prueba de nuevo.
 *   • 22:50  Informe diario: YouTube, Instagram y Facebook, mejores y peores videos,
 *            cola de Shorts y camino a la monetización.
 *
 *  INSTALACIÓN (una sola vez, en la cuenta geoquarkx@gmail.com):
 *   1. Pegá este código reemplazando todo y guardá (💾).
 *   2. A la izquierda, "Servicios" (+): agregá "YouTube Data API v3" y "YouTube Analytics API".
 *   3. Para Instagram y Facebook: pegá tu API key de Windsor.ai en WINDSOR_KEY (acá abajo).
 *      (onboard.windsor.ai → arriba a la derecha / sección API → copiar la clave).
 *   4. Arriba elegí la función "instalar" y tocá ▶ Ejecutar. Aceptá los permisos.
 *      Te llega un mail "GeoQuark · Instalación" diciendo qué anda y qué falta.
 *   ¡Listo! No hay que tocar nada más.
 *
 *  Funciones que podés ejecutar a mano cuando quieras:
 *   • subirTodos      → sube ya todos los Shorts pendientes que entren en el cupo de hoy
 *                       (los atrasados se publican al instante; los de ayer/hoy quedan programados).
 *   • informeAhora    → te manda el informe en este momento.
 *   • diagnostico     → te manda un mail con el estado de todo.
 *   • pausar          → apaga todo lo automático (instalar lo vuelve a prender).
 */

// ─────────────────────────────── CONFIGURACIÓN ───────────────────────────────
const CONFIG = {
  EMAIL: 'Baltasarmcaspani@gmail.com',     // adónde llegan los avisos y el informe
  WINDSOR_KEY: '',                          // ← pegá acá tu API key de Windsor.ai (entre las comillas)
  REPO_RAW: 'https://raw.githubusercontent.com/geoquarkx-source/geoquark-videos/main/',
  TZ: 'America/Argentina/Buenos_Aires',
  HORAS_PUBLICACION: [12, 14, 17, 19, 21, 22], // horarios en que se publican los Shorts
  MAX_SUBIDAS_DIA: 6,                       // ~6 entran en el cupo gratis (10.000 unidades)
  CATEGORIA_YT: '27',                       // Educación
  TAGS: ['geoquark', 'shorts', 'geopolitica', 'ciencia', 'tecnologia', 'latinoamerica'],
  IG_CUENTA: '17841467897511839',
  FB_PAGINA: '1528206300373932',
};

// ═══════════════════════════════ INSTALACIÓN ═══════════════════════════════
function instalar() {
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('shortsDelDia').timeBased().everyDays(1).atHour(10).nearMinute(5).inTimezone(CONFIG.TZ).create();
  ScriptApp.newTrigger('reintentoShorts').timeBased().everyDays(1).atHour(15).nearMinute(5).inTimezone(CONFIG.TZ).create();
  ScriptApp.newTrigger('informeDiario').timeBased().everyDays(1).atHour(22).nearMinute(50).inTimezone(CONFIG.TZ).create();
  diagnostico('GeoQuark · Instalación ✅');
}

function pausar() {
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  enviar_('GeoQuark · Automático pausado ⏸️', '<p>Se apagaron las tareas automáticas. Ejecutá <b>instalar</b> para prenderlas de nuevo.</p>');
}

function diagnostico(asunto) {
  const filas = [];
  const ok = (n, f) => { try { const r = f(); filas.push(['✅', n, r || 'OK']); } catch (e) { filas.push(['❌', n, String(e.message || e)]); } };
  ok('YouTube (canal)', () => { const c = canal_(); return c.snippet.title + ' · ' + fmt_(c.statistics.subscriberCount) + ' suscriptores'; });
  ok('YouTube Analytics', () => { analytics_('estimatedMinutesWatched', 30); return 'OK'; });
  ok('Lista de Shorts (GitHub)', () => listaShorts_().length + ' Shorts en la lista');
  ok('Shorts pendientes', () => pendientes_().length + ' por subir');
  ok('Instagram (Windsor)', () => { if (!windsorKey_()) throw new Error('falta la API key de Windsor (WINDSOR_KEY)'); const d = windsor_('instagram', ['followers_count'], 'last_3dT'); if (!d) throw new Error('Windsor no devolvió datos (¿clave correcta?)'); return fmt_(d[0].followers_count) + ' seguidores'; });
  ok('Facebook (Windsor)', () => { if (!windsorKey_()) throw new Error('falta la API key de Windsor (WINDSOR_KEY)'); const d = windsor_('facebook_organic', ['page_follows'], 'last_3dT'); if (!d) throw new Error('Windsor no devolvió datos (¿clave correcta?)'); return fmt_(d[0].page_follows) + ' seguidores'; });
  const trig = ScriptApp.getProjectTriggers().map(t => t.getHandlerFunction());
  filas.push([trig.length ? '✅' : '⚠️', 'Automático', trig.length ? 'Activo: ' + trig.join(', ') : 'Apagado: ejecutá "instalar"']);
  enviar_(asunto || 'GeoQuark · Diagnóstico', '<h2>Estado de GeoQuark</h2>' + tabla_(['', 'Parte', 'Estado'], filas));
}

// ═══════════════════════════════ SHORTS ═══════════════════════════════
function shortsDelDia() { correrSubida_(CONFIG.MAX_SUBIDAS_DIA, true); }
function reintentoShorts() { correrSubida_(CONFIG.MAX_SUBIDAS_DIA, false); } // avisa solo si subió algo o falló
function subirTodos() { correrSubida_(100, true); }

function correrSubida_(max, avisarSiempre) {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(5000)) return;                 // evita dos subidas a la vez
  try {
    const r = subirShorts_(max);
    if (r.hechos.length || r.errores.length || (avisarSiempre && r.pendientes)) {
      let html = '<h2>GeoQuark · Shorts programados en YouTube (' + r.hechos.length + ')</h2>';
      html += r.hechos.length ? tabla_(['Short', 'Se publica', 'Link'], r.hechos.map(h => [esc_(h.titulo), h.cuando, '<a href="' + h.url + '">ver</a>'])) : '<p>Hoy no se subió ninguno.</p>';
      if (r.cupo) html += '<p>⏳ Se terminó el cupo diario de YouTube. Quedan <b>' + r.restan + '</b> pendientes: se suben solos en los próximos días.</p>';
      else if (r.restan) html += '<p>Quedan <b>' + r.restan + '</b> pendientes para mañana.</p>';
      else html += '<p>🎉 No queda ningún Short pendiente.</p>';
      if (r.errores.length) html += '<h3>Errores</h3><ul>' + r.errores.map(e => '<li>' + esc_(e) + '</li>').join('') + '</ul>';
      html += '<p style="color:#888">No tenés que hacer nada: todo se publica solo.</p>';
      enviar_('GeoQuark · ' + r.hechos.length + ' Shorts programados' + (r.errores.length ? ' (con errores)' : ''), html);
    }
  } catch (e) {
    enviar_('GeoQuark · ❌ Falló la subida de Shorts', '<p>' + esc_(String(e)) + '</p><p>Se reintenta solo más tarde. Si se repite, mandale este mail a Claude.</p>');
  } finally { lock.releaseLock(); }
}

function subirShorts_(max) {
  const pend = pendientes_();
  const res = { hechos: [], errores: [], cupo: false, pendientes: pend.length, restan: pend.length };
  if (!pend.length) return res;
  // Atrasados (reels de antes de ayer que nunca se subieron): se publican YA, sin esperar.
  // Los nuevos (de ayer y de hoy): se programan en los horarios de CONFIG.HORAS_PUBLICACION.
  const limite = Utilities.formatDate(new Date(Date.now() - 864e5), CONFIG.TZ, 'yyyy-MM-dd');
  const atrasado = v => String(v.fecha) < limite;
  pend.sort((a, b) => (atrasado(b) - atrasado(a)));
  const horarios = proximosHorarios_(Math.min(max, pend.filter(v => !atrasado(v)).length));
  let nProg = 0;
  for (let i = 0; i < pend.length && res.hechos.length < max; i++) {
    const v = pend[i], ya = atrasado(v), cuando = ya ? new Date() : horarios[nProg++];
    try {
      const blob = UrlFetchApp.fetch(CONFIG.REPO_RAW + encodeURI(v.mp4)).getBlob().setContentType('video/mp4');
      const r = YouTube.Videos.insert({
        snippet: { title: v.titulo.slice(0, 100), description: v.descripcion || '', categoryId: CONFIG.CATEGORIA_YT,
                   tags: CONFIG.TAGS, defaultLanguage: 'es', defaultAudioLanguage: 'es' },
        status: ya ? { privacyStatus: 'public', selfDeclaredMadeForKids: false, containsSyntheticMedia: true }
                   : { privacyStatus: 'private', publishAt: cuando.toISOString(), selfDeclaredMadeForKids: false, containsSyntheticMedia: true }
      }, 'snippet,status', blob);
      if (v.miniatura) { try { YouTube.Thumbnails.set(r.id, UrlFetchApp.fetch(CONFIG.REPO_RAW + encodeURI(v.miniatura)).getBlob()); } catch (e) { /* la miniatura pide canal verificado; no es grave */ } }
      res.hechos.push({ titulo: v.titulo, cuando: ya ? 'ya publicado' : Utilities.formatDate(cuando, CONFIG.TZ, 'EEE dd/MM HH:mm'), url: 'https://youtu.be/' + r.id });
      registrar_('subido', v.titulo + ' → ' + r.id);
    } catch (e) {
      const m = String(e.message || e);
      if (/quota|exceeded|uploadLimit/i.test(m)) { res.cupo = true; break; }
      res.errores.push(v.titulo + ': ' + m);
    }
  }
  res.restan = pend.length - res.hechos.length;
  return res;
}

function listaShorts_() {
  return JSON.parse(UrlFetchApp.fetch(CONFIG.REPO_RAW + 'videos/shorts/index.json?t=' + Date.now()).getContentText());
}

function pendientes_() {
  const subidos = titulosCanal_();
  return listaShorts_().filter(v => !yaSubido_(v, subidos))
    .sort((a, b) => ((b.prioridad || 0) - (a.prioridad || 0)) || (a.fecha < b.fecha ? 1 : -1)); // más prioridad y más nuevos primero
}

// Próximos horarios libres: después del último Short ya programado en el canal, en CONFIG.HORAS_PUBLICACION.
function proximosHorarios_(n) {
  const out = [], ahora = Date.now();
  let desde = Math.max(ahora + 30 * 60 * 1000, ultimoProgramado_() + 60 * 1000);
  for (let d = 0; out.length < n && d < 30; d++) {
    const f = Utilities.formatDate(new Date(ahora + d * 864e5), CONFIG.TZ, 'yyyy-MM-dd');
    CONFIG.HORAS_PUBLICACION.forEach(h => {
      const t = new Date(f + 'T' + ('0' + h).slice(-2) + ':00:00-03:00');
      if (out.length < n && t.getTime() > desde) { out.push(t); desde = t.getTime(); }
    });
  }
  return out;
}

function ultimoProgramado_() {
  const ids = idsSubidos_(50); let max = 0;
  if (ids.length) YouTube.Videos.list('status', { id: ids.join(',') }).items.forEach(v => {
    if (v.status.publishAt) max = Math.max(max, new Date(v.status.publishAt).getTime());
  });
  return max;
}

// ═══════════════════════════════ YOUTUBE ═══════════════════════════════
let _canal = null;
function canal_() { return _canal || (_canal = YouTube.Channels.list('snippet,statistics,contentDetails', { mine: true }).items[0]); }

function idsSubidos_(limite) {
  const ids = []; let tok = '';
  do {
    const r = YouTube.PlaylistItems.list('contentDetails', { playlistId: canal_().contentDetails.relatedPlaylists.uploads, maxResults: 50, pageToken: tok });
    r.items.forEach(it => ids.push(it.contentDetails.videoId)); tok = r.nextPageToken || '';
  } while (tok && ids.length < (limite || 500));
  return ids;
}

function titulosCanal_() {
  const out = []; let tok = '';
  do {
    const r = YouTube.PlaylistItems.list('snippet', { playlistId: canal_().contentDetails.relatedPlaylists.uploads, maxResults: 50, pageToken: tok });
    r.items.forEach(it => out.push(norm_(it.snippet.title))); tok = r.nextPageToken || '';
  } while (tok && out.length < 1000);
  return out;
}

function yaSubido_(v, subidos) {
  const a = norm_(v.titulo), b = norm_(String(v.mp4).split('/').pop().replace(/\.mp4$/, ''));
  return subidos.some(s => s && (s === a || s === b || parecido_(s, a) > 0.7 || parecido_(s, b) > 0.7));
}

function videosCanal_() {
  const ids = idsSubidos_(300), out = [];
  for (let i = 0; i < ids.length; i += 50)
    YouTube.Videos.list('snippet,statistics,contentDetails,status', { id: ids.slice(i, i + 50).join(',') }).items.forEach(v => out.push({
      titulo: v.snippet.title, fecha: v.snippet.publishedAt, vistas: +(v.statistics.viewCount || 0), likes: +(v.statistics.likeCount || 0),
      coment: +(v.statistics.commentCount || 0), seg: dur_(v.contentDetails.duration), programado: v.status.publishAt || null, url: 'https://youtu.be/' + v.id }));
  return out;
}

function analytics_(metrics, dias, dims) {
  const fin = Utilities.formatDate(new Date(), CONFIG.TZ, 'yyyy-MM-dd');
  const ini = Utilities.formatDate(new Date(Date.now() - dias * 864e5), CONFIG.TZ, 'yyyy-MM-dd');
  const q = { ids: 'channel==MINE', startDate: ini, endDate: fin, metrics: metrics };
  if (dims) q.dimensions = dims;
  return YouTubeAnalytics.Reports.query(q).rows || [];
}

function statsYouTube_() {
  const c = canal_(), s = { subs: +c.statistics.subscriberCount, vistas: +c.statistics.viewCount, horas: null, shorts90: null, vistas7: null, subs7: null, videos: [] };
  s.videos = videosCanal_();
  try { const r = analytics_('estimatedMinutesWatched', 365); s.horas = r.length ? Math.round(r[0][0] / 60) : 0; } catch (e) { s.errAnalytics = String(e.message || e); }
  try { const r = analytics_('views,subscribersGained', 7); s.vistas7 = r.length ? r[0][0] : 0; s.subs7 = r.length ? r[0][1] : 0; } catch (e) {}
  try {
    s.shorts90 = 0; analytics_('views', 90, 'creatorContentType').forEach(r => { if (/short/i.test(r[0])) s.shorts90 += +r[1]; });
  } catch (e) { s.shorts90 = s.videos.filter(v => v.seg <= 180 && Date.now() - new Date(v.fecha) < 90 * 864e5).reduce((a, v) => a + v.vistas, 0); s.shortsEstimado = true; }
  return s;
}

// ═══════════════════════════════ INSTAGRAM / FACEBOOK (Windsor) ═══════════════════════════════
function windsorKey_() { return CONFIG.WINDSOR_KEY || PropertiesService.getScriptProperties().getProperty('WINDSOR_KEY'); }

function windsor_(conector, campos, preset) {
  const key = windsorKey_(); if (!key) return null;
  const url = 'https://connectors.windsor.ai/' + conector + '?api_key=' + encodeURIComponent(key) +
    '&date_preset=' + preset + '&fields=' + campos.join(',');
  for (let i = 0; i < 2; i++) {
    try {
      const r = UrlFetchApp.fetch(url, { muteHttpExceptions: true });
      if (r.getResponseCode() === 200) { const j = JSON.parse(r.getContentText()); if (j.data && j.data.length) return j.data; }
      Logger.log('Windsor ' + conector + ' ' + r.getResponseCode() + ': ' + r.getContentText().slice(0, 300));
    } catch (e) { Logger.log('Windsor ' + e); }
    Utilities.sleep(3000);
  }
  return null;
}

function statsInstagram_() {
  const f = windsor_('instagram', ['followers_count'], 'last_3dT');
  const m = windsor_('instagram', ['timestamp', 'media_caption', 'media_views', 'media_reach', 'media_like_count', 'media_comments_count', 'media_saved', 'media_shares', 'media_permalink'], 'last_30dT');
  if (!f && !m) return null;
  const reels = (m || []).filter(x => x.media_views != null).map(x => ({
    titulo: primeraLinea_(x.media_caption), fecha: x.timestamp, vistas: +x.media_views || 0, alcance: +x.media_reach || 0,
    likes: +x.media_like_count || 0, coment: +x.media_comments_count || 0, guard: +x.media_saved || 0, compart: +x.media_shares || 0, url: x.media_permalink }));
  return { seguidores: f ? +f[0].followers_count : null, reels: reels };
}

function statsFacebook_() {
  const f = windsor_('facebook_organic', ['page_follows'], 'last_3dT');
  const r = windsor_('facebook_organic', ['reels_description', 'blue_reels_play_count', 'post_video_total_reactions'], 'last_30dT');
  if (!f && !r) return null;
  const reels = (r || []).filter(x => x.blue_reels_play_count != null).map(x => ({
    titulo: primeraLinea_(x.reels_description), vistas: +x.blue_reels_play_count || 0, likes: +x.post_video_total_reactions || 0 }));
  return { seguidores: f ? +f[0].page_follows : null, reels: reels };
}

// ═══════════════════════════════ INFORME DIARIO ═══════════════════════════════
function informeAhora() { informeDiario(); }

function informeDiario() {
  try { enviar_('GeoQuark · Informe del ' + Utilities.formatDate(new Date(), CONFIG.TZ, 'dd/MM'), armarInforme_()); }
  catch (e) { enviar_('GeoQuark · ❌ Falló el informe', '<p>' + esc_(String(e)) + '</p>'); }
}

function armarInforme_() {
  const hoy = Utilities.formatDate(new Date(), CONFIG.TZ, 'yyyy-MM-dd');
  const yt = statsYouTube_(), ig = statsInstagram_(), fb = statsFacebook_();
  let lista = []; try { lista = listaShorts_(); } catch (e) {}
  let pend = []; try { pend = pendientes_(); } catch (e) {}

  // historial para comparar con ayer y estimar ritmo
  const props = PropertiesService.getScriptProperties();
  const hist = JSON.parse(props.getProperty('HIST') || '[]');
  const ahora = { d: hoy, ytS: yt.subs, ytV: yt.vistas, ytH: yt.horas, ytSh: yt.shorts90, igS: ig && ig.seguidores, fbS: fb && fb.seguidores };
  const ant = hist.filter(h => h.d !== hoy).slice(-1)[0] || {};
  const semana = hist.filter(h => h.d !== hoy).slice(-7)[0] || null;
  const nuevo = hist.filter(h => h.d !== hoy); nuevo.push(ahora); props.setProperty('HIST', JSON.stringify(nuevo.slice(-60)));
  const dif = k => (ant[k] == null || ahora[k] == null) ? '' : ' <span style="color:' + (ahora[k] - ant[k] >= 0 ? '#1a7f37' : '#c00') + '">(' + (ahora[k] - ant[k] >= 0 ? '+' : '') + fmt_(ahora[k] - ant[k]) + ')</span>';
  const ritmo = k => { if (!semana || semana[k] == null || ahora[k] == null) return null; const dias = Math.max(1, (new Date(hoy) - new Date(semana.d)) / 864e5); return (ahora[k] - semana[k]) / dias; };
  const eta = (k, meta) => { const r = ritmo(k); if (ahora[k] == null) return ''; if (ahora[k] >= meta) return ' · ✅ meta cumplida'; if (!r || r <= 0) return ' · ritmo: todavía sin datos'; const d = Math.ceil((meta - ahora[k]) / r); return ' · a este ritmo (+' + fmt_(Math.round(r * 10) / 10) + '/día): ~' + (d > 730 ? 'más de 2 años' : d + ' días'); };
  const faltaW = windsorKey_() ? 'sin datos (Windsor no respondió)' : 'sin datos (falta WINDSOR_KEY)';

  let h = '<div style="font-family:Arial,sans-serif;max-width:680px">';
  h += '<h2 style="margin-bottom:4px">GeoQuark · Informe del ' + Utilities.formatDate(new Date(), CONFIG.TZ, 'dd/MM') + '</h2>';

  // Lo de hoy
  const deHoy = lista.filter(v => v.fecha === hoy);
  h += '<h3>🎬 Lo que salió hoy (' + deHoy.length + ' reels)</h3>' + (deHoy.length ? '<ul>' + deHoy.map(v => '<li>' + esc_(v.titulo.replace(/\s*#Shorts/i, '')) + '</li>').join('') + '</ul>' : '<p>Todavía no hay reels de hoy en la lista.</p>');

  // Números
  h += '<h3>📊 Números</h3>' + tabla_(['', 'Hoy', 'vs. ayer'], [
    ['YouTube suscriptores', fmt_(yt.subs), dif('ytS')],
    ['YouTube vistas totales', fmt_(yt.vistas), dif('ytV')],
    ['YouTube vistas últimos 7 días', fmt_(yt.vistas7), ''],
    ['YouTube horas vistas (12 meses)', yt.horas == null ? 'sin datos (agregá el servicio YouTube Analytics API)' : fmt_(yt.horas), dif('ytH')],
    ['Vistas de Shorts (90 días)' + (yt.shortsEstimado ? ' (estimado)' : ''), fmt_(yt.shorts90), dif('ytSh')],
    ['Instagram seguidores', ig && ig.seguidores != null ? fmt_(ig.seguidores) : faltaW, dif('igS')],
    ['Facebook seguidores', fb && fb.seguidores != null ? fmt_(fb.seguidores) : faltaW, dif('fbS')],
  ]);

  // Mejores y peores por red
  const bloque = (nombre, arr, cols, fila) => {
    if (!arr || !arr.length) return '';
    const s = arr.slice().sort((a, b) => b.vistas - a.vistas);
    let x = '<h4>' + nombre + ' · top 5 (últimos 30 días)</h4>' + tabla_(cols, s.slice(0, 5).map(fila));
    if (s.length >= 8) x += '<h4>' + nombre + ' · los 3 que menos anduvieron</h4>' + tabla_(cols, s.slice(-3).map(fila));
    return x;
  };
  h += '<h3>🏆 Qué anduvo mejor</h3>';
  h += bloque('Instagram', ig && ig.reels, ['Reel', 'Vistas', 'Likes', 'Guard.', 'Compart.'], r => [link_(r.titulo, r.url), fmt_(r.vistas), fmt_(r.likes), fmt_(r.guard), fmt_(r.compart)]);
  h += bloque('Facebook', fb && fb.reels, ['Reel', 'Reproducciones', 'Reacciones'], r => [esc_(r.titulo), fmt_(r.vistas), fmt_(r.likes)]);
  h += bloque('YouTube', yt.videos.filter(v => !v.programado || new Date(v.programado) < new Date()), ['Video', 'Vistas', 'Likes', 'Coment.'], r => [link_(r.titulo, r.url), fmt_(r.vistas), fmt_(r.likes), fmt_(r.coment)]);
  if (!ig) h += '<p>Instagram: ' + faltaW + '.</p>';
  if (!fb) h += '<p>Facebook: ' + faltaW + '.</p>';

  // Aprendizajes automáticos
  h += '<h3>💡 Qué nos dicen los números</h3><ul>' + aprendizajes_(ig, fb, yt).map(t => '<li>' + t + '</li>').join('') + '</ul>';

  // Cola de Shorts
  const prog = yt.videos.filter(v => v.programado && new Date(v.programado) > new Date());
  h += '<h3>📅 Shorts en YouTube</h3><p>Programados esperando publicarse: <b>' + prog.length + '</b> · Pendientes de subir: <b>' + pend.length + '</b>' +
    (pend.length ? ' (se suben solos, ~' + CONFIG.MAX_SUBIDAS_DIA + ' por día: listos en ' + Math.ceil(pend.length / CONFIG.MAX_SUBIDAS_DIA) + ' día/s)' : ' 🎉') + '</p>';

  // Monetización
  const pct = (a, b) => a == null ? '-' : Math.min(100, Math.round(a / b * 1000) / 10) + '%';
  h += '<h3>💰 Camino a la monetización</h3><ul>' +
    '<li><b>YouTube (primer nivel):</b> ' + fmt_(yt.subs) + '/500 suscriptores (' + pct(yt.subs, 500) + ')' + eta('ytS', 500) +
    '<br>y ' + fmt_(yt.horas) + '/3.000 horas (' + pct(yt.horas, 3000) + ') <i>o</i> ' + fmt_(yt.shorts90) + '/3.000.000 vistas de Shorts en 90 días (' + pct(yt.shorts90, 3e6) + ').</li>' +
    '<li><b>YouTube (completo, cobra por anuncios):</b> 1.000 suscriptores y 4.000 horas, o 10 M de vistas de Shorts.</li>' +
    '<li><b>Facebook (estrellas):</b> ' + (fb && fb.seguidores != null ? fmt_(fb.seguidores) + '/500 seguidores (' + pct(fb.seguidores, 500) + ')' + eta('fbS', 500) : faltaW) + '. La monetización por reproducciones llega por invitación de Meta.</li>' +
    '<li><b>Instagram:</b> no paga por vistas en Argentina; sirve para marcas cuando haya miles de seguidores. ' + (ig && ig.seguidores != null ? 'Hoy: ' + fmt_(ig.seguidores) + eta('igS', 1000) + ' (meta 1.000).' : faltaW) + '</li></ul>';

  h += '<p style="color:#888;font-size:12px">Informe automático de Google Apps Script. Los reels y el video largo los hace Claude; la revisión semanal de los domingos ajusta los temas y la calidad.</p></div>';
  return h;
}

function aprendizajes_(ig, fb, yt) {
  const t = [];
  const temas = { 'Geopolítica Latinoamérica': /argentin|chile|bolivia|colombia|per[uú]|malvinas|amazonas|venezuela|esequibo|paran|brasil|uruguay|paraguay|m[eé]xico|frontera/i,
                  'China / tecnología': /china|chip|robot|ia |inteligencia|cohete|starship|sat[eé]lite|fusi[oó]n|c[aá]mara/i,
                  'EE.UU. / mundo': /estados unidos|ee\.?uu|cuba|ormuz|ir[aá]n|groenlandia|rusia|taiw[aá]n|otan|panam/i,
                  'Ciencia / ¿qué pasaría si?': /pasar[ií]a|tierra|hielo|asteroide|agujero|luna|marte|terremoto|falla|oc[eé]ano/i };
  if (ig && ig.reels.length >= 4) {
    const prom = {};
    Object.keys(temas).forEach(k => { const r = ig.reels.filter(x => temas[k].test(x.titulo)); if (r.length) prom[k] = { v: r.reduce((a, x) => a + x.vistas, 0) / r.length, n: r.length }; });
    const orden = Object.keys(prom).sort((a, b) => prom[b].v - prom[a].v);
    if (orden.length) t.push('En Instagram, el tema que más rinde es <b>' + orden[0] + '</b> (promedio ' + fmt_(Math.round(prom[orden[0]].v)) + ' vistas en ' + prom[orden[0]].n + ' reels)' + (orden.length > 1 ? '; el que menos, <b>' + orden[orden.length - 1] + '</b> (' + fmt_(Math.round(prom[orden[orden.length - 1]].v)) + ').' : '.'));
    const vistas = ig.reels.reduce((a, x) => a + x.vistas, 0);
    if (ig.seguidores != null && vistas > 0) t.push('Instagram: ' + fmt_(vistas) + ' vistas en 30 días y ' + fmt_(ig.seguidores) + ' seguidores → ' + (ig.seguidores / vistas * 1000).toFixed(1) + ' seguidores cada 1.000 vistas. El objetivo es que el cierre con "seguí para la parte 2" lo suba.');
    const g = ig.reels.slice().sort((a, b) => (b.guard + b.compart) - (a.guard + a.compart))[0];
    if (g && (g.guard + g.compart) > 0) t.push('El reel más guardado y compartido fue <i>' + esc_(g.titulo) + '</i> (' + g.guard + ' guardados, ' + g.compart + ' compartidos): ese formato es el que más hace crecer.');
  }
  if (yt.vistas7 != null) t.push('YouTube: ' + fmt_(yt.vistas7) + ' vistas y ' + fmt_(yt.subs7) + ' suscriptores nuevos en los últimos 7 días.');
  if (!t.length) t.push('Todavía no hay suficientes datos para sacar conclusiones.');
  return t;
}

// ═══════════════════════════════ UTILIDADES ═══════════════════════════════
function enviar_(asunto, html) { MailApp.sendEmail({ to: CONFIG.EMAIL, subject: asunto, htmlBody: html, name: 'GeoQuark' }); }
function registrar_(tipo, txt) { Logger.log(tipo + ': ' + txt); }
function tabla_(cab, filas) {
  const td = 'style="border:1px solid #ddd;padding:6px 8px;vertical-align:top"';
  return '<table style="border-collapse:collapse;font-size:14px;margin:6px 0">' +
    (cab ? '<tr>' + cab.map(c => '<th ' + td.replace('"b', '"background:#f3f3f3;b') + '>' + c + '</th>').join('') + '</tr>' : '') +
    filas.map(f => '<tr>' + f.map(c => '<td ' + td + '>' + (c == null ? '-' : c) + '</td>').join('') + '</tr>').join('') + '</table>';
}
function link_(t, u) { return u ? '<a href="' + u + '">' + esc_(t) + '</a>' : esc_(t); }
function primeraLinea_(s) { const l = String(s || '').split('\n')[0].trim(); return l.length > 70 ? l.slice(0, 67) + '…' : l; }
function dur_(iso) { const m = String(iso).match(/PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/) || []; return (+m[1] || 0) * 3600 + (+m[2] || 0) * 60 + (+m[3] || 0); }
function parecido_(x, y) {
  const A = new Set(x.split(' ').filter(w => w.length > 2)), B = new Set(y.split(' ').filter(w => w.length > 2));
  if (!A.size || !B.size) return 0; let n = 0; A.forEach(w => { if (B.has(w)) n++; }); return n / Math.min(A.size, B.size);
}
function norm_(s) {
  return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .replace(/#shorts/g, '').replace(/[^a-z0-9ñ ]/g, ' ').replace(/\s+/g, ' ').trim();
}
function esc_(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
function fmt_(n) { return n == null || n === '' || isNaN(n) ? '-' : Number(n).toLocaleString('es-AR'); }

// Compatibilidad con los nombres viejos (si quedó algún disparador anterior)
function enviarShorts() { shortsDelDia(); }
function enviarInforme() { informeDiario(); }
function instalarHorario() { instalar(); }
function probarInforme() { informeDiario(); }
