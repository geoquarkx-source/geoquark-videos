/**
 * GeoQuark · Mail diario con los Shorts que faltan subir a YouTube.
 * No usa Claude: lee la lista de videos del repositorio de GitHub, se fija en tu canal
 * cuáles ya subiste y te manda por mail los que faltan, con el video, la miniatura,
 * el título, la descripción y un horario sugerido.
 *
 * Instalación (una sola vez):
 *  1. script.google.com → Nuevo proyecto → pegá este código (reemplazá todo).
 *  2. A la izquierda, "Servicios" (+) → YouTube Data API v3 → Agregar.
 *  3. Elegí la función "probar" arriba y tocá Ejecutar → aceptá los permisos con tu cuenta.
 *  4. Elegí la función "instalarHorario" y tocá Ejecutar (programa el mail todos los días a las 10).
 */
const EMAIL = 'Baltasarmcaspani@gmail.com';
const RAW = 'https://raw.githubusercontent.com/geoquarkx-source/geoquark-videos/main/';
const PRIMERA_HORA = 11, ULTIMA_HORA = 22;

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
  ScriptApp.newTrigger('enviarShorts').timeBased().everyDays(1).atHour(10).inTimezone('America/Argentina/Buenos_Aires').create();
}
