/**
 * GeoQuark · Automatizaciones en Google Apps Script (no gastan créditos de Claude):
 *   - shortsDelDia(): 10:00. Si SUBIR_SOLO = true, SUBE los Shorts pendientes a YouTube (hasta 5 por día,
 *     programados a lo largo del día) y te avisa por mail. Si falla, te manda el mail de siempre para subirlos a mano.
 *   - enviarShorts(): mail con los Shorts que faltan subir (el modo "a mano").
 *   - enviarInforme(): 22:50, informe diario de estadísticas y camino a la monetización.
 *
 * Shorts:
 * No usa Claude: lee la lista de videos del repositorio de GitHub, se fija en tu canal
 * cuáles ya subiste y te manda por mail los que faltan, con el video, la miniatura,
 * el título, la descripción y un horario sugerido.
 *
 * Instalación (una sola vez):
 *  1. script.google.com → Nuevo proyecto → pegá este código (reemplazá todo).
 *  2. A la izquierda, "Servicios" (+) → YouTube Data API v3 → Agregar.
 *  3. Elegí la función "probar" arriba y tocá Ejecutar → aceptá los permisos con tu cuenta.
 *  4. Elegí "probarSubida" → Ejecutar: sube UN Short programado para dentro de 1 hora. Fijate en YouTube Studio
 *     que aparezca "Programado". Si dice "Bloqueado: privado", avisale a Claude (es un tema de verificación de Google).
 *  5. Elegí la función "instalarHorario" y tocá Ejecutar (programa todo para todos los días).
 *  6. (Informe) "Servicios" (+) → YouTube Analytics API → Agregar. Para incluir Instagram y Facebook:
 *     en onboard.windsor.ai copiá tu API key y en el script: Configuración del proyecto (⚙️) →
 *     Propiedades del script → Agregar → nombre WINDSOR_KEY, valor = tu clave. Probá con "probarInforme".
 */
const EMAIL = 'Baltasarmcaspani@gmail.com';
const RAW = 'https://raw.githubusercontent.com/geoquarkx-source/geoquark-videos/main/';
const PRIMERA_HORA = 11, ULTIMA_HORA = 22;
const SUBIR_SOLO = true;            // false = solo te manda el mail para subirlos a mano
const MAX_POR_DIA = 6;              // la API de YouTube permite ~6 subidas por día gratis (cupo de 10.000 unidades)
const HORAS_PUBLICACION = [12, 14, 17, 19, 21];

function shortsDelDia() {
  if (!SUBIR_SOLO) return enviarShorts();
  try { subirShorts_(MAX_POR_DIA, false); }
  catch (e) {
    MailApp.sendEmail(EMAIL, 'GeoQuark · No se pudieron subir solos los Shorts', 'Error: ' + e + '\n\nTe llega el mail para subirlos a mano.');
    enviarShorts();
  }
}

function probarSubida() { subirShorts_(1, true); }

// Sube TODOS los Shorts que faltan, hasta que se termine el cupo diario de YouTube (~6 por día).
// Los que no entran hoy los sigue subiendo solo shortsDelDia() los días siguientes.
function subirTodos() { subirShorts_(100, false); }

// Hora de publicación más tardía que ya está programada en el canal (para no pisar horarios)
function ultimoProgramado_() {
  const ch = YouTube.Channels.list('contentDetails', { mine: true }).items[0];
  const r = YouTube.PlaylistItems.list('contentDetails', { playlistId: ch.contentDetails.relatedPlaylists.uploads, maxResults: 50 });
  const ids = r.items.map(it => it.contentDetails.videoId);
  let max = 0;
  if (ids.length) YouTube.Videos.list('status', { id: ids.join(',') }).items.forEach(v => {
    if (v.status.publishAt) max = Math.max(max, new Date(v.status.publishAt).getTime());
  });
  return max;
}

function subirShorts_(cuantos, prueba) {
  const lista = JSON.parse(UrlFetchApp.fetch(RAW + 'videos/shorts/index.json?t=' + Date.now()).getContentText());
  const subidos = titulosEnYouTube_();
  const pend = lista.filter(v => !yaSubido_(v, subidos))
    .sort((a, b) => (b.prioridad - a.prioridad) || (b.fecha < a.fecha ? -1 : 1)).slice(0, cuantos);
  if (!pend.length) return;
  const ahora = new Date(), hechos = [], errores = [];
  let slot = 0, cupoAgotado = false;
  const desde = Math.max(ahora.getTime() + 20 * 60 * 1000, prueba ? 0 : ultimoProgramado_() + 60 * 1000);
  pend.forEach(v => {
    if (cupoAgotado) return;
    // horario: la próxima hora libre de HORAS_PUBLICACION (si ya pasaron todas, mañana)
    let cuando;
    if (prueba) cuando = new Date(ahora.getTime() + 60 * 60 * 1000);
    else {
      while (true) {
        const d = Math.floor(slot / HORAS_PUBLICACION.length), h = HORAS_PUBLICACION[slot % HORAS_PUBLICACION.length];
        const f = Utilities.formatDate(new Date(ahora.getTime() + d * 864e5), TZ, 'yyyy-MM-dd');
        cuando = new Date(f + 'T' + ('0' + h).slice(-2) + ':00:00-03:00'); slot++;
        if (cuando.getTime() > desde) break;
      }
    }
    try {
      const blob = UrlFetchApp.fetch(RAW + encodeURI(v.mp4)).getBlob().setContentType('video/mp4');
      const tit = v.titulo.length > 100 ? v.titulo.slice(0, 100) : v.titulo;
      const r = YouTube.Videos.insert({
        snippet: { title: tit, description: v.descripcion, categoryId: '27', defaultLanguage: 'es', defaultAudioLanguage: 'es',
                   tags: ['geoquark', 'shorts', 'geopolitica', 'ciencia'] },
        status: { privacyStatus: 'private', publishAt: cuando.toISOString(), selfDeclaredMadeForKids: false, containsSyntheticMedia: true }
      }, 'snippet,status', blob);
      try { YouTube.Thumbnails.set(v.miniatura ? r.id : null, UrlFetchApp.fetch(RAW + encodeURI(v.miniatura)).getBlob()); } catch (e) {}
      hechos.push('✅ ' + v.titulo + ' → ' + Utilities.formatDate(cuando, TZ, 'dd/MM HH:mm') + ' · https://youtu.be/' + r.id);
    } catch (e) {
      if (/quota/i.test(String(e))) { cupoAgotado = true; return; }
      errores.push('❌ ' + v.titulo + ': ' + e);
    }
  });
  MailApp.sendEmail(EMAIL, 'GeoQuark · Shorts programados en YouTube (' + hechos.length + ')',
    (hechos.join('\n') || 'Ninguno') +
    (cupoAgotado ? '\n\nSe terminó el cupo diario de YouTube: los que faltan se suben solos mañana a las 10.' : '') + (errores.length ? '\n\nErrores:\n' + errores.join('\n') : '') +
    '\n\nNo tenés que hacer nada. (Si en YouTube Studio aparecen "Bloqueados", avisale a Claude.)');
  if (!hechos.length && errores.length) throw new Error(errores[0]);
}

function enviarShorts() {
  const lista = JSON.parse(UrlFetchApp.fetch(RAW + 'videos/shorts/index.json?t=' + Date.now()).getContentText());
  const subidos = titulosEnYouTube_();
  const pendientes = lista.filter(v => !yaSubido_(v, subidos))
    .sort((a, b) => (b.prioridad - a.prioridad) || (b.fecha < a.fecha ? -1 : 1));
  if (!pendientes.length) {
    MailApp.sendEmail({ to: EMAIL, subject: 'GeoQuark · No hay Shorts pendientes 🎉', htmlBody: '<p>Todos los Shorts ya están en YouTube. ¡Bien ahí!</p>' });
    return;
  }
  const inline = {}; let html = '<h2>GeoQuark · Shorts para subir hoy (' + pendientes.length + ')</h2>' +
    '<p>En la app de YouTube: <b>+ → Subir video</b>, pegá el título y la descripción, ' +
    '<b>Visibilidad → Programar</b> a la hora sugerida, y marcá <b>No es para niños</b> y ' +
    '<b>Contenido alterado o sintético: Sí</b>. Para la miniatura, elegí el cuadro parecido a la imagen de abajo o subila desde el link.</p>';
  pendientes.forEach((v, i) => {
    const hora = horaSugerida_(i), mp4 = RAW + encodeURI(v.mp4), jpg = RAW + encodeURI(v.miniatura), key = 'img' + i;
    try { inline[key] = UrlFetchApp.fetch(jpg).getBlob().setName(key + '.jpg'); } catch (e) {}
    html += '<hr><h3>' + esc_(v.titulo.replace(/\s*#Shorts/i, '')) + '</h3>' +
      '<p>🕒 Programar: <b>' + hora + '</b> · <a href="' + mp4 + '">⬇️ Descargar video</a> · <a href="' + jpg + '">🖼️ Descargar miniatura</a></p>' +
      (inline[key] ? '<img src="cid:' + key + '" width="180" style="border-radius:8px">' : '') +
      '<p><b>Título:</b></p><pre style="white-space:pre-wrap;font-family:inherit;background:#f3f3f3;padding:8px">' + esc_(v.titulo) + '</pre>' +
      '<p><b>Descripción:</b></p><pre style="white-space:pre-wrap;font-family:inherit;background:#f3f3f3;padding:8px">' + esc_(v.descripcion) + '</pre>';
  });
  MailApp.sendEmail({ to: EMAIL, subject: 'GeoQuark · Shorts para programar hoy (' + pendientes.length + ')', htmlBody: html, inlineImages: inline });
}

function titulosEnYouTube_() {
  const out = [];
  const ch = YouTube.Channels.list('contentDetails', { mine: true });
  const up = ch.items[0].contentDetails.relatedPlaylists.uploads;
  let tok = '';
  do {
    const r = YouTube.PlaylistItems.list('snippet', { playlistId: up, maxResults: 50, pageToken: tok });
    r.items.forEach(it => out.push(norm_(it.snippet.title)));
    tok = r.nextPageToken || '';
  } while (tok && out.length < 500);
  return out;
}

function yaSubido_(v, subidos) {
  const a = norm_(v.titulo), b = norm_(v.mp4.split('/').pop().replace(/\.mp4$/, ''));
  return subidos.some(s => s && (s === a || s === b || parecido_(s, a) > 0.7));
}

function parecido_(x, y) {
  const A = new Set(x.split(' ').filter(w => w.length > 2)), B = new Set(y.split(' ').filter(w => w.length > 2));
  if (!A.size || !B.size) return 0;
  let n = 0; A.forEach(w => { if (B.has(w)) n++; });
  return n / Math.min(A.size, B.size);
}

function norm_(s) {
  return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .replace(/#shorts/g, '').replace(/[^a-z0-9ñ ]/g, ' ').replace(/\s+/g, ' ').trim();
}

function horaSugerida_(i) {
  const slots = ULTIMA_HORA - PRIMERA_HORA + 1, d = Math.floor(i / slots), h = PRIMERA_HORA + (i % slots);
  return (d ? 'mañana ' : 'hoy ') + h + ':00';
}

function esc_(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }

function probar() { enviarShorts(); }

function instalarHorario() {
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('shortsDelDia').timeBased().everyDays(1).atHour(10).inTimezone('America/Argentina/Buenos_Aires').create();
  ScriptApp.newTrigger('enviarInforme').timeBased().everyDays(1).atHour(22).nearMinute(50).inTimezone('America/Argentina/Buenos_Aires').create();
}

/* ======================= INFORME DIARIO ======================= */
const TZ = 'America/Argentina/Buenos_Aires';

function probarInforme() { enviarInforme(); }

function enviarInforme() {
  const props = PropertiesService.getScriptProperties();
  const prev = JSON.parse(props.getProperty('ULTIMO') || '{}');
  const hoy = Utilities.formatDate(new Date(), TZ, 'yyyy-MM-dd');
  const yt = statsYouTube_();
  const ig = windsor_('instagram', ['media_caption', 'media_views', 'media_like_count', 'media_comments_count', 'timestamp'], 'last_7dT');
  const igF = windsor_('instagram', ['followers_count'], 'last_3dT');
  const fb = windsor_('facebook_organic', ['reels_description', 'blue_reels_play_count', 'post_video_total_reactions'], 'last_7dT');
  const fbF = windsor_('facebook_organic', ['page_follows'], 'last_3dT');
  let reelsHoy = [];
  try { reelsHoy = JSON.parse(UrlFetchApp.fetch(RAW + 'videos/shorts/index.json?t=' + Date.now()).getContentText()).filter(v => v.fecha === hoy); } catch (e) {}

  const igFollowers = igF && igF[0] ? igF[0].followers_count : null, fbFollowers = fbF && fbF[0] ? fbF[0].page_follows : null;
  const ahora = { subs: yt.subs, ytViews: yt.views, horas: yt.horas, shorts90: yt.shorts90, ig: igFollowers, fb: fbFollowers };
  const dif = (k) => (prev[k] != null && ahora[k] != null) ? ' <span style="color:#2a7">(' + (ahora[k] - prev[k] >= 0 ? '+' : '') + fmt_(ahora[k] - prev[k]) + ')</span>' : '';
  const pct = (a, b) => b ? Math.min(100, a / b * 100).toFixed(a / b < 0.01 ? 2 : 1) + '%' : '-';

  let h = '<h2>GeoQuark · Informe del ' + Utilities.formatDate(new Date(), TZ, 'dd/MM') + '</h2>';
  h += '<h3>Lo que salió hoy</h3>' + (reelsHoy.length ? '<ul>' + reelsHoy.map(v => '<li>' + esc_(v.titulo.replace(/\s*#Shorts/i, '')) + '</li>').join('') + '</ul>' : '<p>(sin reels nuevos registrados hoy)</p>');
  h += '<h3>Números</h3><table border="1" cellpadding="6" style="border-collapse:collapse">' +
    '<tr><th></th><th>Hoy</th></tr>' +
    '<tr><td>YouTube suscriptores</td><td>' + fmt_(yt.subs) + dif('subs') + '</td></tr>' +
    '<tr><td>YouTube vistas totales</td><td>' + fmt_(yt.views) + dif('ytViews') + '</td></tr>' +
    '<tr><td>YouTube horas vistas (12 meses)</td><td>' + (yt.horas == null ? 'sin datos (falta agregar el servicio YouTube Analytics API)' : fmt_(yt.horas) + dif('horas')) + '</td></tr>' +
    '<tr><td>Vistas de Shorts (90 días)</td><td>' + (yt.shorts90 == null ? 'sin datos' : fmt_(yt.shorts90) + dif('shorts90')) + '</td></tr>' +
    '<tr><td>Instagram seguidores</td><td>' + (igFollowers == null ? 'sin datos (falta WINDSOR_KEY)' : fmt_(igFollowers) + dif('ig')) + '</td></tr>' +
    '<tr><td>Facebook seguidores</td><td>' + (fbFollowers == null ? 'sin datos (falta WINDSOR_KEY)' : fmt_(fbFollowers) + dif('fb')) + '</td></tr></table>';
  h += '<h3>Lo que mejor anduvo</h3>';
  h += '<p><b>YouTube</b></p><ol>' + yt.top.map(v => '<li>' + esc_(v.t) + ' — ' + fmt_(v.v) + ' vistas, ' + fmt_(v.l) + ' likes</li>').join('') + '</ol>';
  if (ig) h += '<p><b>Instagram (7 días)</b></p><ol>' + ig.filter(r => r.media_caption).sort((a, b) => b.media_views - a.media_views).slice(0, 5).map(r => '<li>' + esc_(r.media_caption.split('\n')[0].slice(0, 80)) + ' — ' + fmt_(r.media_views) + ' vistas, ' + fmt_(r.media_like_count) + ' likes</li>').join('') + '</ol>';
  if (fb) h += '<p><b>Facebook (7 días)</b></p><ol>' + fb.filter(r => r.reels_description).sort((a, b) => b.blue_reels_play_count - a.blue_reels_play_count).slice(0, 5).map(r => '<li>' + esc_(r.reels_description.split('\n')[0].slice(0, 80)) + ' — ' + fmt_(r.blue_reels_play_count) + ' reproducciones</li>').join('') + '</ol>';
  if (!ig && !fb) h += '<p style="color:#888">Instagram y Facebook: agregá la propiedad WINDSOR_KEY para verlos acá.</p>';
  h += '<h3>Camino a la monetización</h3><ul>' +
    '<li><b>YouTube (meta 1):</b> ' + fmt_(yt.subs) + '/500 suscriptores (' + pct(yt.subs, 500) + ') y ' + fmt_(yt.horas) + '/3.000 horas (' + pct(yt.horas, 3000) + '), o ' + fmt_(yt.shorts90) + '/3.000.000 vistas de Shorts en 90 días (' + pct(yt.shorts90, 3e6) + ').</li>' +
    '<li><b>YouTube (completa):</b> 1.000 suscriptores y 4.000 horas, o 10 M de vistas de Shorts.</li>' +
    '<li><b>Facebook (Estrellas):</b> ' + (fbFollowers == null ? '?' : fmt_(fbFollowers)) + '/500 seguidores (' + (fbFollowers == null ? '-' : pct(fbFollowers, 500)) + ') durante 30 días.</li>' +
    '<li><b>Instagram:</b> ' + (igFollowers == null ? '?' : fmt_(igFollowers)) + ' seguidores (no paga por vistas; sirve para marcas).</li></ul>';
  h += '<p style="color:#888">Informe automático de Google Apps Script (no gasta créditos de Claude).</p>';
  MailApp.sendEmail({ to: EMAIL, subject: 'GeoQuark · Informe del ' + Utilities.formatDate(new Date(), TZ, 'dd/MM') + ': ' + fmt_(yt.subs) + ' suscriptores, ' + fmt_(yt.views) + ' vistas en YouTube', htmlBody: h });
  props.setProperty('ULTIMO', JSON.stringify(ahora));
}

function statsYouTube_() {
  const ch = YouTube.Channels.list('statistics,contentDetails', { mine: true }).items[0];
  const out = { subs: +ch.statistics.subscriberCount, views: +ch.statistics.viewCount, horas: null, shorts90: null, top: [] };
  const ids = []; let tok = '';
  do {
    const r = YouTube.PlaylistItems.list('contentDetails', { playlistId: ch.contentDetails.relatedPlaylists.uploads, maxResults: 50, pageToken: tok });
    r.items.forEach(it => ids.push(it.contentDetails.videoId)); tok = r.nextPageToken || '';
  } while (tok && ids.length < 300);
  const vids = [];
  for (let i = 0; i < ids.length; i += 50) YouTube.Videos.list('snippet,statistics', { id: ids.slice(i, i + 50).join(',') }).items.forEach(v => vids.push({ t: v.snippet.title, v: +(v.statistics.viewCount || 0), l: +(v.statistics.likeCount || 0) }));
  out.top = vids.sort((a, b) => b.v - a.v).slice(0, 5);
  try {
    const fin = Utilities.formatDate(new Date(), TZ, 'yyyy-MM-dd');
    const ini12 = Utilities.formatDate(new Date(Date.now() - 365 * 864e5), TZ, 'yyyy-MM-dd');
    const ini90 = Utilities.formatDate(new Date(Date.now() - 90 * 864e5), TZ, 'yyyy-MM-dd');
    const a = YouTubeAnalytics.Reports.query({ ids: 'channel==MINE', startDate: ini12, endDate: fin, metrics: 'estimatedMinutesWatched' });
    out.horas = a.rows && a.rows.length ? Math.round(a.rows[0][0] / 60) : 0;
    out.shorts90 = 0;
    try {
      const b = YouTubeAnalytics.Reports.query({ ids: 'channel==MINE', startDate: ini90, endDate: fin, metrics: 'views', dimensions: 'creatorContentType' });
      (b.rows || []).forEach(r => { if (String(r[0]).toLowerCase() === 'shorts') out.shorts90 += +r[1]; });
    } catch (e2) {
      // si la dimensión no está disponible: vistas de los videos de menos de 3 min no se pueden separar → se informa sin datos
      out.shorts90 = null; Logger.log('Shorts: ' + e2);
    }
  } catch (e) { Logger.log('Analytics: ' + e); out.errAnalytics = String(e); }
  return out;
}

function windsor_(conn, fields, preset) {
  const key = PropertiesService.getScriptProperties().getProperty('WINDSOR_KEY');
  if (!key) return null;
  try {
    const url = 'https://connectors.windsor.ai/' + conn + '?api_key=' + encodeURIComponent(key) + '&date_preset=' + preset + '&fields=' + fields.join(',');
    const j = JSON.parse(UrlFetchApp.fetch(url, { muteHttpExceptions: true }).getContentText());
    return j.data || null;
  } catch (e) { Logger.log('Windsor: ' + e); return null; }
}

function fmt_(n) { return n == null ? '-' : Number(n).toLocaleString('es-AR'); }
