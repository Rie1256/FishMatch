(function(){try{var s=document.createElement('style');s.id='fm-extra-css';s.textContent=`
/* ===== MOBILE / TABLET: full-screen pages, menu hidden behind a three-dot button ===== */
#navtoggle{display:none!important}
@media (max-width:820px){
  body:has(.app) #navtoggle{display:flex}
  html,body{-webkit-text-size-adjust:100%;overflow-x:clip;max-width:100vw}
  body{font-size:16px}
  input,select,textarea{font-size:16px!important}
  .app{display:block;padding:0;gap:0}
  main{padding:0 10px 20px;min-width:0}
  .side{display:flex;flex-direction:column;justify-content:flex-start;align-items:stretch;position:fixed;left:0;top:0;bottom:0;right:auto;width:270px;max-width:82vw;height:100%;z-index:110;
    gap:6px;padding:22px 14px;border-radius:0 24px 24px 0;overflow-y:auto;overflow-x:hidden;box-sizing:border-box;
    transform:translateX(-105%);visibility:hidden;pointer-events:none;transition:transform .25s ease,visibility .25s}
  body.navopen .side{transform:none;visibility:visible;pointer-events:auto}
  body.navopen::after{content:"";position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:100}
  .side .lgcard{display:block}.side .sp{display:block;flex:1}.sidepro{display:flex}
  .nav{flex:0 0 auto;flex-direction:row;gap:12px;padding:12px;text-align:left;justify-content:flex-start;font-size:15px;line-height:1.2;white-space:normal;border-radius:14px}
  .nav svg{width:22px;height:22px}
  .top{position:sticky;top:0;z-index:90;margin:0 -10px 8px;padding:8px 10px;min-height:44px;background:rgba(232,245,243,.92);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
  html[data-theme="dark"] .top{background:rgba(8,26,32,.92)}
  .top h1{cursor:pointer;-webkit-tap-highlight-color:transparent;user-select:none}
  .top h1::after{content:"";display:inline-block;margin-left:8px;border:6px solid transparent;border-top-color:currentColor;vertical-align:-2px;transition:transform .2s}
  body.navopen .top h1::after{transform:rotate(-90deg);vertical-align:0}
  .chip{display:none}
  .top h1{font-size:22px;min-width:0;flex:0 1 auto}
  .card{border-radius:16px;padding:14px;margin-bottom:8px;min-width:0;max-width:100%;box-sizing:border-box}
  .card h3{font-size:14px;margin-bottom:4px}
  .btn,.btn-create,.btn-login{min-height:44px;font-size:16px;border-radius:12px}
  .filters{grid-template-columns:1fr}
  .grid{grid-template-columns:minmax(0,1fr);gap:8px}
  .card:has(table),.tw,.tablewrap{overflow-x:auto}
  table{display:block;overflow-x:auto;max-width:100%;font-size:12px}
  th,td{padding:6px 4px}
  body:has(.app) #langpick{bottom:auto;top:6px;z-index:95;transform:scale(.85);transform-origin:top right}
  .fish{display:none}.hero{display:none}
  .gauge{margin-top:4px}.gauge svg{display:none}.gauge b{font-size:18px;margin:2px 0}
  .av.xl{width:76px;height:76px;font-size:30px;border-width:3px}
  .pcard h2{font-size:18px;margin:8px 0 4px}
  .pcard .pbio{font-size:13px;margin:8px 0;line-height:1.4}
  .pcard .phint,.pcard .pinfo,.pcard .since{display:none}
  .form label{margin-bottom:8px;font-size:12px}
  .form input,.form select,.form textarea{padding:8px 10px;margin-top:3px}
  .form textarea{min-height:60px;height:60px}
  .form .g{gap:8px}
}
#gbtn{color-scheme:light;background:transparent}
#gbtn iframe{color-scheme:light;border-radius:999px}


/* ===== NEW DASHBOARD (My Activity) ===== */
.dwrap{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:20px;align-items:start}
.dmain,.dside{display:flex;flex-direction:column;gap:18px;min-width:0}
.dmain .card,.dside .card{margin:0}
.dh{font-size:16px;font-weight:700;color:#0f3d4c;margin:6px 0 0}
.dhero{display:flex;flex-wrap:wrap;gap:18px 28px;align-items:center;justify-content:space-between}
.dwho{display:flex;gap:16px;align-items:center;min-width:0}
.dwho .av{width:88px;height:88px;font-size:34px;border:3px solid #fff;box-shadow:0 6px 18px rgba(15,61,76,.18)}
.dtxt h2{font-size:22px;color:#0f3d4c;margin:0 0 6px}
.dmeta{display:flex;flex-wrap:wrap;gap:4px 16px;margin-top:8px;font-size:13px;color:var(--mute)}
.dmeta span{display:inline-flex;align-items:center;gap:6px}.dmeta svg{width:15px;height:15px;stroke:currentColor;fill:none;stroke-width:1.7}
.dnums{display:flex;gap:28px;flex-wrap:wrap}
.dnums small{display:block;font-size:12px;color:var(--mute)}
.dnums b{font-size:26px;color:#0f3d4c;font-weight:700}.dnums i{font-size:13px;font-style:normal;color:var(--mute);font-weight:500}
.dsum{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.dsum a{display:flex;flex-direction:column;gap:2px;padding:16px;border-radius:20px;text-decoration:none;color:#0f3d4c;min-height:110px;transition:transform .15s}
.dsum a:hover{transform:translateY(-2px)}
.dsum small{font-size:12.5px;font-weight:600;opacity:.8}
.dsum b{font-size:34px;font-weight:700;margin-top:auto;line-height:1.1}
.dsum em{font-style:normal;font-size:12px;opacity:.7}
.sc1{background:#e5f6b8}.sc2{background:#b9ece3}.sc3{background:#fbc9d3}
.feed{display:flex;flex-direction:column;gap:6px}
.fi{display:flex;align-items:center;gap:10px;padding:8px;border-radius:14px;text-decoration:none;color:var(--ink)}
.fi:hover{background:#edf7f5}
.fav{width:38px;height:38px;border-radius:50%;background:linear-gradient(135deg,#9fe0cc,#1b8c85);color:#fff;display:grid;place-items:center;font-weight:700;flex-shrink:0}
.ft{display:flex;flex-direction:column;min-width:0;flex:1}.ft b{font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ft small{font-size:12px;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
html[data-theme="dark"] .dh,html[data-theme="dark"] .dtxt h2,html[data-theme="dark"] .dnums b{color:var(--ink)}
html[data-theme="dark"] .fi:hover{background:rgba(255,255,255,.06)}
@media(max-width:1100px){.dwrap{grid-template-columns:1fr}}
@media(max-width:820px){
  .dwrap,.dmain,.dside{gap:8px}
  .dhero{gap:10px}
  .dwho{gap:10px}
  .dwho .av{width:60px;height:60px;font-size:24px}
  .dtxt h2{font-size:17px;margin-bottom:2px}
  .dmeta{font-size:12px;margin-top:4px;gap:2px 10px}
  .dnums{gap:6px;width:100%;justify-content:space-between}
  .dnums b{font-size:19px}.dnums small{font-size:11px}
  .dsum{gap:6px}
  .dsum a{padding:10px;min-height:84px;border-radius:14px}
  .dsum small{font-size:10.5px}.dsum b{font-size:24px}.dsum em{font-size:10.5px}
  .dh{font-size:14px;margin:2px 0 0}
}
`;document.head.appendChild(s);}catch(e){}
try{document.addEventListener('click',function(e){var t=e.target,b=document.body;if(!t.closest)return;
if(window.innerWidth<=820&&t.closest('.top h1')){b.classList.toggle('navopen');return;}
if(b.classList.contains('navopen')&&(!t.closest('.side')||t.closest('.side a, .side button')))b.classList.remove('navopen');});
window.addEventListener('hashchange',function(){document.body.classList.remove('navopen');});}catch(e){}})();
/* FRONTEND: pages, forms, search, profile and talking to the backend API (/api/...) */
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const peso = n => '₱' + Number(n).toLocaleString('en-PH', {maximumFractionDigits: 2});
const kg = n => Number(n).toLocaleString('en-PH', {maximumFractionDigits: 1}) + ' kg';
const cap = s => s.charAt(0).toUpperCase() + s.slice(1);
let me;

/* ---------- v2 helpers: preparation, bulk price, "caught x ago", stars, photo upload ---------- */
const PREP = {whole: 'Whole (As Caught)', scaled: 'Scaled & Gutted (Linis na)', sliced: 'Sliced'};
const sqlIso = s => String(s || '').includes('T') ? s : String(s || '').replace(' ', 'T') + 'Z';  // database times are UTC
function agoText(pre, iso) {
  const t = new Date(sqlIso(iso)); if (isNaN(t)) return '';
  const m = Math.max(0, Math.floor((Date.now() - t) / 60000));
  const n = (v, u) => v + ' ' + u + (v === 1 ? '' : 's') + ' ago';
  return pre + ' ' + (m < 1 ? 'just now' : m < 60 ? n(m, 'minute') : m < 1440 ? n(Math.floor(m / 60), 'hour') : n(Math.floor(m / 1440), 'day'));
}
const agoTag = (pre, iso, cls = '') => iso ? `<span class="ago ${cls}" data-ago="${esc(iso)}" data-pre="${pre}" title="${esc(new Date(sqlIso(iso)).toLocaleString('en-PH'))}">${agoText(pre, iso)}</span>` : '';
setInterval(() => document.querySelectorAll('[data-ago]').forEach(e => { e.textContent = agoText(e.dataset.pre, e.dataset.ago); }), 30000);  // keeps the times live
const stars = (n, size = '') => `<span class="stars ${size}" aria-label="${n} out of 5 stars">${[1, 2, 3, 4, 5].map(i => `<i class="${n >= i - 0.25 ? 'on' : n >= i - 0.75 ? 'half' : ''}">★</i>`).join('')}</span>`;
const rated = (avg, count) => count ? `${stars(avg)} <b>${avg}</b> <small>(${count} ${count === 1 ? 'review' : 'reviews'})</small>` : '<small class="muted">No reviews yet</small>';
const fmtTime = s => new Date(sqlIso(s)).toLocaleString('en-PH', {month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit'});
const toLocalInput = iso => { const d = new Date(iso || Date.now()); d.setMinutes(d.getMinutes() - d.getTimezoneOffset()); return d.toISOString().slice(0, 16); };

/* same rule as backend/application/pricing.py (the server recalculates the real price when you buy) */
function quoteJS(price, tiers, k) {
  const regular = Math.round(k * price * 100) / 100;
  let best = regular, hit = null;
  (tiers || []).forEach(t => {
    if (k + 1e-9 < t.min_kg) return;
    let total = Math.round(k * (t.mode === 'per_kg' ? t.value : t.value / t.min_kg) * 100) / 100;
    if (t.mode === 'total' && Math.abs(k - t.min_kg) < 1e-9) total = t.value;
    if (total < best) { best = total; hit = t; }
  });
  return {regular, total: best, save: Math.round((regular - best) * 100) / 100, per_kg: k ? Math.round(best / k * 100) / 100 : price, tier: hit};
}
const tierText = t => t.mode === 'per_kg' ? `${kg(t.min_kg)} and above: ${peso(t.value)} per kg` : `${kg(t.min_kg)}: ${peso(t.value)} total (${peso(t.value / t.min_kg)} per kg)`;

/* photos: shrink on the phone first, then upload as a real file. The database only stores the link. */
function shrink(file, max, q) {
  return new Promise((res, rej) => {
    if (!file.type.startsWith('image/')) return rej(new Error('Choose an image file.'));
    const fr = new FileReader();
    fr.onerror = () => rej(new Error('Could not read that photo.'));
    fr.onload = () => {
      const img = new Image();
      img.onerror = () => rej(new Error('That image could not be opened.'));
      img.onload = () => {
        const k = Math.min(1, max / Math.max(img.width, img.height)), c = document.createElement('canvas');
        c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
        const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(img, 0, 0, c.width, c.height);
        let out = c.toDataURL('image/jpeg', q);
        for (let qq = q; out.length > 700000 && qq > 0.4; qq -= 0.1) out = c.toDataURL('image/jpeg', qq);
        res(out);
      };
      img.src = fr.result;
    };
    fr.readAsDataURL(file);
  });
}
async function uploadImage(file, max = 1280, q = 0.78) { return (await api('POST', '/api/upload', {data: await shrink(file, max, q)})).url; }

const GAL_ICON = '<svg class="galic" viewBox="0 0 24 24" aria-hidden="true"><rect width="24" height="24" rx="6" fill="#6f9bf5"/><circle cx="16.5" cy="7.5" r="2.5" fill="#fff"/><path d="M3 19l6-8 4 5 3-3 5 6z" fill="#fff"/></svg>';
/* listing photo manager (Post fish page) */
const PH = {list: [], rep: -1};
function drawPhotos() {
  const g = $('#phgrid'); if (!g) return;
  g.innerHTML = PH.list.map((u, i) => `<div class="ph ${i === 0 ? 'main' : ''}"><img src="${esc(u)}" alt="Photo ${i + 1}">${i === 0 ? '<span class="pmain">Main photo</span>' : ''}
    <div class="pbar"><button type="button" title="Make main photo" data-act="phMain" data-id="${i}">★</button><button type="button" title="Move left" data-act="phLeft" data-id="${i}">←</button><button type="button" title="Move right" data-act="phRight" data-id="${i}">→</button><button type="button" title="Replace" data-act="phRep" data-id="${i}">⟳</button><button type="button" title="Remove" data-act="phDel" data-id="${i}">✕</button></div></div>`).join('') || '<p class="empty" style="padding:6px 0">No photos yet. Take a photo or choose from your gallery.</p>';
  $('#phcount').textContent = PH.list.length + ' photos';
}


let TOKEN = '';  // login token: kept for this tab only, and sent with every request (does not depend on cookies)
try { TOKEN = sessionStorage.getItem('fm_tok') || ''; } catch (e) {}
function setToken(t) { TOKEN = t || ''; try { if (t) sessionStorage.setItem('fm_tok', t); else sessionStorage.removeItem('fm_tok'); } catch (e) {} }
async function api(method, url, body) {
  let r;
  const headers = {'Content-Type': 'application/json', 'X-Requested-With': 'fishmatch'};
  if (TOKEN) headers['X-Session-Token'] = TOKEN;
  try { r = await fetch(url, {method, credentials: 'same-origin', headers, body: body ? JSON.stringify(body) : undefined}); }
  catch (e) { throw new Error('Cannot reach the FishMatch server. Run "python app.py" and open http://localhost:8000 (do not open index.html directly).'); }
  const d = await r.json().catch(() => ({}));
  if (!r.ok) { const e = new Error(d.error || 'Something went wrong. Try again.'); e.status = r.status; throw e; }
  if (d && d.session_token) { setToken(d.session_token); delete d.session_token; }
  if (url === '/api/logout' || (method === 'DELETE' && url === '/api/me')) setToken('');
  if (method === 'POST' && /^\/api\/(login|register|google|passkey\/login)/.test(url)) loginAt = Date.now();
  return d;
}
let loginAt = 0;  // when we last logged in, to tell "cookie was not kept" apart from a normal expired session
let tt;
function toast(msg, bad) {
  const t = $('#toast'); t.textContent = msg; t.className = 'show' + (bad ? ' err' : '');
  clearTimeout(tt); tt = setTimeout(() => t.className = '', 3200);
}
const go = h => location.hash === h ? render() : (location.hash = h);

const LOGO = '<svg viewBox="0 0 48 48"><path d="M4 24c8-12 22-14 32-6l8-6v24l-8-6C26 38 12 36 4 24z" fill="#1d5a8e"/><circle cx="14" cy="22" r="2" fill="#fff"/></svg>';
const EYE = '<svg viewBox="0 0 24 24"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
const EYE_OFF = '<svg viewBox="0 0 24 24"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/><path d="M3 3l18 18"/></svg>';
const ICON = {
  dashboard: '<rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/>',
  post: '<path d="M3 12c4-6 11-7 16-3l2-2v10l-2-2c-5 4-12 3-16-3z"/>',
  listings: '<path d="M4 6h16M4 12h16M4 18h10"/>',
  match: '<circle cx="9" cy="12" r="5"/><circle cx="15" cy="12" r="5"/>',
  profile: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 15-5 16 0"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
  out: '<path d="M9 4H5v16h4M16 8l4 4-4 4M20 12H9"/>',
  pin: '<path d="M12 21s7-6.2 7-11a7 7 0 0 0-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
  phone: '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
  mail: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
  swap: '<path d="M7 7h12l-3-3M17 17H5l3 3"/>',
  sliders: '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
  moon: '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
  monitor: '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
  finger: '<path d="M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4"/><path d="M14 13.12c0 2.38 0 6.38-1 8.88"/><path d="M17.29 21.02c.12-.6.43-2.3.5-3.02"/><path d="M2 12a10 10 0 0 1 18-6"/><path d="M21.8 16c.2-2 .131-5.354 0-6"/><path d="M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2"/><path d="M8.65 22c.21-.66.45-1.32.57-2"/><path d="M9 6.8a6 6 0 0 1 9 5.2v2"/>'
};
const ico = k => `<svg viewBox="0 0 24 24">${ICON[k]}</svg>`;
const PROV = ['Abra','Agusan del Norte','Agusan del Sur','Aklan','Albay','Antique','Apayao','Aurora','Basilan','Bataan','Batanes','Batangas','Benguet','Biliran','Bohol','Bukidnon','Bulacan','Cagayan','Camarines Norte','Camarines Sur','Camiguin','Capiz','Catanduanes','Cavite','Cebu','Cotabato','Davao de Oro','Davao del Norte','Davao del Sur','Davao Oriental','Dinagat Islands','Eastern Samar','Guimaras','Ifugao','Ilocos Norte','Ilocos Sur','Iloilo','Isabela','Kalinga','La Union','Laguna','Lanao del Norte','Lanao del Sur','Leyte','Maguindanao','Marinduque','Masbate','Misamis Occidental','Misamis Oriental','Mountain Province','Negros Occidental','Negros Oriental','Northern Samar','Nueva Ecija','Nueva Vizcaya','Occidental Mindoro','Oriental Mindoro','Palawan','Pampanga','Pangasinan','Quezon','Quirino','Rizal','Romblon','Samar','Sarangani','Siquijor','Sorsogon','South Cotabato','Southern Leyte','Sultan Kudarat','Sulu','Surigao del Norte','Surigao del Sur','Tarlac','Tawi-Tawi','Zambales','Zamboanga del Norte','Zamboanga del Sur','Zamboanga Sibugay','Metro Manila','Dasmariñas','Navotas','Malabon','Bacoor','Lucena','Calapan','Puerto Princesa','Roxas City','General Santos','Davao City','Cebu City','Iloilo City'];
/* Municipalities and cities (Metro Manila, CALABARZON, Bicol). Stored as "Municipality, Province". For other provinces, type the municipality yourself, e.g. "Hinigaran, Negros Occidental". */
const MUNI = {
  'Laguna': 'Alaminos,Bay,Biñan,Cabuyao,Calamba,Calauan,Cavinti,Famy,Kalayaan,Liliw,Los Baños,Luisiana,Lumban,Mabitac,Magdalena,Majayjay,Nagcarlan,Paete,Pagsanjan,Pakil,Pangil,Pila,Rizal,San Pablo,San Pedro,Santa Cruz,Santa Maria,Santa Rosa,Siniloan,Victoria',
  'Cavite': 'Alfonso,Amadeo,Bacoor,Carmona,Cavite City,Dasmariñas,General Emilio Aguinaldo,General Mariano Alvarez,General Trias,Imus,Indang,Kawit,Magallanes,Maragondon,Mendez,Naic,Noveleta,Rosario,Silang,Tagaytay,Tanza,Ternate,Trece Martires',
  'Batangas': 'Agoncillo,Alitagtag,Balayan,Balete,Batangas City,Bauan,Calaca,Calatagan,Cuenca,Ibaan,Laurel,Lemery,Lian,Lipa,Lobo,Mabini,Malvar,Mataasnakahoy,Nasugbu,Padre Garcia,Rosario,San Jose,San Juan,San Luis,San Nicolas,San Pascual,Santa Teresita,Santo Tomas,Taal,Talisay,Tanauan,Taysan,Tingloy,Tuy',
  'Rizal': 'Angono,Antipolo,Baras,Binangonan,Cainta,Cardona,Jala-Jala,Morong,Pililla,Rodriguez,San Mateo,Tanay,Taytay,Teresa',
  'Quezon': 'Agdangan,Alabat,Atimonan,Buenavista,Burdeos,Calauag,Candelaria,Catanauan,Dolores,General Luna,General Nakar,Guinayangan,Gumaca,Infanta,Jomalig,Lopez,Lucban,Lucena,Macalelon,Mauban,Mulanay,Padre Burgos,Pagbilao,Panukulan,Patnanungan,Perez,Pitogo,Plaridel,Polillo,Quezon,Real,Sampaloc,San Andres,San Antonio,San Francisco,San Narciso,Sariaya,Tagkawayan,Tayabas,Tiaong,Unisan',
  'Sorsogon': 'Barcelona,Bulan,Bulusan,Casiguran,Castilla,Donsol,Gubat,Irosin,Juban,Magallanes,Matnog,Pilar,Prieto Diaz,Santa Magdalena,Sorsogon City',
  'Albay': 'Bacacay,Camalig,Daraga,Guinobatan,Jovellar,Legazpi City,Libon,Ligao City,Malilipot,Malinao,Manito,Oas,Pio Duran,Polangui,Rapu-Rapu,Santo Domingo,Tabaco City,Tiwi',
  'Camarines Norte': 'Basud,Capalonga,Daet,Jose Panganiban,Labo,Mercedes,Paracale,San Lorenzo Ruiz,San Vicente,Santa Elena,Talisay,Vinzons',
  'Camarines Sur': 'Baao,Balatan,Bato,Bombon,Buhi,Bula,Cabusao,Calabanga,Camaligan,Canaman,Caramoan,Del Gallego,Gainza,Garchitorena,Goa,Iriga City,Lagonoy,Libmanan,Lupi,Magarao,Milaor,Minalabac,Nabua,Naga City,Ocampo,Pamplona,Pasacao,Pili,Presentacion,Ragay,Sagñay,San Fernando,San Jose,Sipocot,Siruma,Tigaon,Tinambac',
  'Catanduanes': 'Bagamanoc,Baras,Bato,Caramoran,Gigmoto,Pandan,Panganiban,San Andres,San Miguel,Viga,Virac',
  'Masbate': 'Aroroy,Baleno,Balud,Batuan,Cataingan,Cawayan,Claveria,Dimasalang,Esperanza,Mandaon,Masbate City,Milagros,Mobo,Monreal,Palanas,Pio V. Corpuz,Placer,San Fernando,San Jacinto,San Pascual,Uson',
  'Metro Manila': 'Caloocan,Las Piñas,Makati,Malabon,Mandaluyong,Manila,Marikina,Muntinlupa,Navotas,Parañaque,Pasay,Pasig,Pateros,Quezon City,San Juan,Taguig,Valenzuela'
};
const PLACES = [...Object.entries(MUNI).flatMap(([pr, m]) => m.split(',').map(x => x + ', ' + pr)), ...PROV].sort((a, b) => a.localeCompare(b));
const SPECIES = ['Alimango','Alimasag','Ayungin','Banak','Bangus','Biya','Bisugo','Dalag','Dalagang Bukid','Dilis','Galunggong','Hasa-hasa','Hipon','Hito','Kitang','Lapu-Lapu','Lawlaw','Maya-Maya','Pampano','Pusit','Sapsap','Squid','Sugpo','Tahong','Talaba','Talakitok','Tamban','Tanigue','Tawilis','Tilapia','Tulingan','Tuna'];
const dl = (id, a) => `<datalist id="${id}">${a.map(x => `<option value="${x}">`).join('')}</datalist>`;
const pw = (name, ph, ac) => `<div class="pw"><input type="password" name="${name}" placeholder="${ph}" autocomplete="${ac}" required><button type="button" class="eye" data-eye aria-label="Show password">${EYE}</button></div>`;
const FISH = `<svg class="fish" viewBox="0 0 300 120"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fa7ba"/><stop offset=".55" stop-color="#cfdbe5"/><stop offset="1" stop-color="#f3f7fa"/></linearGradient></defs><path d="M10 62C50 14 140 10 215 50l62-30v84l-62-30C140 112 52 110 10 62z" fill="url(#g)"/><path d="M215 50l62-30v84l-62-30" fill="#7e98ad" opacity=".55"/><circle cx="52" cy="54" r="5" fill="#0f2a43"/><path d="M80 40c40 20 90 24 130 10" stroke="#6f8aa0" stroke-width="2" fill="none" opacity=".6"/></svg>`;
const gauge = s => `<div class="gauge">Match score<svg viewBox="0 0 200 110"><path d="M20 100A80 80 0 0 1 180 100" fill="none" style="stroke:var(--track)" stroke-width="12" stroke-linecap="round"/><path d="M20 100A80 80 0 0 1 180 100" fill="none" stroke="#1b8c85" stroke-width="12" stroke-linecap="round" stroke-dasharray="${(s / 100 * 251.3).toFixed(1)} 251.3"/></svg><b>${Math.round(s)}<small style="font-size:12px;color:var(--mute)">/100</small></b></div>`;
const scoreTag = s => `<span class="score ${s >= 80 ? '' : 'mid'}">${Math.round(s)}</span>`;
const pctTag = s => { const p = Math.round(s), t = p >= 80 ? ['High match', 'hi'] : p >= 65 ? ['Good match', 'md'] : ['Possible', 'lo'];
  return `<div class="pct ${t[1]}"><b>${p}%</b><span class="bar"><i style="width:${p}%"></i></span><small>${t[0]}</small></div>`; };

/* ---------- public pages ---------- */
const MARK = '<svg viewBox="0 0 48 48"><path d="M4 24c8-12 22-14 32-6l8-6v24l-8-6C26 38 12 36 4 24z" fill="#fff"/><circle cx="14" cy="22" r="2.4" fill="#1b8c85"/></svg>';
const authShell = (tab, form) => `<section class="sa"><aside class="panel"><div class="brand"><span class="lgcard"><img src="/logo-light.png" alt="FishMatch"></span></div>
  <div class="mid"><small class="eyebrow-l">A smarter catch-to-market connection</small><h1>Good catch.<br><span>Better connections.</span></h1>
  <p>Bringing fisherfolk and fish buyers closer through a simple, smarter matching experience.</p></div><div class="foot">FishMatch · Fisherfolk and fish buyers</div></aside>
  <div class="pane"><div class="box"><nav class="tabs"><a href="#/login" class="${tab === 'login' ? 'on' : ''}">Log in</a><a href="#/register" class="${tab === 'register' ? 'on' : ''}">Create account</a></nav>${form}</div></div></section>`;
const pub = {
  login: arg => (accounts().length && arg !== 'new') ? authShell('login', savedPicker()) : authShell('login', `<p class="eb">Welcome back</p><h2>Log in to FishMatch</h2><p class="sub">Enter your account details to continue.</p>
    <form data-form="login"><div class="err-msg" id="err"></div>
    <label>Email address<input type="email" name="email" autocomplete="off" value="${esc(lastEmail())}" required></label>
    <label>Password${pw('password', '', 'current-password')}</label>
    <a class="forgot" href="#/forgot">Forgot password?</a>
    <button class="go">Log in <span>→</span></button></form>
    ${social('login')}${accounts().length ? '<p class="alt"><a href="#/login">← Back to saved logins</a></p>' : ''}`),
  register: () => authShell('register', `<p class="eb">Get started</p><h2>Create your account</h2><p class="sub">Tell us who you are so we can match you.</p>
    <form data-form="register"><div class="err-msg" id="err"></div>
    <div class="row"><label>First name<input name="first" autocomplete="given-name" required></label><label>Surname<input name="last" autocomplete="family-name" required></label></div>
    <label>Email address<input type="email" name="email" autocomplete="email" required></label>
    <label>Password (6+ characters)${pw('password', '', 'new-password')}</label>
    <div class="row"><label>Mobile number<input type="tel" name="phone" autocomplete="tel" required></label><label>Location${cb(`name="location" placeholder="Municipality or city, province (e.g. Calamba, Laguna)" required`, 'PLACES')}</label></div>
    <label style="margin-bottom:0">I am a</label>
    <div class="rolebox"><label>Fisherfolk <input type="radio" name="role" value="fisherfolk" required></label><label>Fish buyer <input type="radio" name="role" value="buyer"></label></div>
    <p class="fine">By creating an account, you agree to share your phone and email with matched buyers or sellers so you can arrange the sale.</p>
    <button class="go">Create account <span>→</span></button></form>
    ${social('register')}<p class="alt">Already have an account? <a href="#/login">Log in</a></p>`),
  forgot: () => authShell('login', RESET.email
    ? `<p class="eb">Almost done</p><h2>Enter your code</h2><p class="sub">We made a 6-digit code for <b>${esc(RESET.email)}</b>. ${RESET.emailOk ? 'Check your inbox (and spam folder).' : '<b>Email sending is not set up on this computer</b>, so the code is shown in the server window (the Command Prompt that is running FishMatch).'}</p>
      <form data-form="reset"><div class="err-msg" id="err"></div>
      <label>6-digit code<input name="code" inputmode="numeric" maxlength="6" pattern="[0-9]{6}" autocomplete="one-time-code" required></label>
      <label>New password (6+ characters)${pw('password', '', 'new-password')}</label>
      <button class="go">Save new password <span>→</span></button></form>
      <p class="alt"><a href="#/forgot" data-act="resetBack">Use a different email</a></p>`
    : `<p class="eb">Forgot password</p><h2>Reset your password</h2><p class="sub">Enter the email of your account. We will send you a 6-digit code.</p>
      <form data-form="forgot"><div class="err-msg" id="err"></div>
      <label>Email address<input type="email" name="email" autocomplete="email" required></label>
      <button class="go">Send code <span>→</span></button></form>
      <p class="alt"><a href="#/login">← Back to log in</a></p>`),
  google: () => authShell('register', `<p class="eb">Almost there</p><h2>Finish your account</h2><p class="sub">Google confirmed <b>${esc(GOOGLE.email)}</b>. Tell us a bit more so we can match you.</p>
    <form data-form="googleFinish"><div class="err-msg" id="err"></div>
    <label>Name<input name="name" value="${esc(GOOGLE.name)}" autocomplete="name" required></label>
    <div class="row"><label>Mobile number<input type="tel" name="phone" autocomplete="tel" required></label><label>Location${cb(`name="location" placeholder="Municipality or city, province (e.g. Calamba, Laguna)" required`, 'PLACES')}</label></div>
    <label style="margin-bottom:0">I am a</label>
    <div class="rolebox"><label>Fisherfolk <input type="radio" name="role" value="fisherfolk" required></label><label>Fish buyer <input type="radio" name="role" value="buyer"></label></div>
    <button class="go">Create account <span>→</span></button></form>
    <p class="alt"><a href="#/register" data-act="googleCancel">Cancel</a></p>`)
};
pub.landing = pub.login;

/* ---------- app shell ---------- */
const NAV = {
  fisherfolk: [['dashboard', 'Dashboard', 'dashboard'], ['market', 'Browse fish', 'search'], ['post', 'Post fish', 'post'], ['listings', 'Manage listings', 'listings'], ['matches', 'Matching results', 'match'], ['prices', 'Price guide', 'listings'], ['profile', 'Profile', 'profile'], ['settings', 'Settings', 'sliders']],
  buyer: [['dashboard', 'Dashboard', 'dashboard'], ['market', 'Browse fish', 'search'], ['requirement', 'Submit requirement', 'post'], ['requirements', 'Manage requirements', 'listings'], ['matches', 'Matching results', 'match'], ['prices', 'Price guide', 'listings'], ['profile', 'Profile', 'profile'], ['settings', 'Settings', 'sliders']],
  admin: [['admin', 'Users', 'profile'], ['activity', 'Activity', 'listings'], ['market', 'Posts', 'search'], ['profile', 'Profile', 'profile'], ['settings', 'Settings', 'sliders']]
};
const shell = (page, title, html, stat) => `<div class="app"><aside class="side"><a class="lgcard" href="#/dashboard"><img src="/logo-light.png" alt="FishMatch"></a>
  ${[...NAV[me.role], ...(me.is_admin ? [] : [['people', 'Find people', 'search'], ['saved', 'Saved', 'listings'], ['history', 'History', 'listings'], ['messages', 'Messages', 'post']])].map(([k, label, ic]) => `<a class="nav ${k === page ? 'on' : ''}" href="#/${k}">${ico(ic)}${label}${k === 'messages' ? '<span class="nbadge" data-badge="messages" hidden></span>' : ''}</a>`).join('')}
  <div class="sp"></div><a class="sidepro" href="#/profile">${av(me)}<span>${esc(me.name)}<small>View profile</small></span></a><button class="nav" data-act="switcher">${ico('swap')}Switch account</button><button class="nav" data-act="logout">${ico('out')}Log out</button></aside>
  <main><div class="top"><h1>${title}</h1>${stat || ''}${me.is_admin ? '' : '<a class="bell" href="#/messages" aria-label="Chats">💬<span class="nbadge" data-badge="messages" hidden></span></a>'}<a class="bell" href="#/notifications" aria-label="Notifications">🔔<span class="nbadge" data-badge="bell" hidden></span></a><a class="chip" href="#/profile">${av(me)}<div>${esc(me.name)}<small>${roleName(me.role)} · ${esc(me.location)}</small></div></a></div>${html}</main></div>`;

const fisher = () => me.role === 'fisherfolk';
function roleName(r) { return r === 'admin' ? 'Administrator' : r === 'buyer' ? 'Fish buyer' : 'Fisherfolk'; }
let HIST_TAB = 'active';
const CHAT = {url: '', m: 0, d: 0, me: 0, timer: null, orders: ''};
const chatSeen = id => { const s = String(id)[0], n = +String(id).slice(1); if (n > CHAT[s]) CHAT[s] = n; };
const msgBody = b => /^\/uploads\/[a-f0-9]{32}\.(jpg|png|webp)$/.test(b) ? `<a href="${b}" target="_blank" rel="noopener"><img src="${b}" alt="Photo" style="max-width:220px;width:100%;border-radius:10px;display:block"></a>` : `<p>${esc(b)}</p>`;
const msgHtml = m => `<div class="msg ${m.sender_id === CHAT.me ? 'mine' : ''}" data-mid="${m.id}">${msgBody(m.body)}<small>${esc(fmtTime(m.created_at))}</small></div>`;
async function pollChat() {
  try {
    const t = await api('GET', `${CHAT.url}?m=${CHAT.m}&d=${CHAT.d}`), box = $('#msgs');
    if (!box) return;
    const track = orderTrack(t.orders);
    if (track !== CHAT.orders && $('#otrack')) { CHAT.orders = track; $('#otrack').innerHTML = track; }
    if (!t.messages.length) return;
    const atEnd = box.scrollHeight - box.scrollTop - box.clientHeight < 80;
    const nm = $('#nomsg'); if (nm) nm.remove();
    t.messages.forEach(m => { if (!box.querySelector(`[data-mid="${m.id}"]`)) box.insertAdjacentHTML('beforeend', msgHtml(m)); chatSeen(m.id); });
    if (atEnd) box.scrollTop = box.scrollHeight;
  } catch (e) { /* ignore: next poll tries again */ }
}
const tierRow = t => `<div class="tier"><label>From (kg)<input type="number" class="t-min" min="0.1" step="any" value="${t && t.min_kg ? esc(t.min_kg) : ''}"></label>
  <label>Discount type<select class="t-mode"><option value="per_kg" ${t && t.mode === 'per_kg' ? 'selected' : ''}>Price per kg</option><option value="total" ${t && t.mode === 'total' ? 'selected' : ''}>Fixed total for that kg</option></select></label>
  <label>Price (₱)<input type="number" class="t-val" min="0.01" step="any" value="${t && t.value ? esc(t.value) : ''}"></label><button type="button" class="sm del" data-act="tierDel">✕</button></div>`;
function updateQuote() {
  const l = window._lst, q = $('#quote'), inp = $('#buyKg'); if (!l || !q || !inp) return;
  const k = parseFloat(inp.value), btn = $('#buyBtn');
  if (!(k > 0)) { q.innerHTML = '<small>Enter the kg to see your price.</small>'; btn.textContent = 'Buy now'; return; }
  const r = quoteJS(l.price_per_kg, l.bulk_tiers, k);
  const next = l.bulk_tiers.filter(t => t.min_kg > k).sort((a, b) => a.min_kg - b.min_kg)[0];
  q.innerHTML = r.save > 0
    ? `<div class="qrow"><span>Regular price</span><s>${peso(r.regular)}</s></div><div class="qrow"><span>Bulk price (${kg(k)})</span><b>${peso(r.total)}</b></div><div class="qrow save"><span>You save</span><b>${peso(r.save)}</b></div>`
    : `<div class="qrow"><span>Price (${kg(k)} × ${peso(l.price_per_kg)})</span><b>${peso(r.total)}</b></div>${next ? `<small class="hint">Buy ${kg(next.min_kg)} or more to get a bulk price (${tierText(next)}).</small>` : ''}`;
  btn.textContent = 'Buy now · ' + peso(r.total);
}
function matchTable(rows, searching) {
  if (!rows.length && searching) return '<p class="empty">No match fits your search.</p>';
  if (!rows.length) return fisher()
    ? `<p class="empty">No matches yet. When a buyer asks for fish like yours, they show up here.</p>`
    : `<p class="empty">No matches yet. <a href="#/requirement">Submit a requirement</a> or check back after fisherfolk post new fish.</p>`;
  return fisher()
    ? `<div class="tw"><table><thead><tr><th>Buyer</th><th>Wants</th><th>Pays up to</th><th>Your fish</th><th>Contact</th><th>Score</th><th></th></tr></thead><tbody>${rows.map(m => `<tr><td>${esc(m.buyer_name)}<br><small style="color:var(--mute)">${esc(m.buyer_location)}</small></td><td>${esc(m.species)}, ${kg(m.wanted_kg)}</td><td>${peso(m.max_price_per_kg)}/kg</td><td>${kg(m.quantity_kg)} at ${peso(m.price_per_kg)}/kg</td><td>${esc(m.buyer_phone)}</td><td>${scoreTag(m.score)}</td><td><button type="button" class="sm del" data-act="removeMatch" data-id="${m.id}">Remove</button></td></tr>`).join('')}</tbody></table></div>`
    : `<div class="tw"><table><thead><tr><th>Fish</th><th>Seller</th><th>Available</th><th>Price</th><th>Location</th><th>Freshness</th><th>Match</th><th></th></tr></thead><tbody>${rows.map((m, i) => `<tr><td><span class="rank">#${i + 1}</span> <b>${esc(m.species)}</b></td><td>${esc(m.fisher_name)}</td><td>${kg(m.quantity_kg)}</td><td>${peso(m.price_per_kg)}/kg</td><td>${esc(m.location)}</td><td>${cap(esc(m.freshness))}</td><td>${pctTag(m.score)}</td><td><a class="sm" href="#/listing/${m.listing_id}">Details</a> <button type="button" class="sm del" data-act="removeMatch" data-id="${m.id}">Remove</button></td></tr>`).join('')}</tbody></table></div>`;
}

/* ---------- private pages ---------- */
const priv = {
  async dashboard() {
    const [s, m, ords] = await Promise.all([api('GET', '/api/stats'), api('GET', '/api/matches'), api('GET', '/api/orders?view=stats')]);
    const f = fisher();
    const done = ords.filter(o => o.status === 'completed'), open = ords.filter(o => o.status === 'reserved');
    const doneTotal = done.reduce((a, o) => a + o.total, 0), openKg = open.reduce((a, o) => a + o.quantity_kg, 0);
    const role = f ? 'Fisherfolk' : 'Fish buyer';
    const hero = `<div class="card dhero"><div class="dwho">${av(me)}<div class="dtxt"><h2>${esc(me.name)}</h2><span class="badge">${role}</span>
        <div class="dmeta"><span>${ico('pin')}${esc(me.location)}</span><span>${ico('phone')}${esc(me.phone)}</span></div></div></div>
      <div class="dnums"><div><small>${f ? 'Fish posted' : 'Fish wanted'}</small><b>${s.kg}<i> kg</i></b></div>
        <div><small>${f ? 'Buyers interested' : 'Sellers matched'}</small><b>${s.people}</b></div>
        <div><small>${f ? 'Avg price / kg' : 'Avg budget / kg'}</small><b>${s.avg_price ? peso(s.avg_price) : '—'}</b></div></div></div>`;
    const sum = `<h3 class="dh">${f ? 'Sales Overview' : 'Purchase Overview'}</h3><div class="dsum">
      <a class="sc1" href="#/history"><small>${f ? 'Total sales' : 'Total spent'}</small><b>${peso(doneTotal)}</b><em>${done.length} completed ${done.length === 1 ? 'order' : 'orders'}</em></a>
      <a class="sc2" href="#/history"><small>Open orders</small><b>${open.length}</b><em>${kg(openKg)} ${f ? 'to deliver' : 'to receive'}</em></a>
      <a class="sc3" href="#/matches"><small>${f ? 'Buyer matches' : 'Seller matches'}</small><b>${m.length}</b><em>${s.people} ${f ? (s.people === 1 ? 'buyer' : 'buyers') : (s.people === 1 ? 'seller' : 'sellers')}</em></a></div>`;
    const table = `<div class="card"><h3 class="dh" style="margin-top:0">Matching results</h3>${matchTable(m.slice(0, 5))}${m.length > 5 ? '<a class="link" href="#/matches">See all matches</a>' : ''}</div>`;
    const oi = ords.slice(0, 4).map(o => `<a class="fi" href="#/history"><span class="fav">${esc((o.other_name || '?').slice(0, 1).toUpperCase())}</span>
        <span class="ft"><b>${esc(o.species)} · ${kg(o.quantity_kg)}</b><small>${f ? 'Sold to' : 'Bought from'} ${esc(o.other_name)} · ${peso(o.total)}</small></span><span class="score ${o.status === 'completed' ? '' : 'mid'}">${esc(o.status)}</span></a>`).join('');
    const mi = m.slice(0, Math.max(2, 6 - Math.min(4, ords.length))).map(x => {
      const who = f ? x.buyer_name : x.fisher_name;
      return `<a class="fi" ${f ? 'href="#/matches"' : `href="#/listing/${x.listing_id}"`}><span class="fav">${esc((who || '?').slice(0, 1).toUpperCase())}</span>
        <span class="ft"><b>${esc(who)}</b><small>Match · ${esc(x.species)} · ${f ? kg(x.wanted_kg) : kg(x.quantity_kg) + ' at ' + peso(x.price_per_kg) + '/kg'}</small></span>${scoreTag(x.score)}</a>`;
    }).join('');
    const feed = (oi + mi) || `<p class="empty">${f ? 'Post fish and orders and matches appear here.' : 'Submit a requirement or browse fish to get started.'}</p>`;
    const side = `<aside class="dside"><div class="card"><h3 class="dh" style="margin-top:0">Live Feed</h3><div class="feed">${feed}</div></div>
      <div class="card"><h3 class="dh" style="margin-top:0">${f ? 'Post fish' : 'Find fish'}</h3><p class="empty" style="padding:0 0 10px">${f ? 'New listings are matched to buyer requirements right away.' : 'Tell us what you need and we will rank the best listings.'}</p><a class="btn" href="#/${f ? 'post' : 'requirement'}">${f ? 'Post fish' : 'Submit requirement'}</a>${f ? '' : ' <a class="sm" href="#/market">Browse fish</a>'}</div></aside>`;
    return {title: 'My Dashboard', html: `<div class="dwrap"><div class="dmain">${hero}${sum}${table}</div>${side}</div>`};
  },
  async post(id) {
    let l = {species: '', quantity_kg: '', price_per_kg: '', min_order_kg: '', location: me.location, freshness: 'fresh', source: 'wild', delivery: 'pickup', caught_at: new Date().toISOString(), notes: '', photos: [], prep_options: ['whole'], bulk_tiers: []};
    if (id) l = await api('GET', '/api/listings/' + encodeURIComponent(id));
    PH.list = (l.photos || []).slice(); PH.rep = -1;
    const opt = (cur, v, label) => `<option value="${v}" ${cur === v ? 'selected' : ''}>${label}</option>`;
    const pcs = Object.entries(PREP).map(([k, v]) => `<label class="chk"><input type="checkbox" name="prep_opt" value="${k}" ${(l.prep_options || ['whole']).includes(k) ? 'checked' : ''}> ${v}</label>`).join('');
    return {title: id ? 'Edit listing' : 'Post fish', html: `<div class="card form" style="max-width:700px"><form data-form="post"><div class="err-msg" id="err"></div>
    <input type="hidden" name="id" value="${id ? esc(id) : ''}">
    <span class="lbl2">Photos of your fish <small id="phcount" class="muted"></small></span>
    <div class="drop2"><div class="phbtns"><button type="button" class="sm" data-act="phCam">📷 Take photo</button><button type="button" class="sm" data-act="phGal">${GAL_ICON} Choose from gallery</button></div>
      <input type="file" id="phCam" accept="image/*" capture="environment" hidden><input type="file" id="phGal" accept="image/*" multiple hidden><input type="file" id="phRep" accept="image/*" hidden>
      <div id="phgrid" class="phgrid"></div><small>Add as many photos as you like. The first one is the main photo buyers see in Browse fish. Photos are shrunk automatically.</small></div>
    <label>Species${cb(`name="species" required placeholder="Tilapia" value="${esc(l.species)}"`, 'SPECIES')}</label>
    <div class="g"><label>Quantity available (kg)<input type="number" name="quantity_kg" min="1" step="any" required value="${esc(l.quantity_kg)}"></label><label>Regular price per kg (₱)<input type="number" name="price_per_kg" min="1" step="any" required value="${esc(l.price_per_kg)}"></label></div>
    <div class="g"><label>Minimum order (kg, optional)<input type="number" name="min_order_kg" min="0" step="any" value="${l.min_order_kg ? esc(l.min_order_kg) : ''}"></label><label>Location${cb(`name="location" required value="${esc(l.location)}"`, 'PLACES')}</label></div>
    <fieldset class="fs"><legend>Fish preparation you offer</legend><p class="fine">Buyers can only choose what you tick here. Tick only <b>Whole</b> if you do not clean, scale or cut.</p>
      <div class="chks">${pcs}</div><div class="phbtns"><button type="button" class="sm" data-act="prepWhole">Whole only</button><button type="button" class="sm" data-act="prepAll">All three</button></div></fieldset>
    <fieldset class="fs"><legend>Bulk discounts (optional)</legend><p class="fine">Reward bigger orders. Pick a <b>price per kg</b> (e.g. 5 kg and above: ₱130/kg) or a <b>fixed total</b> (e.g. ₱420 for 5 kg). If there is none, the regular price is used.</p>
      <div id="tiers">${(l.bulk_tiers || []).map(tierRow).join('')}</div><button type="button" class="sm" data-act="tierAdd">+ Add bulk discount</button></fieldset>
    <div class="g"><label>Freshness<select name="freshness">${opt(l.freshness, 'fresh', 'Fresh (caught today)')}${opt(l.freshness, 'good', 'Good')}${opt(l.freshness, 'fair', 'Fair')}</select></label>
      <label>Source<select name="source">${opt(l.source, 'wild', 'Wild-caught')}${opt(l.source, 'farmed', 'Farm-raised')}</select></label></div>
    <div class="g"><label>Delivery<select name="delivery">${opt(l.delivery, 'pickup', 'Buyer picks up')}${opt(l.delivery, 'delivery', 'I can deliver')}${opt(l.delivery, 'both', 'Pickup or delivery')}</select></label>
      <label>When was it caught or harvested?<input type="datetime-local" name="caught_at" required max="${toLocalInput()}" value="${toLocalInput(l.caught_at)}"></label></div>
    <label>Notes (optional)<textarea name="notes" rows="2" maxlength="300" placeholder="Size, how it was kept, best time to pick up">${esc(l.notes)}</textarea></label>
    <button class="btn">${id ? 'Save changes' : 'Post fish'}</button> ${id ? '<a class="sm" href="#/listings">Cancel</a>' : ''}</form></div>`, after: drawPhotos};
  },
  async listings() {
    const rows = await api('GET', '/api/listings');
    LIST = {rows, table: listingTable};
    return {title: 'Manage listings', html: `<div class="card"><div class="lhead">${rows.length ? searchBar() : '<span></span>'}<a class="btn" href="#/post">Post fish</a></div><div id="lres">${listingTable(rows, false)}</div></div>`};
  },
  requirement: async () => ({title: 'Submit requirement', html: `<div class="card form"><form data-form="requirement"><div class="err-msg" id="err"></div>
    <label>Species wanted${cb(`name="species" required placeholder="Tilapia"`, 'SPECIES')}</label>
    <div class="g"><label>Quantity needed (kg)<input type="number" name="quantity_kg" min="1" step="any" required></label><label>Highest price per kg (₱)<input type="number" name="max_price_per_kg" min="1" step="any" required></label></div>
    <div class="g"><label>Your location${cb(`name="location" required value="${esc(me.location)}"`, 'PLACES')}</label><label>Lowest freshness<select name="min_freshness"><option value="good">Good</option><option value="fresh">Fresh only</option><option value="fair">Fair is fine</option></select></label></div>
    <button class="btn">Find matches</button></form></div>`}),
  async requirements() {
    const rows = await api('GET', '/api/requirements');
    LIST = {rows, table: reqTable};
    return {title: 'Manage requirements', html: `<div class="card">${rows.length ? `<div class="lhead">${searchBar()}</div>` : ''}<div id="lres">${reqTable(rows, false)}</div></div>`};
  },
  async matches() {
    const rows = await api('GET', '/api/matches');
    LIST = {rows, table: matchTable};
    return {title: 'Matching results', html: `<div class="card"><div class="lhead">${rows.length ? searchBar() : '<span></span>'}${fisher() ? '' : '<button class="sm" data-act="rematch">Refresh matches</button>'}</div><div id="lres">${matchTable(rows, false)}</div></div>`};
  },
  async listing(id) {
    const l = await api('GET', '/api/listings/' + encodeURIComponent(id));
    window._lst = l; window._gal = l.photos || [];
    const dv = {pickup: 'Buyer picks up', delivery: 'Delivery available', both: 'Pickup or delivery'}[l.delivery] || '';
    const gal = l.photos.length ? `<img class="dphoto" id="galMain" src="${esc(l.photos[0])}" alt="${esc(l.species)}">${l.photos.length > 1 ? `<div class="gthumbs">${l.photos.map((u, i) => `<button type="button" class="${i === 0 ? 'on' : ''}" data-act="galPick" data-id="${i}"><img src="${esc(u)}" alt="Photo ${i + 1}"></button>`).join('')}</div>` : ''}` : FISH;
    const bulk = l.bulk_tiers.length ? `<div class="bulkbox"><b>Bulk discounts</b><ul>${l.bulk_tiers.map(t => `<li>${tierText(t)}</li>`).join('')}</ul><small>Regular price: ${peso(l.price_per_kg)} per kg</small></div>` : '';
    const prepList = `<span>• Preparation: ${l.prep_options.map(k => PREP[k]).join(' · ')}</span>`;
    const prepPick = l.prep_options.length === 1 ? `<input type="hidden" name="prep" value="${l.prep_options[0]}"><p class="fine">Preparation: <b>${PREP[l.prep_options[0]]}</b> (the seller does not offer cleaning or cutting)</p>`
      : `<span class="lbl2">How should it be prepared?</span><div class="chks">${l.prep_options.map((k, i) => `<label class="chk"><input type="radio" name="prep" value="${k}" ${i === 0 ? 'checked' : ''} required> ${PREP[k]}</label>`).join('')}</div>`;
    const buy = me.role === 'buyer' ? (l.status === 'active' ? `<form class="buy" data-form="buy"><div class="err-msg" id="err"></div><input type="hidden" name="listing_id" value="${l.id}">${prepPick}
        <span class="lbl2">How will you get it?</span><div class="chks"><label class="chk"><input type="radio" name="method" value="pickup" checked> Pickup</label><label class="chk"><input type="radio" name="method" value="delivery"> Delivery</label></div>
        <div id="delivBox" hidden><label>Delivery address<input name="address" maxlength="150" autocomplete="street-address" placeholder="Zone or street, barangay, town"></label><label>Landmark<input name="landmark" maxlength="100" placeholder="Example: blue gate near the chapel"></label><p class="fine">Only the seller of this order will see this.</p></div>
        <label>How many kg do you want?<input name="kg" id="buyKg" type="number" step="0.1" min="${l.min_order_kg || 0.1}" max="${l.quantity_kg}" required></label>
        <div id="quote" class="quote"><small>Enter the kg to see your price.</small></div><button class="btn" id="buyBtn">Buy now</button></form>` : '<p class="empty">This fish is sold out.</p>') : '';
    const o = l.owner;
    return {title: 'Fish listing details', html: `<div class="card feat" style="max-width:520px">${gal}<h2>${esc(l.species)}</h2>
      <div class="agos">${agoTag('Caught', l.caught_at || l.catch_date, 'caught')}${l.updated_at ? agoTag('Listing updated', l.updated_at, 'upd') : ''}</div>
      <div class="facts"><span>• ${kg(l.quantity_kg)} available</span><span>• ${peso(l.price_per_kg)} per kg</span><span>• ${esc(l.location)}</span><span>• ${cap(esc(l.freshness))}</span><span>• ${l.source === 'farmed' ? 'Farm-raised' : 'Wild-caught'}</span><span>• ${dv}</span>${prepList}${l.min_order_kg > 0 ? `<span>• Minimum order ${kg(l.min_order_kg)}</span>` : ''}</div>${bulk}
      ${l.notes ? `<p class="empty" style="text-align:left">${esc(l.notes)}</p>` : ''}
      <div class="contact"><div class="crow">${uLink(l.owner_id, av(o, 'md'))}<div><b><a href="#/seller/${l.owner_id}">${esc(o.name)}</a></b><br>${rated(o.rating || 0, o.reviews || 0)}</div></div>${o.bio ? `<p class="obio">${esc(o.bio)}</p>` : ''}${esc(o.location)}<br>${esc(o.phone)}<br>${esc(o.email)}<br><a class="sm" style="margin-top:8px" href="#/seller/${l.owner_id}">Seller profile and reviews</a></div>
      ${buy}
      ${me.role === 'buyer' ? `<button type="button" class="sm del" data-act="reportUser" data-id="${l.owner_id}">Report this account</button>` : ''}
      <a class="link" href="#/${fisher() && l.owner_id === me.id ? 'listings' : 'market'}">${fisher() && l.owner_id === me.id ? 'Back to my listings' : 'Back to browse fish'}</a></div>`};
  },
  async history() {
    const all = await api('GET', '/api/orders?view=all'), st = {reserved: 'Reserved', completed: 'Completed', cancelled: 'Cancelled'};
    const arch = all.filter(o => o.hist_state === 'archived'), act = all.filter(o => o.hist_state !== 'archived'), rows = HIST_TAB === 'archived' ? arch : act;
    const tabs = `<div class="seg" role="tablist" style="margin-bottom:14px"><button type="button" role="tab" class="${HIST_TAB === 'active' ? 'on' : ''}" data-act="histTab" data-id="active">Active (${act.length})</button><button type="button" role="tab" class="${HIST_TAB === 'archived' ? 'on' : ''}" data-act="histTab" data-id="archived">Archived (${arch.length})</button></div>`;
    const price = o => o.discount > 0 ? `<b>${peso(o.total)}</b><br><small><s>${peso(o.regular_total)}</s> saved ${peso(o.discount)}</small>` : peso(o.total);
    const acts = o => [
      o.status === 'reserved' && fisher() && !o.accepted ? `<button type="button" class="sm" data-act="orderAccept" data-id="${o.id}">Accept</button>` : '',
      o.status === 'reserved' && fisher() && o.accepted && !o.delivery && o.method === 'pickup' ? `<button type="button" class="sm" data-act="orderArrived" data-id="${o.id}">📍 Ready for pickup</button>` : '',
      o.status === 'reserved' && fisher() && o.accepted && !o.delivery && o.method !== 'pickup' ? `<button type="button" class="sm" data-act="orderOnway" data-id="${o.id}">🚚 On the way</button>` : '',
      o.status === 'reserved' && fisher() && o.delivery === 'on_way' ? `<button type="button" class="sm" data-act="orderArrived" data-id="${o.id}">📍 Arrived</button>` : '',
      o.status === 'reserved' && fisher() && o.accepted ? `<button type="button" class="sm" data-act="orderDone" data-id="${o.id}">Mark completed</button>` : '',
      o.status === 'reserved' ? `<button type="button" class="sm del" data-act="orderCancel" data-id="${o.id}">${fisher() && !o.accepted ? 'Decline' : 'Cancel'}</button>` : '',
      `<a class="sm" href="#/chat/${o.id}">💬 Message</a>`,
      (ORDERS[o.id] = o, `<button type="button" class="sm" data-act="orderInfo" data-id="${o.id}">📅 Details${o.proof && !o.paid ? ' •' : ''}</button>`),
      !fisher() && o.status === 'completed' ? (o.my_rating ? `<span class="rev">${stars(o.my_rating)}</span>` : `<button type="button" class="sm" data-act="reviewAsk" data-id="${o.id}">★ Rate seller</button>`) : '',
      o.status !== 'reserved' ? (o.hist_state === 'archived' ? `<button type="button" class="sm" data-act="unarchive" data-id="${o.id}">Unarchive</button>` : `<button type="button" class="sm" data-act="archive" data-id="${o.id}">Archive</button>`) : ''].join(' ');
    const body = rows.length ? `<div class="tw"><table><thead><tr><th>Date</th><th>Fish</th><th>Preparation</th><th>Quantity</th><th>Total</th><th>${fisher() ? 'Buyer' : 'Seller'}</th><th>Status</th><th></th></tr></thead><tbody>${rows.map(o => `<tr><td>${esc(String(o.created_at).slice(0, 10))}</td><td>${esc(o.species)}${o.method === 'delivery' ? `<br><small style="display:block;min-width:150px;white-space:normal">🚚 ${esc(o.address)}<br>Landmark: ${esc(o.landmark)}<br><a href="${esc(mapLink(o))}" target="_blank" rel="noopener">🗺 Map</a></small>` : o.method === 'pickup' ? '<br><small>🧺 Pickup</small>' : ''}</td><td>${esc(PREP[o.prep] || PREP.whole)}</td><td>${kg(o.quantity_kg)}</td><td>${price(o)}</td><td>${uLink(fisher() ? o.buyer_id : o.seller_id, esc(o.other_name))}<br><small>${esc(o.other_phone)}</small></td><td><span class="badge">${o.status === 'reserved' ? (o.delivery === 'arrived' ? (o.method === 'pickup' ? 'Ready for pickup' : 'Arrived') : o.delivery === 'on_way' ? 'On the way' : o.accepted ? 'Accepted' : 'Waiting for seller') : st[o.status]}</span></td><td style="white-space:nowrap">${acts(o)}</td></tr>`).join('')}</tbody></table></div>`
      : `<p class="empty">${HIST_TAB === 'archived' ? 'Nothing archived. Archive finished orders to tidy up your history.' : (fisher() ? 'No sales yet.' : 'You have not bought anything yet.')}</p>`;
    return {title: fisher() ? 'Sales history' : 'Purchase history', html: `<div class="card">${tabs}${body}<p class="fine" style="margin-top:12px">Finished orders older than <b>${me.history_days || 30} days</b> move to Archived, and archived records are removed from your view after another ${me.history_days || 30} days. <a href="#/settings">Change history retention</a></p></div>`};
  },
  async seller(id) {
    const s = await api('GET', '/api/sellers/' + encodeURIComponent(id));
    if (s.role !== 'fisherfolk') return buyerProfile(s);
    const bars = [5, 4, 3, 2, 1].map(n => `<div class="bar"><span>${n}★</span><i><b style="width:${s.count ? Math.round(100 * s.stars[n] / s.count) : 0}%"></b></i><span>${s.stars[n]}</span></div>`).join('');
    const revs = s.reviews.length ? s.reviews.map(r => `<div class="review"><div class="crow">${uLink(r.buyer_id, av({name: r.buyer_name, avatar: r.buyer_avatar}, 'sm'))}<div><b>${uLink(r.buyer_id, esc(r.buyer_name))}</b><br>${stars(r.rating)} <small class="muted">${esc(String(r.created_at).slice(0, 10))}</small></div></div>${r.comment ? `<p>${esc(r.comment)}</p>` : ''}</div>`).join('') : '<p class="empty">No reviews yet. Buyers can rate this seller after a completed order.</p>';
    FEED.params = {seller: id}; const fd = await api('GET', '/api/feed?seller=' + encodeURIComponent(id)); FEED.posts = fd.posts; FEED.more = fd.more;
    const lst = `<div id="pfeed">${postsHtml(fd.posts)}</div><div id="pmore">${moreBtn()}</div>`;
    return {title: 'Seller profile', html: `<div class="pgrid"><div class="card pcard"><span class="pav" data-uid="${s.id}"><div class="av xl">${avInner(s)}</div></span><h2>${esc(s.name)}</h2><span class="badge">Fisherfolk</span>${vBadge(s.verified)}
      <div class="bigrate">${s.count ? `<b>${s.avg}</b> ${stars(s.avg, 'lg')}<div><small>${s.count} ${s.count === 1 ? 'review' : 'reviews'}</small></div>` : '<small class="muted">No reviews yet</small>'}</div>${s.count ? `<div class="bars">${bars}</div>` : ''}
      <p class="pbio">${s.bio ? esc(s.bio) : 'This seller has not written anything about themselves yet.'}</p><ul class="pinfo"><li>${ico('pin')}${esc(s.location)}</li></ul>
      ${followBox(s)}
      ${s.chat_order_id ? `<a class="btn" href="#/dm/${s.id}">💬 Message seller</a>` : (me.role === 'buyer' && !s.can_dm ? '<p class="fine">You can message this seller once you have an order with them.</p>' : '')}
      <p class="since">Member since ${esc(String(s.created_at).slice(0, 10))}</p></div>
      <div><div class="card"><h3 class="dh" style="margin-top:0">Ratings and reviews</h3>${revs}</div><div class="card" style="margin-top:18px"><h3 class="dh" style="margin-top:0">Posts</h3>${lst}</div></div></div>`};
  },
  async messages() {
    const rows = await api('GET', '/api/chats');
    const row = c => `<a class="convo crow2 ${c.unread ? 'unread' : ''}" href="#/dm/${c.other_id}" data-name="${esc(c.name.toLowerCase())}"><span class="pav" data-uid="${c.other_id}">${av({name: c.name, avatar: c.avatar}, 'md')}</span><div class="ctxt"><b>${esc(c.name)}</b><span>${c.last_body ? (c.mine ? 'You: ' : '') + esc(c.last_body.slice(0, 60)) : 'Say hello'} · <small>${esc(fmtTime(c.last_at))}</small></span></div>${c.unread ? `<span class="nbadge">${c.unread}</span>` : ''}</a>`;
    return {title: 'Chats', html: `<div class="card chatlist"><input id="chatQ" type="search" placeholder="Search..." aria-label="Search chats"><div id="chatRows">${rows.length ? rows.map(row).join('') : '<p class="empty">No chats yet. Order a fish, or follow each other with someone, to start chatting.</p>'}</div></div>`};
  },
  async chat(id) {  // old links point to an order: open the chat with that person
    const t = await api('GET', '/api/orders/' + encodeURIComponent(id) + '/messages');
    history.replaceState(null, '', '#/dm/' + t.other.id);
    return priv.dm(String(t.other.id));
  },
  async admin() {
    const rows = await api('GET', '/api/admin/users'), s = await api('GET', '/api/admin/stats');
    const boxes = [['Buyers', s.buyers], ['Sellers', s.sellers], ['Active listings', s.listings], ['Orders', s.orders], ['Completed sales', peso(s.sales)]].map(([l, v]) => `<div class="card" style="flex:1;min-width:130px;padding:16px"><small>${l}</small><div style="font-size:24px;font-weight:800">${v}</div></div>`).join('');
    const top = s.top.length ? s.top.map(t => `${esc(t.species)} (${kg(t.kg)})`).join(' · ') : 'No orders yet';
    return {title: 'Users', html: `<div style="display:flex;flex-wrap:wrap;gap:12px;margin-bottom:12px">${boxes}</div><div class="card" style="margin-bottom:12px"><b>Most ordered fish:</b> ${top}</div><div class="card" style="margin-bottom:12px"><form data-form="announce"><div class="err-msg" id="err"></div><label><b>📢 Announcement to everyone</b><textarea name="text" rows="3" maxlength="220" style="display:block;width:100%;box-sizing:border-box;margin:8px 0;padding:10px;border:1px solid var(--line);border-radius:10px;font:inherit;background:transparent;color:inherit" required placeholder="Example: Storm warning. Do not go out to sea today."></textarea></label><button class="btn">Send to all users</button></form></div><div class="card"><p class="empty" style="text-align:left">Ban fake accounts here. A banned account is logged out, can never log in, and its listings are removed.</p><div class="tw"><table><thead><tr><th>Name</th><th>Email / phone</th><th>Role</th><th>Location</th><th>Reports</th><th>Orders</th><th>Status</th><th></th></tr></thead><tbody>${rows.map(u => `<tr><td>${uLink(u.id, esc(u.name))}${vBadge(u.verified)}</td><td>${esc(u.email)}<br><small>${esc(u.phone)}</small></td><td>${esc(u.role)}</td><td>${esc(u.location)}</td><td>${u.reports}</td><td>${u.orders}</td><td>${u.banned ? `<span class="badge" style="background:#fde2e2;color:#b42318">Banned</span><br><small>${esc(u.ban_reason)}</small>` : '<span class="badge">Active</span>'}</td><td>${u.role === 'fisherfolk' && !u.banned ? `<button type="button" class="sm" data-act="${u.verified ? 'unverifyUser' : 'verifyUser'}" data-id="${u.id}">${u.verified ? 'Remove badge' : 'Verify'}</button> ` : ''}${u.banned ? `<button type="button" class="sm" data-act="unbanUser" data-id="${u.id}">Unban</button>` : `<button type="button" class="sm del" data-act="banUser" data-id="${u.id}">Ban</button>`}</td></tr>`).join('')}</tbody></table></div></div>`};
  },
  async activity() {
    const rows = await api('GET', '/api/admin/activity'), people = new Map();
    rows.forEach(a => { if (!people.has(a.user_id)) people.set(a.user_id, {name: a.name, list: []}); people.get(a.user_id).list.push(a); });
    return {title: 'Activity', html: people.size ? `<p class="fine" style="margin-top:0">One box per person. Tap a name to open it. Showing the latest 200 actions.</p>${[...people].map(([id, p]) => `<details class="card actbox"><summary><span class="actname" data-uid="${id}">${esc(p.name)}</span><small>${p.list.length} ${p.list.length === 1 ? 'action' : 'actions'} · latest ${agoTag('', p.list[0].created_at)}</small></summary>
      <a class="link" href="#/seller/${id}">View profile</a><ul>${p.list.map(a => `<li><b>${esc(a.kind)}</b> ${esc(a.detail)}<small>${agoTag('', a.created_at)}</small></li>`).join('')}</ul></details>`).join('')}` : '<div class="card"><p class="empty">No activity yet.</p></div>'};
  },
  async market() {
    window._market = await api('GET', '/api/market');
    return {title: 'Browse fish', html: `<div class="card" style="margin-bottom:20px"><div class="filters">${cb('id="mq" placeholder="Search fish, e.g. Tilapia" aria-label="Search fish"', 'SPECIES')}${cb('id="ml" placeholder="Search location" aria-label="Location"', 'PLACES')}<input id="mp" type="number" min="0" placeholder="Max price/kg" aria-label="Max price per kg"><select id="ms" aria-label="Sort"><option value="new">Newest</option><option value="low">Lowest price</option><option value="qty">Most available</option></select></div></div><div id="mgrid" class="mgrid">${marketCards(window._market)}</div>`};
  },
  profile: async () => {
    avState.changed = false; avState.value = '';
    const since = me.created_at ? String(me.created_at).slice(0, 10) : '';
    return {title: 'Profile', html: `<div class="pgrid">
    <div class="card pcard"><div class="av xl" id="avPrev">${avInner(me)}</div>
      <h2>${esc(me.name)}</h2><span class="badge">${roleName(me.role)}</span>
      <p class="pbio">${me.bio ? esc(me.bio) : 'You have not written anything about yourself yet.'}</p>
      <div class="pacts"><button type="button" class="sm" data-act="pickAvatarCam">📷 Take photo</button><button type="button" class="sm" data-act="pickAvatar">${GAL_ICON} Choose from gallery</button><button type="button" class="sm del" data-act="rmAvatar">Remove</button></div>
      <input type="file" id="avFile" accept="image/*" hidden><input type="file" id="avCam" accept="image/*" capture="user" hidden>
      <p class="phint">Pick a picture, then press <b>Save changes</b> to keep it.</p>
      <ul class="pinfo"><li>${ico('pin')}${esc(me.location)}</li><li>${ico('phone')}${esc(me.phone)}</li><li>${ico('mail')}${esc(me.email)}</li></ul>
      ${since ? `<p class="since">Member since ${esc(since)}</p>` : ''}</div>
    <div class="card form"><form data-form="profile"><div class="err-msg" id="err"></div>
      <label>Name<input name="name" required value="${esc(me.name)}"></label>
      <div class="g"><label>Mobile number<input name="phone" required value="${esc(me.phone)}"></label><label>Location${cb(`name="location" required value="${esc(me.location)}"`, 'PLACES')}</label></div>
      <label>About you (optional)<textarea name="bio" rows="4" maxlength="300" placeholder="Tell buyers or sellers who you are: what you catch or buy, where, and when you are available.">${esc(me.bio || '')}</textarea></label>
      <div class="g"><label>Email<input value="${esc(me.email)}" readonly></label><label>Account type<input value="${roleName(me.role)}" readonly></label></div>
      <button class="btn">Save changes</button></form></div></div>`};
  },
  settings: async () => {
    const keys = await api('GET', '/api/passkeys'), t = getTheme(), problem = passkeyOk() ? passkeyHostProblem() : '';
    return {title: 'Settings', html: `<div class="sgrid">
    <div class="card"><h3 class="sh">Appearance</h3><p class="sp2">Choose how FishMatch looks on this device.</p>
      <div class="seg" role="radiogroup" aria-label="Theme">${[['light', 'Light', 'sun'], ['dark', 'Dark', 'moon'], ['auto', 'Match my device', 'monitor']].map(([v, l, i]) => `<button type="button" role="radio" aria-checked="${t === v}" class="${t === v ? 'on' : ''}" data-act="theme" data-id="${v}">${ico(i)}${l}</button>`).join('')}</div></div>
    ${me.is_admin ? '' : `<div class="card"><h3 class="sh">History retention</h3><p class="sp2">How many days your order history stays in Active History. Finished orders older than this move to Archived, and archived records leave your view after the same number of days. Nothing is deleted from the other person's history. Default: 30 days.</p>
      <form data-form="retention" class="rform"><div class="err-msg" id="err"></div><label>Keep history for (days)<input type="number" name="days" min="1" max="365" step="1" required value="${me.history_days || 30}"></label><button class="btn">Save</button></form></div>`}
    <div class="card"><h3 class="sh">Log in with fingerprint</h3><p class="sp2">Use your phone or laptop's fingerprint, face or PIN instead of typing a password. Your fingerprint never leaves your device. FishMatch only keeps a public key.</p>
      ${keys.length ? `<ul class="pklist">${keys.map(k => `<li>${ico('finger')}<div><b>${esc(k.label)}</b><small>Added ${esc(String(k.created_at).slice(0, 10))}${k.last_used ? ' · last used ' + esc(String(k.last_used).slice(0, 10)) : ''}</small></div><button type="button" class="sm del" data-act="passkeyDel" data-id="${k.id}">Remove</button></li>`).join('')}</ul>` : '<p class="empty" style="padding:8px 0">No fingerprint added yet.</p>'}
      ${passkeyOk() ? '<button type="button" class="btn" data-act="passkeyAdd">Add fingerprint on this device</button>' : '<p class="fine">This browser does not support fingerprint login.</p>'}
      ${problem ? `<p class="warnbox">${esc(problem)}</p>` : ''}</div>
    ${me.is_admin ? '' : `<div class="card danger"><h3 class="sh">Delete account</h3><p class="sp2">This permanently deletes your account, ${fisher() ? 'all your fish listings' : 'all your requirements'} and your matches. It cannot be undone.</p>
      <button type="button" class="btn red" data-act="deleteAsk">Delete my account</button></div>`}</div>`};
  }
};
const ALLOWED = {admin: ['admin', 'activity', 'market', 'viewpost', 'seller', 'listing', 'profile', 'settings', 'notifications'], fisherfolk: ['people', 'saved', 'dm', 'prices', 'dashboard', 'market', 'post', 'listings', 'matches', 'profile', 'settings', 'listing', 'seller', 'messages', 'chat', 'notifications', 'viewpost'], buyer: ['people', 'saved', 'dm', 'prices', 'notifications', 'viewpost', 'dashboard', 'market', 'requirement', 'requirements', 'matches', 'profile', 'settings', 'listing', 'seller', 'messages', 'chat']};

/* ---------- actions ---------- */
const forms = {
  async buy(d) {
    const l = window._lst, k = parseFloat(d.kg), q = l ? quoteJS(l.price_per_kg, l.bulk_tiers, k) : null;
    if (q && !confirm(`Confirm order: ${kg(k)} ${l.species} (${PREP[d.prep] || ''})\n${d.method === 'delivery' ? 'Deliver to: ' + d.address + ' (' + d.landmark + ')' : 'Pickup'}\nTotal: ${peso(q.total)}${q.save > 0 ? ` (you save ${peso(q.save)})` : ''}`)) return;
    const r = await api('POST', '/api/orders', d); toast(`Order placed: ${peso(r.total)}${r.discount > 0 ? ` (saved ${peso(r.discount)})` : ''}.`); go('#/history');
  },
  async review(d) { await api('POST', `/api/orders/${d.order_id}/review`, {rating: d.rating, comment: d.comment}); closeModal(); toast('Thank you for your review!'); render(); },
  async retention(d) { const r = await api('PUT', '/api/settings/history', d); me.history_days = r.history_days; toast(`History will be kept for ${r.history_days} days.`); },
  async send(d) {
    const r = await api('POST', CHAT.url, d), box = $('#msgs'); if (!box) return;
    const nm = $('#nomsg'); if (nm) nm.remove();
    if (!box.querySelector(`[data-mid="${r.id}"]`)) box.insertAdjacentHTML('beforeend', msgHtml(r));
    box.scrollTop = box.scrollHeight; const i = document.querySelector('.cform [name=body]'); i.value = ''; i.style.height = 'auto'; i.focus();
  },
  async register(d) { d.name = (d.first + ' ' + d.last).trim(); me = await api('POST', '/api/register', d); go('#/dashboard'); },
  async forgot(d) { const r = await api('POST', '/api/password/forgot', d); RESET = {email: d.email.trim().toLowerCase(), emailOk: r.email_configured}; render(); },
  async reset(d) {
    await api('POST', '/api/password/reset', {email: RESET.email, code: d.code, password: d.password});
    forgetLocal(RESET.email); RESET = {}; toast('Password changed. Please log in.'); go('#/login/new');
  },
  async googleFinish(d) { me = await api('POST', '/api/google/complete', {...d, ticket: GOOGLE.ticket}); GOOGLE = null; go('#/dashboard'); },
  async deleteAccount(d) {
    await api('DELETE', '/api/me', d); forgetLocal(me.email); me = null; closeModal(); toast('Your account was deleted.'); go('#/');
  },
  async login(d) {
    delete d.remember;
    me = await api('POST', '/api/login', d);
    go('#/dashboard');
  },
  async post(d) {
    const id = d.id; delete d.id;
    d.photos = PH.list.slice(); delete d.photo;
    d.prep_options = [...document.querySelectorAll('input[name=prep_opt]:checked')].map(c => c.value); delete d.prep_opt;
    if (!d.prep_options.length) throw new Error('Choose at least one fish preparation option (Whole is the simplest).');
    d.bulk_tiers = [...document.querySelectorAll('#tiers .tier')].map(r => ({min_kg: r.querySelector('.t-min').value, mode: r.querySelector('.t-mode').value, value: r.querySelector('.t-val').value})).filter(t => t.min_kg || t.value);
    if (d.caught_at) { d.catch_date = d.caught_at.slice(0, 10); d.caught_at = new Date(d.caught_at).toISOString(); }
    if (id) { await api('PUT', '/api/listings/' + id, d); toast('Listing updated.'); }
    else { await api('POST', '/api/listings', d); toast('Fish posted.'); }
    go('#/listings');
  },
  async requirement(d) { const r = await api('POST', '/api/requirements', d); toast(r.matches ? `Found ${r.matches} matching listing${r.matches > 1 ? 's' : ''}.` : 'Requirement saved. No matches yet.'); go('#/matches'); },
  async profile(d) { if (avState.changed) d.avatar = avState.value; me = await api('PUT', '/api/me', d); refreshSaved(me); toast('Profile saved.'); render(); }
};
const actions = {
  async histTab(v) { HIST_TAB = v; render(); },
  async archive(id) { await api('POST', `/api/orders/${id}/archive`); toast('Moved to Archived.'); render(); },
  async unarchive(id) { await api('POST', `/api/orders/${id}/unarchive`); toast('Moved back to Active.'); render(); },
  async reviewAsk(id) {
    $('#modal').innerHTML = `<div class="mdl"><div class="mbox"><h3>Rate this seller</h3><form data-form="review"><div class="err-msg" id="err"></div><input type="hidden" name="order_id" value="${id}">
      <div class="starpick">${[5, 4, 3, 2, 1].map(n => `<input type="radio" id="st${n}" name="rating" value="${n}" required><label for="st${n}" title="${n} stars">★</label>`).join('')}</div>
      <label>Your review (optional)<textarea name="comment" rows="3" maxlength="500" placeholder="How was the fish and the service?"></textarea></label>
      <div class="mact"><button type="button" class="sm" data-act="closeModal">Cancel</button><button class="btn">Submit review</button></div></form></div></div>`;
  },
  async phCam() { $('#phCam').click(); },
  async phGal() { $('#phGal').click(); },
  async phRep(i) { PH.rep = +i; $('#phRep').click(); },
  async phMain(i) { i = +i; PH.list.unshift(PH.list.splice(i, 1)[0]); drawPhotos(); },
  async phLeft(i) { i = +i; if (i > 0) { [PH.list[i - 1], PH.list[i]] = [PH.list[i], PH.list[i - 1]]; drawPhotos(); } },
  async phRight(i) { i = +i; if (i < PH.list.length - 1) { [PH.list[i + 1], PH.list[i]] = [PH.list[i], PH.list[i + 1]]; drawPhotos(); } },
  async phDel(i) { PH.list.splice(+i, 1); drawPhotos(); },
  async prepWhole() { document.querySelectorAll('input[name=prep_opt]').forEach(c => c.checked = c.value === 'whole'); },
  async prepAll() { document.querySelectorAll('input[name=prep_opt]').forEach(c => c.checked = true); },
  async tierAdd() { $('#tiers').insertAdjacentHTML('beforeend', tierRow()); },
  async tierDel() { /* handled in click listener below */ },
  async galPick(i) { $('#galMain').src = window._gal[+i]; document.querySelectorAll('.gthumbs button').forEach((b, n) => b.classList.toggle('on', n === +i)); },
  async pickAvatarCam() { $('#avCam').click(); },
  async orderAccept(id) { await api('POST', '/api/orders/' + id + '/accept'); toast('Order accepted.'); render(); },
  async orderDone(id) { await api('POST', '/api/orders/' + id + '/complete'); toast('Marked as completed.'); render(); },
  async orderCancel(id) { if (!confirm('Cancel this order? The kg go back on sale.')) return; await api('POST', '/api/orders/' + id + '/cancel'); toast('Order cancelled.'); render(); },
  async banUser(id) { const reason = prompt('Why are you banning this account?', 'Fake account'); if (reason === null) return; await api('POST', '/api/admin/ban', {user_id: id, reason}); toast('Account banned.'); render(); },
  async verifyUser(id) { await api('POST', '/api/admin/verify', {user_id: id, on: true}); toast('Seller verified.'); render(); },
  async unverifyUser(id) { await api('POST', '/api/admin/verify', {user_id: id, on: false}); toast('Badge removed.'); render(); },
  async unbanUser(id) { if (!confirm('Unban this account?')) return; await api('POST', '/api/admin/unban', {user_id: id}); toast('Account unbanned.'); render(); },
  async reportUser(id) { const reason = prompt('Why are you reporting this account?'); if (!reason) return; await api('POST', '/api/users/' + id + '/report', {reason}); toast('Thanks. An admin will review this account.'); },
  async pickPhoto() { $('#photoFile').click(); },
  async pickAvatar() { $('#avFile').click(); },
  async rmAvatar() { avState.value = ''; avState.changed = true; $('#avPrev').textContent = (me.name || '?')[0].toUpperCase(); toast('Picture removed. Press Save changes to keep this.'); },
  async clearSearch() { $('#lq').value = ''; $('#ll').value = ''; drawList(); },
  async rmPhoto() { $('#photoVal').value = ''; photoState.changed = true; $('#prev').textContent = 'No photo yet'; },
  async logout() { await api('POST', '/api/logout'); me = null; closeModal(); go('#/'); },
  async logoutForget() { forgetAccount(me.email); await actions.logout(); },
  async switcher() { openSwitcher(); },
  async theme(v) { try { localStorage.setItem(THEME_KEY, v); } catch (e) {} applyTheme(v); render(); },
  async resetBack() { RESET = {}; render(); },
  async googleCancel() { GOOGLE = null; },
  async googleSetup() { toast(CONFIG && CONFIG.google_client_id ? 'Could not reach Google. Check your internet and try again.' : 'Google login needs setup first: add your Google client ID in backend/config.json (see README).', true); },
  async forgetAll() { if (!confirm('Forget all saved logins on this device?')) return; accounts().forEach(a => forgetAccount(a.email)); render(); },
  async passkeyLogin() {
    const prob = passkeyHostProblem(); if (prob) return toast(prob, true);
    const o = await api('POST', '/api/passkey/login/options');
    let c; try { c = await navigator.credentials.get({publicKey: {challenge: b64u.dec(o.challenge), rpId: o.rpId, userVerification: 'required', timeout: 60000}}); } catch (e) { return toast(passkeyErr(e), true); }
    if (!c) return;
    me = await api('POST', '/api/passkey/login', {cid: o.cid, id: c.id, clientDataJSON: b64u.enc(c.response.clientDataJSON), authenticatorData: b64u.enc(c.response.authenticatorData), signature: b64u.enc(c.response.signature)});
    go('#/dashboard');
  },
  async passkeyAdd() {
    const prob = passkeyHostProblem(); if (prob) return toast(prob, true);
    const label = prompt('Name this device (for example: My phone)', /Android|iPhone|iPad/.test(navigator.userAgent) ? 'My phone' : 'This computer'); if (label === null) return;
    const o = await api('POST', '/api/passkeys/options');
    let c; try {
      c = await navigator.credentials.create({publicKey: {challenge: b64u.dec(o.challenge), rp: o.rp,
        user: {id: b64u.dec(o.user.id), name: o.user.name, displayName: o.user.displayName},
        pubKeyCredParams: [{type: 'public-key', alg: -7}, {type: 'public-key', alg: -257}],
        excludeCredentials: o.exclude.map(id => ({type: 'public-key', id: b64u.dec(id)})),
        authenticatorSelection: {authenticatorAttachment: 'platform', residentKey: 'required', requireResidentKey: true, userVerification: 'required'},
        attestation: 'none', timeout: 60000}});
    } catch (e) { return toast(passkeyErr(e), true); }
    if (!c) return;
    await api('POST', '/api/passkeys', {clientDataJSON: b64u.enc(c.response.clientDataJSON), attestationObject: b64u.enc(c.response.attestationObject), label});
    toast('Fingerprint added. You can now log in with it.'); render();
  },
  async passkeyDel(id) { if (!confirm('Remove this fingerprint login?')) return; await api('DELETE', '/api/passkeys/' + id); toast('Removed.'); render(); },
  async deleteAsk() {
    $('#modal').innerHTML = `<div class="mdl"><div class="mbox"><h3>Delete your account?</h3>
      <p class="dtext">This permanently deletes your account and everything in it. ${me.has_password ? 'Type your password to confirm.' : 'Type your email <b>' + esc(me.email) + '</b> to confirm.'}</p>
      <form data-form="deleteAccount"><div class="err-msg" id="err"></div>
      ${me.has_password ? pw('password', 'Your password', 'current-password') : `<input name="confirm" placeholder="${esc(me.email)}" autocomplete="off" required>`}
      <div class="mact"><button type="button" class="sm" data-act="closeModal">Cancel</button><button class="btn red">Yes, delete everything</button></div></form></div></div>`;
  },
  async closeModal() { closeModal(); },
  async addAccount() { await api('POST', '/api/logout'); me = null; closeModal(); go('#/login/new'); },
  async switchTo(email) {
    const a = accounts().find(x => x.email === email); if (!a) return;
    await api('POST', '/api/logout'); me = null;
    try { me = await api('POST', '/api/login/saved', {token: a.token}); refreshSaved(me); closeModal(); go('#/dashboard'); }
    catch (err) { forgetLocal(email); closeModal(); toast('That saved login expired. Please log in again.', true); go('#/login/new'); }
  },
  async quickLogin(email) {
    const a = accounts().find(x => x.email === email); if (!a) return;
    try { me = await api('POST', '/api/login/saved', {token: a.token}); refreshSaved(me); go('#/dashboard'); }
    catch (err) { forgetLocal(email); toast('Your saved login expired. Please log in again.', true); go('#/login/new'); }
  },
  async forgetAcc(email) { if (!confirm('Remove this account from this device?')) return; forgetAccount(email); render(); },
  async sold(id) { await api('POST', `/api/listings/${id}/sold`); toast('Marked as sold.'); render(); },
  async removeMatch(id) { await api('DELETE', '/api/matches/' + id); toast('Match removed.'); render(); },
  async delListing(id) { if (!confirm('Delete this listing?')) return; await api('DELETE', '/api/listings/' + id); toast('Listing deleted.'); render(); },
  async cancelReq(id) { if (!confirm('Cancel this requirement?')) return; await api('DELETE', '/api/requirements/' + id); toast('Requirement cancelled.'); render(); },
  async rematch() { await api('POST', '/api/match'); toast('Matches refreshed.'); render(); }
};
document.addEventListener('submit', async e => {
  const f = e.target.closest('[data-form]'); if (!f) return;
  e.preventDefault();
  const btn = f.querySelector('button:not([type])'), box = f.querySelector('#err');
  if (box) box.classList.remove('show');
  if (btn) btn.disabled = true;
  try { await forms[f.dataset.form](Object.fromEntries(new FormData(f))); }
  catch (err) { if (box) { box.textContent = err.message; box.classList.add('show'); } else toast(err.message, true); }
  if (btn) btn.disabled = false;
});
document.addEventListener('click', e => {
  if (e.target.classList && e.target.classList.contains('mdl')) return closeModal();
  const eye = e.target.closest('[data-eye]');
  if (eye) {
    const i = eye.parentElement.querySelector('input'), show = i.type === 'password';
    i.type = show ? 'text' : 'password'; eye.innerHTML = show ? EYE_OFF : EYE;
    eye.setAttribute('aria-label', show ? 'Hide password' : 'Show password'); return;
  }
  const a = e.target.closest('[data-act]');
  if (a) actions[a.dataset.act](a.dataset.id).catch(err => toast(err.message, true));
});

/* ---------- photos + marketplace helpers ---------- */
const photoState = {changed: false};
function readPhoto(file) {
  return new Promise((res, rej) => {
    if (!file.type.startsWith('image/')) return rej(new Error('Choose an image file.'));
    const fr = new FileReader();
    fr.onerror = () => rej(new Error('Could not read that photo.'));
    fr.onload = () => {
      const img = new Image();
      img.onerror = () => rej(new Error('That image could not be opened.'));
      img.onload = () => {
        const k = Math.min(1, 720 / Math.max(img.width, img.height)), c = document.createElement('canvas');
        c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
        const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(img, 0, 0, c.width, c.height);
        res(c.toDataURL('image/jpeg', .72));
      };
      img.src = fr.result;
    };
    fr.readAsDataURL(file);
  });
}
function marketCards(rows) {
  if (!rows.length) return '<p class="empty">No fish matches your search. Try a different species or location.</p>';
  return rows.map(l => `<a class="mcard" href="#/listing/${l.id}"><div class="mimg">${l.photo ? `<img src="${esc(l.photo)}" alt="${esc(l.species)}" loading="lazy">` : FISH}</div>
    <div class="mbody"><h3>${esc(l.species)}</h3><div class="mprice">${peso(l.price_per_kg)}<small> per kg</small></div>
    <div class="mrate">${l.fisher_reviews ? `${stars(l.fisher_rating)} <small>${l.fisher_rating} (${l.fisher_reviews})</small>` : '<small class="muted">No reviews yet</small>'}</div><div class="mmeta">${l.bulk_tiers && l.bulk_tiers.length ? '<span class="badge bulk">Bulk discount</span>' : ''}<span class="badge">${cap(esc(l.freshness))}</span><span class="badge" style="background:var(--tint);color:var(--deep)">${l.source === 'farmed' ? 'Farm-raised' : 'Wild-caught'}</span><br>${kg(l.quantity_kg)} available · ${esc(l.location)}<br>${agoTag('Caught', l.caught_at || l.catch_date, 'caught')}</div><div class="by">${av({name: l.fisher_name, avatar: l.fisher_avatar}, 'sm')}<span>${esc(l.fisher_name)}</span></div></div></a>`).join('');
}
function drawMarket() { clearTimeout(window._ft); window._ft = setTimeout(reloadFeed, 300); }
document.addEventListener('input', e => {
  if (['mq', 'ml', 'mp', 'ms'].includes(e.target.id)) drawMarket();
  if (['lq', 'll'].includes(e.target.id)) drawList();
  const w = e.target.closest && e.target.closest('.cb'); if (w && e.target.tagName === 'INPUT' && document.activeElement === e.target) cbDraw(w);
});
document.addEventListener('change', async e => {
  if (e.target.id !== 'photoFile' || !e.target.files[0]) return;
  try {
    const url = await readPhoto(e.target.files[0]);
    $('#photoVal').value = url; photoState.changed = true; $('#prev').innerHTML = `<img src="${url}" alt="Fish photo">`;
  } catch (err) { toast(err.message, true); }
});

/* ---------- avatars, searchable dropdowns, list search ---------- */
const avInner = u => u && u.avatar ? `<img src="${esc(u.avatar)}" alt="">` : esc(((u && u.name) || '?')[0].toUpperCase());
const vBadge = v => v ? ' <span title="Verified seller" style="display:inline-block;background:#1b8c85;color:#fff;border-radius:99px;padding:1px 8px;font-size:11px;font-weight:700">✔ Verified</span>' : '';
const uLink = (id, html) => `<a class="plink" href="#/seller/${id}">${html}</a>`;  // tap a name or picture to open the profile
function buyerProfile(s) {
  return {title: 'Profile', html: `<div class="card pcard" style="max-width:520px;margin:0 auto;text-align:center"><span class="pav" data-uid="${s.id}"><div class="av xl">${avInner(s)}</div></span><h2>${esc(s.name)}</h2><span class="badge">Fish buyer</span>
    ${followBox(s)}
    <p class="pbio">${s.bio ? esc(s.bio) : 'This buyer has not written anything about themselves yet.'}</p><ul class="pinfo"><li>${ico('pin')}${esc(s.location)}</li></ul>
    ${s.chat_order_id ? `<a class="btn" href="#/dm/${s.id}">💬 Message buyer</a>` : ''}
    <p class="since">Member since ${esc(String(s.created_at).slice(0, 10))}</p></div>`};
}
const av = (u, size = '') => `<div class="av ${size}">${avInner(u)}</div>`;
const avState = {changed: false, value: ''};
function readAvatar(file) {
  return new Promise((res, rej) => {
    if (!file.type.startsWith('image/')) return rej(new Error('Choose an image file.'));
    const fr = new FileReader();
    fr.onerror = () => rej(new Error('Could not read that picture.'));
    fr.onload = () => {
      const img = new Image();
      img.onerror = () => rej(new Error('That image could not be opened.'));
      img.onload = () => {
        const S = 256, side = Math.min(img.width, img.height), c = document.createElement('canvas');
        c.width = c.height = S;
        const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, S, S);
        x.drawImage(img, (img.width - side) / 2, (img.height - side) / 2, side, side, 0, 0, S, S);
        res(c.toDataURL('image/jpeg', .85));
      };
      img.src = fr.result;
    };
    fr.readAsDataURL(file);
  });
}
document.addEventListener('change', async e => {
  if (e.target.id !== 'avFile' || !e.target.files[0]) return;
  try {
    const url = await uploadImage(e.target.files[0], 256, 0.85);
    avState.value = url; avState.changed = true; $('#avPrev').innerHTML = `<img src="${url}" alt="">`;
  } catch (err) { toast(err.message, true); }
});

/* searchable dropdown: type to filter, click or use arrow keys + Enter. Your own text is still allowed. */
const CB = {PLACES, SPECIES};
const cb = (attrs, key) => `<div class="cb" data-cb="${key}"><input ${attrs} autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false"><ul class="cbl" role="listbox" hidden></ul></div>`;
const hl = (x, q) => { const i = q ? x.toLowerCase().indexOf(q) : -1; return i < 0 ? esc(x) : esc(x.slice(0, i)) + '<mark>' + esc(x.slice(i, i + q.length)) + '</mark>' + esc(x.slice(i + q.length)); };
function cbClose() { document.querySelectorAll('.cbl:not([hidden])').forEach(l => { l.hidden = true; l.previousElementSibling.setAttribute('aria-expanded', 'false'); }); }
function cbDraw(wrap) {
  const input = wrap.querySelector('input'), list = wrap.querySelector('.cbl'), q = input.value.trim().toLowerCase();
  const hits = (CB[wrap.dataset.cb] || []).filter(x => x.toLowerCase().includes(q)).sort((a, b) => b.toLowerCase().startsWith(q) - a.toLowerCase().startsWith(q));
  list.innerHTML = hits.length ? hits.map(x => `<li role="option" data-v="${esc(x)}">${hl(x, q)}</li>`).join('') : `<li class="none">No match. We will use what you typed.</li>`;
  list.hidden = false; input.setAttribute('aria-expanded', 'true');
}
function cbPick(li) {
  const wrap = li.closest('.cb'), input = wrap.querySelector('input');
  input.value = li.dataset.v; input.dispatchEvent(new Event('input', {bubbles: true})); cbClose();
}
document.addEventListener('focusin', e => { const w = e.target.closest && e.target.closest('.cb'); if (w && e.target.tagName === 'INPUT') cbDraw(w); });
document.addEventListener('focusout', e => { if (e.target.closest && e.target.closest('.cb')) cbClose(); });
document.addEventListener('mousedown', e => {
  if (e.target.closest && e.target.closest('.cbl')) e.preventDefault();  // keep focus in the box (also while dragging the scrollbar)
  const li = e.target.closest && e.target.closest('.cbl li[data-v]');
  if (li) cbPick(li);
});
document.addEventListener('keydown', e => {
  const w = e.target.closest && e.target.closest('.cb'); if (!w || e.target.tagName !== 'INPUT') return;
  const list = w.querySelector('.cbl'), items = [...list.querySelectorAll('li[data-v]')];
  if (e.key === 'Escape') return cbClose();
  if (list.hidden && e.key === 'ArrowDown') { cbDraw(w); return e.preventDefault(); }
  if (!items.length) return;
  const cur = items.findIndex(i => i.classList.contains('on'));
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
    e.preventDefault();
    const n = e.key === 'ArrowDown' ? (cur + 1) % items.length : (cur <= 0 ? items.length - 1 : cur - 1);
    items.forEach(i => i.classList.remove('on')); items[n].classList.add('on'); items[n].scrollIntoView({block: 'nearest'});
  } else if (e.key === 'Enter' && cur >= 0) { e.preventDefault(); cbPick(items[cur]); }
});

/* search bar for Manage listings, Manage requirements and Matching results */
let LIST = null;
const searchBar = () => `<div class="sbar"><div class="sf">${ico('search')}${cb('id="lq" placeholder="Search fish, e.g. Tilapia" aria-label="Search fish"', 'SPECIES')}</div><div class="sf">${ico('pin')}${cb('id="ll" placeholder="Search location" aria-label="Search location"', 'PLACES')}</div><button type="button" class="sm" data-act="clearSearch">Clear</button></div>`;
function drawList() {
  if (!LIST || !$('#lres')) return;
  const q = ($('#lq').value || '').trim().toLowerCase(), l = ($('#ll').value || '').trim().toLowerCase(), searching = !!(q || l);
  const rows = LIST.rows.filter(r => (!q || String(r.species).toLowerCase().includes(q)) && (!l || String(r.location).toLowerCase().includes(l)));
  $('#lres').innerHTML = (searching ? `<p class="cnt">${rows.length} of ${LIST.rows.length} shown</p>` : '') + LIST.table(rows, searching);
}
const listingTable = (rows, searching) => !rows.length
  ? (searching ? '<p class="empty">No listing matches your search.</p>' : '<p class="empty">You have not posted any fish yet. Post your first catch so buyers can find it.</p>')
  : `<div class="tw"><table><thead><tr><th></th><th>Fish</th><th>Quantity</th><th>Price</th><th>Location</th><th>Freshness</th><th>Status</th><th></th></tr></thead><tbody>${rows.map(l => `<tr><td>${l.photo ? `<img class="thumb" src="${esc(l.photo)}" alt="">` : '<div class="thumb"></div>'}</td><td><b>${esc(l.species)}</b><br><small style="color:var(--mute)">${l.source === 'farmed' ? 'Farm-raised' : 'Wild-caught'}</small></td><td>${kg(l.quantity_kg)}</td><td>${peso(l.price_per_kg)}/kg</td><td>${esc(l.location)}</td><td>${cap(esc(l.freshness))}</td><td><span class="st ${l.status === 'sold' ? 'sold' : ''}">${cap(l.status)}</span></td><td style="white-space:nowrap"><a class="sm" href="#/post/${l.id}">Edit</a> ${l.status === 'active' ? `<button class="sm" data-act="sold" data-id="${l.id}">Mark sold</button> ` : ''}<button class="sm del" data-act="delListing" data-id="${l.id}">Delete</button></td></tr>`).join('')}</tbody></table></div>`;
const reqTable = (rows, searching) => !rows.length
  ? (searching ? '<p class="empty">No requirement matches your search.</p>' : '<p class="empty">No requirements yet. <a href="#/requirement">Tell us what fish you need.</a></p>')
  : `<div class="tw"><table><thead><tr><th>Fish</th><th>Quantity</th><th>Highest price</th><th>Location</th><th>Lowest freshness</th><th></th></tr></thead><tbody>${rows.map(r => `<tr><td><b>${esc(r.species)}</b></td><td>${kg(r.quantity_kg)}</td><td>${peso(r.max_price_per_kg)}/kg</td><td>${esc(r.location)}</td><td>${cap(esc(r.min_freshness))}</td><td><button class="sm del" data-act="cancelReq" data-id="${r.id}">Cancel</button></td></tr>`).join('')}</tbody></table></div>`;

/* ---------- saved logins on this device (like Facebook's recent logins) ---------- */
const lastEmail = () => '';  // nothing is remembered between visits
const ACC_KEY = 'fm_accounts';
try { localStorage.removeItem(ACC_KEY); localStorage.removeItem('fm_last_email'); } catch (e) {}  // clear logins saved by older versions
const accounts = () => [];  // saved logins are turned off
const putAccounts = a => { try { localStorage.setItem(ACC_KEY, JSON.stringify(a.slice(0, 6))); } catch (e) {} };
function rememberAccount(u, token) { return;
  putAccounts([{email: u.email, name: u.name, role: u.role, avatar: u.avatar || '', token}, ...accounts().filter(x => x.email !== u.email)]);
}
function refreshSaved(u) {  // keep the saved card's name and picture up to date
  const a = accounts(), i = a.findIndex(x => x.email === u.email);
  if (i >= 0) { a[i] = {...a[i], name: u.name, role: u.role, avatar: u.avatar || ''}; putAccounts(a); }
}
function forgetLocal(email) { putAccounts(accounts().filter(x => x.email !== email)); }
function forgetAccount(email) {  // revoke on the server too
  const a = accounts().find(x => x.email === email);
  if (a && a.token) api('POST', '/api/login/forget', {token: a.token}).catch(() => {});
  forgetLocal(email);
}
const savedPicker = () => `<p class="eb">Welcome back</p><h2>Recent logins</h2><p class="sub">Click your picture to log in.</p>
  <div class="saved">${accounts().map(a => `<div class="sc"><button type="button" class="scb" data-act="quickLogin" data-id="${esc(a.email)}">${av(a, 'lg')}<b>${esc(a.name)}</b><small>${roleName(a.role)}</small></button><button type="button" class="scx" data-act="forgetAcc" data-id="${esc(a.email)}" aria-label="Remove ${esc(a.name)} from this device" title="Remove from this device">×</button></div>`).join('')}
  <a class="sc add" href="#/login/new"><span class="plus">+</span><b>Log in to another account</b></a></div>${passkeyOk() ? `<div class="soc" style="margin-top:14px">${passkeyBtn()}</div>` : ''}`;
function closeModal() { $('#modal').innerHTML = ''; }
function openSwitcher() {
  const saved = accounts(), here = saved.some(x => x.email === me.email), others = saved.filter(x => x.email !== me.email);
  $('#modal').innerHTML = `<div class="mdl"><div class="mbox"><h3>Switch account</h3>
    <div class="srow cur">${av(me, 'md')}<div><b>${esc(me.name)}</b><small>Logged in now${here ? '' : ' · not saved on this device'}</small></div></div>
    ${others.map(a => `<button type="button" class="srow" data-act="switchTo" data-id="${esc(a.email)}">${av(a, 'md')}<div><b>${esc(a.name)}</b><small>${roleName(a.role)} · click to switch</small></div></button>`).join('')}
    <button type="button" class="srow" data-act="addAccount"><span class="plus">+</span><div><b>Log in to another account</b><small>${here ? 'Your current login stays saved' : 'You will be logged out of this one'}</small></div></button>
    <hr class="mdiv">
    <button type="button" class="srow out" data-act="logout"><div><b>Log out</b><small>${here ? 'You can come back with one click' : 'Ends this session'}</small></div></button>
    ${here ? '<button type="button" class="srow out" data-act="logoutForget"><div><b>Log out and forget this device</b><small>Use this on a shared computer</small></div></button>' : ''}
    <div style="text-align:right;margin-top:10px"><button type="button" class="sm" data-act="closeModal">Close</button></div></div></div>`;
}

/* ---------- light / dark mode ---------- */
const THEME_KEY = 'fm_theme';
const getTheme = () => { try { return localStorage.getItem(THEME_KEY) || 'light'; } catch (e) { return 'light'; } };
const isDark = t => t === 'dark' || (t === 'auto' && typeof matchMedia === 'function' && matchMedia('(prefers-color-scheme: dark)').matches);
function applyTheme(t) { document.documentElement.setAttribute('data-theme', isDark(t) ? 'dark' : 'light'); }
if (typeof matchMedia === 'function' && matchMedia('(prefers-color-scheme: dark)').addEventListener) {
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => { if (getTheme() === 'auto') applyTheme('auto'); });
}
applyTheme(getTheme());

/* ---------- forgot password, Google ---------- */
let RESET = {}, GOOGLE = null, CONFIG = null, gsi = null, gsiLang = null;
const GICON = '<svg viewBox="0 0 48 48"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.9 2.4 30.4 0 24 0 14.6 0 6.5 5.4 2.6 13.2l7.9 6.2C12.4 13.6 17.7 9.5 24 9.5z"/><path fill="#4285F4" d="M46.5 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.7c-.6 3-2.2 5.5-4.7 7.2l7.6 5.9c4.4-4.1 6.9-10.1 6.9-17.6z"/><path fill="#FBBC05" d="M10.5 28.6a14.5 14.5 0 0 1 0-9.2l-7.9-6.2a24 24 0 0 0 0 21.6l7.9-6.2z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.6-5.9c-2.1 1.4-4.9 2.3-8.3 2.3-6.3 0-11.6-4.1-13.5-9.9l-7.9 6.2C6.5 42.6 14.6 48 24 48z"/></svg>';
const social = mode => `<div class="or"><span>or</span></div><div class="soc"><div id="gbtn" data-mode="${mode}"></div>${mode === 'login' ? passkeyBtn() : ''}</div>`;
const passkeyBtn = () => passkeyOk() ? `<button type="button" class="pk" data-act="passkeyLogin">${ico('finger')}Log in with fingerprint</button>` : '';
function loadGsi() {
  // hl = the language Google draws its button and pop-up in (otherwise Google picks it from the browser/Google account)
  if (!gsi) gsi = new Promise((res, rej) => { gsiLang = window.fmLang ? window.fmLang() : 'en'; const s = document.createElement('script'); s.src = 'https://accounts.google.com/gsi/client?hl=' + gsiLang; s.async = true; s.onload = res; s.onerror = rej; document.head.appendChild(s); });
  return gsi;
}
async function onGoogle(resp) {
  try {
    const r = await api('POST', '/api/google', {credential: resp.credential});
    if (r.needs_profile) { GOOGLE = r; go('#/google'); } else { me = r.user; go('#/dashboard'); }
  } catch (err) { toast(err.message, true); }
}
async function initGoogle() {
  if (!$('#gbtn')) return;
  if (!CONFIG) { try { CONFIG = await api('GET', '/api/config'); } catch (e) { CONFIG = {}; } }
  const fill = () => { const b = $('#gbtn'); if (b) b.innerHTML = `<button type="button" class="gfb" data-act="googleSetup">${GICON}Continue with Google</button>`; return b; };
  let box = fill(); if (!box || !CONFIG.google_client_id) return;
  try { await loadGsi(); } catch (e) { return; }
  box = $('#gbtn'); if (!box || !window.google) return;
  google.accounts.id.initialize({client_id: CONFIG.google_client_id, callback: onGoogle});
  box.innerHTML = '';
  google.accounts.id.prompt();  // One Tap: lists the Google accounts already signed in on this phone/laptop
  drawGoogle(box);
}
// the Google button is drawn by Google itself (not by us), so its language has to be passed to Google
function drawGoogle(box) {
  if (!box || !window.google || !CONFIG || !CONFIG.google_client_id) return;
  box.innerHTML = '';
  google.accounts.id.renderButton(box, {theme: isDark(getTheme()) ? 'filled_black' : 'outline', size: 'large', shape: 'pill', locale: window.fmLang ? window.fmLang() : 'en', text: box.dataset.mode === 'register' ? 'signup_with' : 'signin_with', width: Math.min(340, box.clientWidth || 320)});
}
addEventListener('fmlang', () => { if (gsi && gsiLang !== window.fmLang()) location.reload(); else drawGoogle($('#gbtn')); });  // Google's script fixes its language when it loads

/* ---------- fingerprint / device unlock (passkeys) ---------- */
const passkeyOk = () => !!(window.PublicKeyCredential && navigator.credentials);
const b64u = {
  enc: b => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''),
  dec: s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/').padEnd(Math.ceil(s.length / 4) * 4, '=')), c => c.charCodeAt(0))
};
function passkeyHostProblem() {
  if (/^[\d.]+$/.test(location.hostname) || location.hostname.includes(':')) return 'To use fingerprint, open this site as http://localhost:' + (location.port || 80) + ' instead of ' + location.hostname + '.';
  if (!window.isSecureContext) return 'Fingerprint login only works on https or on localhost.';
  return '';
}
const passkeyErr = e => e && e.name === 'NotAllowedError' ? 'Fingerprint was cancelled or timed out.' : e && e.name === 'InvalidStateError' ? 'This device is already added.' : (e && e.message) || 'Fingerprint did not work.';

/* ---------- router ---------- */
async function render() {
  if (CHAT.timer) { clearInterval(CHAT.timer); CHAT.timer = null; }
  if (me === undefined) {
    try { me = (await api('GET', '/api/me')).user; }
    catch (e) { $('#root').innerHTML = `<div class="card" style="margin:60px auto;max-width:480px"><p class="empty">Cannot reach the FishMatch server. Make sure it is running, then open it from the address shown in its window (usually http://localhost:8000) and refresh.</p></div>`; return; }
  }
  const [page, arg] = (location.hash.replace(/^#\/?/, '') || '').split('/');
  if (me && me.is_admin) me.role = 'admin';  // the admin only manages the app: not a buyer or a seller
  const isPub = ['', 'login', 'register', 'forgot', 'google'].includes(page);
  if (page === 'google' && !GOOGLE) return go('#/register');
  if (!me && !isPub) { if (page === 'viewpost') { try { sessionStorage.setItem('fm_next', location.hash); } catch (e) {} } return go('#/login'); }
  if (me && page === 'dashboard') { let next = null; try { next = sessionStorage.getItem('fm_next'); sessionStorage.removeItem('fm_next'); } catch (e) {} if (next) return go(next); }
  if (me && isPub) return go('#/dashboard');
  try {
    if (isPub) $('#root').innerHTML = pub[page || 'landing'](arg);
    else {
      const key = (ALLOWED[me.role].includes(page) || (page === 'history' && !me.is_admin)) ? page : (me.is_admin ? 'admin' : 'dashboard');
      LIST = null;
      const p = await priv[key](arg);
      $('#root').innerHTML = shell(key === 'chat' || key === 'dm' ? 'messages' : (key === 'seller' || key === 'viewpost') ? 'market' : key, p.title, p.html, p.stat);
      if (p.after) p.after();
      pollUnread(); startUnreadPoll();
    }
    scrollTo(0, 0);
    if (isPub) { initGoogle(); }
  } catch (err) {
    if (err.status === 401 && !isPub) {
      const justLoggedIn = Date.now() - loginAt < 15000;  // 401 right after a successful login = the browser threw the cookie away
      me = null; toast(justLoggedIn ? 'Your browser did not keep the login. Open FishMatch from the address shown in the server window (usually http://localhost:8000, not a saved file or another program), allow cookies for it, then try again.' : 'Your session ended. Please log in again.', true); return go('#/login');
    }
    toast(err.message, true); if (!isPub) { $('#root').innerHTML = shell('dashboard', 'Something went wrong', `<div class="card"><p class="empty">${esc(err.message)} <a href="#/dashboard">Back to dashboard</a></p></div>`); } }
}
async function autofillSaved() {  // browser's saved logins (Chrome/Edge/Android): fills email + password without typing
  const f = document.querySelector('form[data-form="login"]');
  if (!f || !window.PasswordCredential || f.password.value) return;
  try {
    const c = await navigator.credentials.get({password: true, mediation: 'optional'});
    if (c && document.body.contains(f)) { f.email.value = c.id; f.password.value = c.password; }
  } catch (e) {}
}
addEventListener('hashchange', render);
document.addEventListener('click', e => {  // clicking the page you are already on (e.g. Dashboard after an error) reloads it instead of doing nothing
  const a = e.target.closest && e.target.closest('a[href^="#/"]');
  if (a && a.getAttribute('href') === location.hash && me) { e.preventDefault(); render(); }
});
render();

/* ---------- v2 listeners: camera/gallery pickers, tiers, live price ---------- */
document.addEventListener('click', e => { const b = e.target.closest('[data-act="tierDel"]'); if (b) b.closest('.tier').remove(); });
document.addEventListener('input', e => { if (e.target.id === 'buyKg') updateQuote(); });
document.addEventListener('change', async e => {
  const id = e.target.id, files = e.target.files;
  if (!files || !files.length) return;
  if (id === 'phCam' || id === 'phGal' || id === 'phRep') {
    try {
      for (const f of [...files]) {
                toast('Uploading photo…');
        const url = await uploadImage(f);
        if (id === 'phRep' && PH.rep >= 0) PH.list[PH.rep] = url; else PH.list.push(url);
      }
      drawPhotos(); toast('Photo added. Press the save button to publish.');
    } catch (err) { toast(err.message, true); }
    e.target.value = '';
  }
  if (id === 'avCam') {
    try {
      const url = await uploadImage(files[0], 256, 0.85); avState.value = url; avState.changed = true; $('#avPrev').innerHTML = `<img src="${url}" alt="">`;
    } catch (err) { toast(err.message, true); }
    e.target.value = '';
  }
});

/* ================= v3: feed (Facebook-style posts), comments, likes, notifications ================= */
const FEED = {posts: [], more: false, params: {}};
const likeTxt = n => n ? `👍 ${n}` : '';
function itemTile(l, mine) {
  const ph = l.photos || [], sold = l.status !== 'active' || l.quantity_kg <= 0;
  return `<div class="pitem ${sold ? 'sold' : ''}"><a class="pimg" href="#/listing/${l.id}">${ph[0] ? `<img src="${esc(ph[0])}" alt="${esc(l.species)}" loading="lazy">` : FISH}${ph.length > 1 ? `<span class="pmore">+${ph.length - 1}</span>` : ''}${sold ? '<span class="soldtag">Sold out</span>' : ''}</a>
    <div class="pib"><b>${esc(l.species)}</b><div class="pprice">${peso(l.price_per_kg)}<small> / kg</small></div>
    <div class="pkg">${sold ? 'Sold out' : kg(l.quantity_kg) + ' available'}</div>
    <div><span class="badge">${cap(esc(l.freshness))}</span><span class="badge" style="background:var(--tint);color:var(--deep)">${l.source === 'farmed' ? 'Farm-raised' : 'Wild-caught'}</span>${l.bulk_tiers && l.bulk_tiers.length ? '<span class="badge bulk">Bulk discount</span>' : ''}</div>
    <div>${agoTag('Caught', l.caught_at || l.catch_date, 'caught')}</div>${mine && Date.now() - Date.parse(l.updated_at) > 7 * 864e5 ? '<div class="pkg" style="color:#d64550;font-weight:700">Expired: edit and save to show it again</div>' : ''}
    ${mine ? `<a class="sm pbuy" href="#/post/${l.id}">Edit</a>` : sold ? '' : `<a class="sm pbuy" href="#/listing/${l.id}">${me.role === 'buyer' ? 'Buy' : 'View'}</a>`}</div></div>`;
}
/* photo collage: 2 on top, 3 below, "+N" for the rest */
function collage(items) {
  const all = items.flatMap(l => (l.photos || []).map(u => ({u, id: l.id, name: l.species}))), n = all.length;
  if (!n) return '';
  return `<div class="collage c${Math.min(n, 5)}">${all.slice(0, 5).map((x, i) => `<a href="#/listing/${x.id}"><img src="${esc(x.u)}" alt="${esc(x.name)}" loading="lazy">${i === 4 && n > 5 ? `<span>+${n - 5}</span>` : ''}</a>`).join('')}</div>`;
}
function postCard(p) {
  const loc = p.items[0] ? p.items[0].location : p.owner_location, n = p.items.length;
  return `<article class="post card" id="post-${p.id}">
    <header class="phd">${uLink(p.owner_id, av({name: p.owner_name, avatar: p.owner_avatar}, 'md'))}<div class="phn"><a href="#/seller/${p.owner_id}"><b>${esc(p.owner_name)}</b></a>${vBadge(p.owner_verified)}${p.owner_reviews ? `<span class="prate">${stars(p.owner_rating)} <small style="display:inline">${p.owner_rating} (${p.owner_reviews})</small></span>` : '<span class="prate"><small style="display:inline">No reviews yet</small></span>'}<small>${esc(loc)} · ${agoTag('', p.created_at)}</small></div>
    ${p.mine || me.is_admin ? `<button type="button" class="sm del" data-act="postDel" data-id="${p.id}">Delete</button>` : ''}</header>
    ${p.caption ? `<p class="pcap">${esc(p.caption)}</p>` : ''}
    ${collage(p.items)}
    <div class="pitems ${n === 1 && p.items[0].photos && p.items[0].photos.length ? 'solo' : ''} ${n > 6 ? 'collapsed' : ''}" id="pit-${p.id}">${p.items.map(l => itemTile(l, p.mine)).join('')}</div>
    ${n > 6 ? `<button type="button" class="sm pall" data-act="itemsAll" data-id="${p.id}">Show all ${n} fish</button>` : ''}
    <div class="pstat"><span id="lk-${p.id}">${likeTxt(p.likes)}</span><button type="button" class="lnk" data-act="cmToggle" data-id="${p.id}"><span id="cc-${p.id}">${p.comments}</span> ${p.comments === 1 ? 'comment' : 'comments'}</button></div>
    <div class="pact"><button type="button" class="pa ${p.liked ? 'on' : ''}" id="lb-${p.id}" data-act="likePost" data-id="${p.id}">👍 Like</button><button type="button" class="pa" data-act="cmToggle" data-id="${p.id}">💬 Comment</button><button type="button" class="pa ${p.saved ? 'on' : ''}" data-act="savePost" data-id="${p.id}">${p.saved ? '🔖 Saved' : '🔖 Save'}</button><button type="button" class="pa" data-act="sharePost" data-id="${p.id}">↗ Share</button></div>
    <div class="cms" id="cms-${p.id}" hidden></div></article>`;
}
const postsHtml = rows => rows.length ? rows.map(postCard).join('') : '<div class="card"><p class="empty">No posts yet.</p></div>';
const moreBtn = () => FEED.more ? '<div style="text-align:center;margin:6px 0 20px"><button type="button" class="btn" data-act="feedMore">Load more posts</button></div>' : (FEED.posts.length ? '<p class="fine" style="text-align:center;margin:10px 0 24px">You have seen all posts.</p>' : '');
async function reloadFeed() {
  const p = {}, q = $('#mq'), l = $('#ml'), m = $('#mp');
  if (q && q.value.trim()) p.q = q.value.trim(); if (l && l.value.trim()) p.loc = l.value.trim(); if (m && m.value) p.maxp = m.value;
  FEED.params = p;
  try {
    const d = await api('GET', '/api/feed?' + new URLSearchParams(p)); FEED.posts = d.posts; FEED.more = d.more;
    const box = $('#pfeed'); if (!box) return;
    box.innerHTML = d.posts.length ? postsHtml(d.posts) : '<div class="card"><p class="empty">No fish matches your search. Try a different species or location.</p></div>'; $('#pmore').innerHTML = moreBtn();
  } catch (e) { toast(e.message, true); }
}
/* comments */
const cmItem = (c, pid) => `<div class="cm ${c.parent_id ? 'rep' : ''}" id="cm-${c.id}">${uLink(c.user_id, av({name: c.name, avatar: c.avatar}, 'sm'))}<div class="cmb"><div class="cmbub"><b>${uLink(c.user_id, esc(c.name))}</b>${c.is_owner ? ' <span class="cmtag">Seller</span>' : ''}<p>${esc(c.body)}</p></div>
  <div class="cmact"><button type="button" class="lnk ${c.liked ? 'on' : ''}" data-act="likeCm" data-id="${c.id}">Like</button><button type="button" class="lnk" data-act="replyOpen" data-id="${pid}:${c.parent_id || c.id}:${esc(c.name)}">Reply</button>${agoTag('', c.created_at)}<span id="cml-${c.id}">${likeTxt(c.likes)}</span>${c.can_delete ? `<button type="button" class="lnk del" data-act="cmDel" data-id="${pid}:${c.id}">Delete</button>` : ''}</div></div></div>`;
const cmForm = (pid, parent, ph) => `<form data-form="comment" class="cmform"><input type="hidden" name="post_id" value="${pid}"><input type="hidden" name="parent_id" value="${parent || ''}"><input name="body" maxlength="500" placeholder="${esc(ph || 'Write a comment…')}" autocomplete="off" required><button class="sm">Send</button></form>`;
async function loadComments(pid) {
  const rows = await api('GET', `/api/posts/${pid}/comments`), box = $('#cms-' + pid); if (!box) return;
  const top = rows.filter(c => !c.parent_id);
  box.innerHTML = (top.length ? top.map(c => `<div class="cthread">${cmItem(c, pid)}${rows.filter(r => r.parent_id === c.id).map(r => cmItem(r, pid)).join('')}<div class="rform" id="rf-${c.id}"></div></div>`).join('') : '<p class="fine" style="margin:6px 4px">No comments yet. Be the first to comment.</p>') + cmForm(pid, 0);
  const cc = $('#cc-' + pid); if (cc) { cc.textContent = rows.length; cc.parentElement.lastChild.textContent = rows.length === 1 ? ' comment' : ' comments'; }
}
forms.comment = async d => { await api('POST', `/api/posts/${d.post_id}/comments`, {body: d.body, parent_id: d.parent_id || null}); await loadComments(d.post_id); };
Object.assign(actions, {
  async cmToggle(pid) { const b = $('#cms-' + pid); if (!b.hidden) { b.hidden = true; return; } b.hidden = false; await loadComments(pid); const i = b.querySelector('.cmform:last-child input[name=body]'); if (i) i.focus(); },
  async likePost(pid) { const r = await api('POST', '/api/like', {type: 'post', id: pid}); $('#lk-' + pid).textContent = likeTxt(r.count); $('#lb-' + pid).classList.toggle('on', r.liked); },
  async likeCm(id) { const r = await api('POST', '/api/like', {type: 'comment', id}); $('#cml-' + id).textContent = likeTxt(r.count); document.querySelector(`#cm-${id} [data-act=likeCm]`).classList.toggle('on', r.liked); },
  async replyOpen(v) { const [pid, cid, ...nm] = v.split(':'), box = $('#rf-' + cid); if (!box) return; box.innerHTML = cmForm(pid, cid, 'Reply to ' + nm.join(':') + '…'); box.querySelector('input[name=body]').focus(); },
  async cmDel(v) { const [pid, cid] = v.split(':'); if (!confirm('Delete this comment? Its replies will be deleted too.')) return; await api('DELETE', '/api/comments/' + cid); await loadComments(pid); },
  async postDel(id) { if (!confirm('Delete this whole post and all the fish in it?')) return; await api('DELETE', '/api/posts/' + id); const e = $('#post-' + id); if (e) e.remove(); toast('Post deleted.'); },
  async itemsAll(id) { const e = $('#pit-' + id); e.classList.toggle('collapsed'); document.querySelector(`[data-act=itemsAll][data-id="${id}"]`).textContent = e.classList.contains('collapsed') ? `Show all ${e.children.length} fish` : 'Show fewer'; },
  async feedMore() {
    const last = FEED.posts[FEED.posts.length - 1]; if (!last) return;
    const d = await api('GET', '/api/feed?' + new URLSearchParams({...FEED.params, before: last.id})); FEED.posts.push(...d.posts); FEED.more = d.more;
    $('#pfeed').insertAdjacentHTML('beforeend', d.posts.map(postCard).join('')); $('#pmore').innerHTML = moreBtn();
  },
  async notifyOn() {
    if (!('Notification' in window)) return toast('This browser does not support alerts.', true);
    const r = await Notification.requestPermission(); toast(r === 'granted' ? 'Alerts are on while FishMatch is open.' : 'Alerts were not allowed.', r !== 'granted'); render();
  },
  async notifAll() { await api('POST', '/api/notifications/read', {all: true}); render(); }
});
/* feed pages */
priv.market = async function () {
  FEED.params = {}; const d = await api('GET', '/api/feed'); FEED.posts = d.posts; FEED.more = d.more;
  const composer = fisher() ? `<div class="card mkpost">${av(me, 'md')}<a class="fake" href="#/post">What fish do you have today, ${esc(me.name.split(' ')[0])}?</a><a class="btn" href="#/post">Post fish</a></div>` : '';
  return {title: 'Browse fish', html: `<div class="feedcol">${composer}<div class="card" style="margin-bottom:18px"><div class="filters ffeed">${cb('id="mq" placeholder="Search fish, e.g. Tilapia" aria-label="Search fish"', 'SPECIES')}${cb('id="ml" placeholder="Search location" aria-label="Location"', 'PLACES')}<input id="mp" type="number" min="0" placeholder="Max price/kg" aria-label="Max price per kg"></div></div><div id="pfeed">${postsHtml(d.posts)}</div><div id="pmore">${moreBtn()}</div></div>`};
};
priv.viewpost = async function (id) {
  const p = await api('GET', '/api/posts/' + encodeURIComponent(id)); FEED.posts = [p]; FEED.more = false;
  return {title: 'Post', html: `<div class="feedcol"><div id="pfeed">${postCard(p)}</div><a class="link" href="#/market">Back to browse fish</a></div>`, after: () => actions.cmToggle(p.id)};
};
/* composer: one post, any number of fish, each with its own photos, kg and price */
const COMP = {n: 0, items: {}};
const _editListing = priv.post;
const KIND_ICON = {message: '💬', comment: '💬', reply: '↩️', like: '👍', comment_like: '👍', order: '🛒', order_done: '✅', order_cancel: '⚠️', review: '⭐', announce: '📢'};
function itemCard(uid) {
  const pcs = Object.entries(PREP).map(([k, v]) => `<label class="chk"><input type="checkbox" class="i-prep" value="${k}" ${k === 'whole' ? 'checked' : ''}> ${v}</label>`).join('');
  return `<fieldset class="fs itemcard" data-u="${uid}"><legend>Fish <span class="inum"></span></legend><button type="button" class="sm del irm" data-act="itemDel" data-id="${uid}">Remove</button>
    <span class="lbl2">Photos <small class="muted" id="pc-${uid}">0 photos</small></span>
    <div class="phbtns"><button type="button" class="sm" data-act="itemCam" data-id="${uid}">📷 Take photo</button><button type="button" class="sm" data-act="itemGal" data-id="${uid}">${GAL_ICON} Gallery</button></div>
    <input type="file" id="cam-${uid}" class="itemfile" data-u="${uid}" accept="image/*" capture="environment" hidden><input type="file" id="gal-${uid}" class="itemfile" data-u="${uid}" accept="image/*" multiple hidden>
    <div class="phgrid" id="pg-${uid}"></div>
    <label>Species${cb('class="i-species" required placeholder="Tilapia"', 'SPECIES')}</label>
    <div class="g"><label>Kg available<input type="number" class="i-qty" min="0.1" step="any" required></label><label>Price per kg (₱)<input type="number" class="i-price" min="1" step="any" required></label></div>
    <div class="g"><label>Minimum order (kg, optional)<input type="number" class="i-min" min="0" step="any"></label><label>Freshness<select class="i-fresh"><option value="fresh">Fresh (caught today)</option><option value="good">Good</option><option value="fair">Fair</option></select></label></div>
    <div class="g"><label>Source<select class="i-source"><option value="wild">Wild-caught</option><option value="farmed">Farm-raised</option></select></label><label>Caught or harvested<input type="datetime-local" class="i-caught" required max="${toLocalInput()}" value="${toLocalInput()}"></label></div>
    <span class="lbl2">Preparation you offer</span><div class="chks">${pcs}</div>
    <div id="tiers-${uid}" class="itiers"></div><button type="button" class="sm" data-act="itemTier" data-id="${uid}">+ Bulk discount (optional)</button>
    <label style="margin-top:10px">Notes (optional)<input class="i-notes" maxlength="300" placeholder="Size, how it was kept"></label></fieldset>`;
}
function drawItemPhotos(uid) {
  const it = COMP.items[uid], g = $('#pg-' + uid); if (!it || !g) return;
  g.innerHTML = it.photos.map((u, i) => `<div class="ph ${i === 0 ? 'main' : ''}"><img src="${esc(u)}" alt="Photo ${i + 1}">${i === 0 ? '<span class="pmain">Main photo</span>' : ''}<div class="pbar"><button type="button" title="Make main photo" data-act="itemPhMain" data-id="${uid}:${i}">★</button><button type="button" title="Remove" data-act="itemPhDel" data-id="${uid}:${i}">✕</button></div></div>`).join('');
  $('#pc-' + uid).textContent = it.photos.length + ' photos';
}
const renumber = () => document.querySelectorAll('.itemcard .inum').forEach((e, i) => e.textContent = '#' + (i + 1));
priv.post = async function (id) {
  if (id) return _editListing.call(priv, id);
  COMP.n = 0; COMP.items = {};
  return {title: 'Post fish', html: `<div class="card form composer" style="max-width:760px"><form data-form="newpost"><div class="err-msg" id="err"></div>
    <label>Caption (optional)<textarea name="caption" rows="2" maxlength="500" placeholder="Example: Huli ngayong umaga, sariwa pa lahat!"></textarea></label>
    <div class="g"><label>Location${cb(`name="location" required value="${esc(me.location)}"`, 'PLACES')}</label><label>Delivery<select name="delivery"><option value="pickup">Buyer picks up</option><option value="delivery">I can deliver</option><option value="both">Pickup or delivery</option></select></label></div>
    <p class="fine">Add every fish you have. Each fish gets its own photos, kg and price, so buyers see them separately. There is no limit.</p>
    <div id="items"></div><button type="button" class="sm" data-act="itemAdd" style="margin-bottom:14px">+ Add another fish</button><br><button class="btn">Post</button></form></div>`, after: () => actions.itemAdd()};
};
forms.newpost = async d => {
  const cards = [...document.querySelectorAll('.itemcard')]; if (!cards.length) throw new Error('Add at least one fish.');
  const items = cards.map((c, n) => {
    const v = s => c.querySelector(s).value, caught = v('.i-caught');
    const it = {species: v('.i-species'), quantity_kg: v('.i-qty'), price_per_kg: v('.i-price'), min_order_kg: v('.i-min'), freshness: v('.i-fresh'), source: v('.i-source'), notes: v('.i-notes'),
      caught_at: caught ? new Date(caught).toISOString() : '', catch_date: caught ? caught.slice(0, 10) : '', prep_options: [...c.querySelectorAll('.i-prep:checked')].map(x => x.value),
      bulk_tiers: [...c.querySelectorAll('.tier')].map(r => ({min_kg: r.querySelector('.t-min').value, mode: r.querySelector('.t-mode').value, value: r.querySelector('.t-val').value})).filter(t => t.min_kg || t.value),
      photos: COMP.items[c.dataset.u].photos.slice()};
    if (!it.prep_options.length) throw new Error(`Fish #${n + 1}: choose at least one preparation option (Whole is the simplest).`);
    return it;
  });
  const r = await api('POST', '/api/posts', {caption: d.caption, location: d.location, delivery: d.delivery, items});
  toast(`Posted ${r.items} fish.`); go('#/market');
};
Object.assign(actions, {
  async itemAdd() { const uid = ++COMP.n; COMP.items[uid] = {photos: []}; $('#items').insertAdjacentHTML('beforeend', itemCard(uid)); drawItemPhotos(uid); renumber(); if (uid > 1) $('#items').lastElementChild.scrollIntoView({behavior: 'smooth', block: 'start'}); },
  async itemDel(uid) { if (document.querySelectorAll('.itemcard').length < 2) return toast('A post needs at least one fish.', true); document.querySelector(`.itemcard[data-u="${uid}"]`).remove(); delete COMP.items[uid]; renumber(); },
  async itemCam(uid) { $('#cam-' + uid).click(); }, async itemGal(uid) { $('#gal-' + uid).click(); },
  async itemTier(uid) { $('#tiers-' + uid).insertAdjacentHTML('beforeend', tierRow()); },
  async itemPhDel(v) { const [u, i] = v.split(':'); COMP.items[u].photos.splice(+i, 1); drawItemPhotos(u); },
  async itemPhMain(v) { const [u, i] = v.split(':'), a = COMP.items[u].photos; a.unshift(a.splice(+i, 1)[0]); drawItemPhotos(u); }
});
document.addEventListener('change', async e => {
  const t = e.target; if (!t.classList || !t.classList.contains('itemfile') || !t.files.length) return;
  const uid = t.dataset.u, it = COMP.items[uid]; if (!it) return;
  try {
    for (const f of [...t.files]) { toast('Uploading photo…'); it.photos.push(await uploadImage(f)); }
    drawItemPhotos(uid); toast('Photo added.');
  } catch (err) { toast(err.message, true); }
  t.value = '';
});
/* notifications: bell, badges, toast when something new arrives */
priv.notifications = async function () {
  const d = await api('GET', '/api/notifications'), canAsk = 'Notification' in window && Notification.permission === 'default';
  return {title: 'Notifications', html: `<div class="card"><div class="lhead"><span class="fine" style="margin:0">${d.unread ? d.unread + ' unread' : 'All caught up'}</span><span>${canAsk ? '<button type="button" class="sm" data-act="notifyOn">Turn on alerts</button> ' : ''}${d.unread ? '<button type="button" class="sm" data-act="notifAll">Mark all as read</button>' : ''}</span></div>
    ${d.items.length ? d.items.map(n => `<div class="nwrap"><a class="nrow ${n.is_read ? '' : 'unread'}" href="${esc(n.link || '#/dashboard')}" data-nid="${n.id}"><span class="nic">${KIND_ICON[n.kind] || '🔔'}</span><span class="ntx">${esc(n.text)}<small>${agoTag('', n.created_at)}</small></span>${n.is_read ? '' : '<i class="ndot"></i>'}</a><button type="button" class="ndots" aria-label="Notification options" data-act="notifMenu" data-id="${n.id}">⋯</button><div class="nmenu" id="nm-${n.id}" hidden><button type="button" data-act="notifAsk" data-id="${n.id}">🗑️ Delete</button></div></div>`).join('') : '<p class="empty">No notifications yet. You will see messages, comments, likes and orders here.</p>'}</div>`};
};
document.addEventListener('click', e => { const a = e.target.closest && e.target.closest('a[data-nid]'); if (a) api('POST', '/api/notifications/read', {id: a.dataset.nid}).catch(() => {}); });
const UNREAD = {last: null, timer: null};
function setBadge(kind, n) { document.querySelectorAll(`[data-badge="${kind}"]`).forEach(el => { el.textContent = n > 99 ? '99+' : n; el.hidden = !n; }); }
function desktopNotify(n) {
  try {
    if (!('Notification' in window) || Notification.permission !== 'granted' || !document.hidden) return;
    const opts = {body: n.text, icon: '/icon-192.png', tag: 'fm-' + n.id};
    if (navigator.serviceWorker && navigator.serviceWorker.ready) navigator.serviceWorker.ready.then(r => r.showNotification('FishMatch', opts)).catch(() => new Notification('FishMatch', opts)); else new Notification('FishMatch', opts);
  } catch (e) {}
}
async function pollUnread() {
  if (!me) { UNREAD.last = null; return; }
  try {
    const u = await api('GET', '/api/unread'), total = u.notifications + u.messages;
    setBadge('bell', u.notifications); setBadge('messages', u.messages);
    document.title = (total ? `(${total}) ` : '') + 'FishMatch';
    const id = u.latest ? u.latest.id : 0;
    if (UNREAD.last !== null && id > UNREAD.last) { toast('🔔 ' + u.latest.text); desktopNotify(u.latest); }
    UNREAD.last = id;
  } catch (e) { /* next poll tries again */ }
}
function startUnreadPoll() { if (!UNREAD.timer) UNREAD.timer = setInterval(pollUnread, 8000); }
document.addEventListener('visibilitychange', () => { if (!document.hidden) pollUnread(); });

/* chat box grows while typing so the whole message stays visible; Enter sends on computers, Shift+Enter = new line */
document.addEventListener('input', e => { const t = e.target; if (t.matches && t.matches('.cform textarea')) { t.style.height = 'auto'; t.style.height = (t.scrollHeight + 4) + 'px'; } });
document.addEventListener('keydown', e => {
  const t = e.target; if (!t.matches || !t.matches('.cform textarea') || e.key !== 'Enter' || e.shiftKey || e.isComposing || matchMedia('(pointer: coarse)').matches) return;
  e.preventDefault(); t.form.requestSubmit();
});
/* three dots on each notification: Delete, then Cancel / Okay */
Object.assign(actions, {
  async notifMenu(id) { const m = $('#nm-' + id), show = m.hidden; document.querySelectorAll('.nmenu').forEach(x => x.hidden = true); m.hidden = !show; },
  async notifAsk(id) {
    document.querySelectorAll('.nmenu').forEach(x => x.hidden = true);
    $('#modal').innerHTML = `<div class="mdl"><div class="mbox"><h3>Delete this notification?</h3><p class="dtext">It will be removed from your list.</p>
      <div class="mact"><button type="button" class="sm" data-act="closeModal">Cancel</button><button type="button" class="btn" data-act="notifDel" data-id="${id}">Okay</button></div></div></div>`;
  },
  async notifDel(id) { await api('DELETE', '/api/notifications/' + id); closeModal(); toast('Notification deleted.'); render(); }
});
document.addEventListener('click', e => { if (!e.target.closest('.nwrap')) document.querySelectorAll('.nmenu').forEach(x => x.hidden = true); });

/* order details: pickup/delivery schedule and proof of payment */
const ORDERS = {};
Object.assign(actions, {
  async orderInfo(id) {
    const o = ORDERS[id], open = o.status !== 'cancelled';
    const pay = o.proof ? `<p><a href="${esc(o.proof)}" target="_blank" rel="noopener"><img src="${esc(o.proof)}" alt="Proof of payment" style="max-width:100%;max-height:220px;border-radius:12px"></a></p><p class="dtext">${o.paid ? '✅ Payment confirmed by the seller.' : 'Waiting for the seller to confirm.'}</p>` : '<p class="dtext">No proof of payment yet.</p>';
    $('#modal').innerHTML = `<div class="mdl"><div class="mbox"><h3>${esc(o.species)}: order details</h3>
      ${whereHtml(o)}
      <p class="dtext"><b>Pickup / delivery:</b> ${o.pickup_at ? esc(o.pickup_at.replace('T', ' ')) + ' · ' + esc(o.pickup_place) : 'Not set yet'}</p>
      ${open ? `<form data-form="schedule"><div class="err-msg" id="err"></div><input type="hidden" name="id" value="${id}"><input type="datetime-local" name="when" value="${esc(o.pickup_at)}" required><input name="place" maxlength="150" placeholder="Place, e.g. Bulan public market" value="${esc(o.pickup_place)}" required style="margin-top:8px"><div class="mact"><button class="btn">Save schedule</button></div></form>` : ''}
      <p class="dtext" style="margin-top:14px"><b>Payment</b> (pay the seller directly, e.g. GCash. FishMatch does not handle money.)</p>${pay}
      ${open && !fisher() && !o.paid ? `<label class="dtext">Upload payment screenshot<input type="file" accept="image/*" class="prooffile" data-id="${id}"></label>` : ''}
      ${fisher() && o.proof && !o.paid ? `<p class="dtext">Check your own GCash or wallet first. A screenshot can be faked.</p><button type="button" class="btn" data-act="orderPaid" data-id="${id}">Confirm I received the money</button>` : ''}
      <div class="mact"><button type="button" class="sm" data-act="closeModal">Close</button></div></div></div>`;
  },
  async orderPaid(id) { await api('POST', `/api/orders/${id}/paid`); closeModal(); toast('Payment confirmed.'); render(); },
  async followSeller(id) { const r = await api('POST', '/api/follow/' + id); toast(r.following ? 'You are now following.' : 'Unfollowed.'); render(); },
  async chatPhoto() { $('#chatFile').click(); }
});
forms.schedule = async d => { await api('POST', `/api/orders/${d.id}/schedule`, {when: d.when, place: d.place}); closeModal(); toast('Schedule saved.'); render(); };
document.addEventListener('change', async e => {
  const t = e.target; if (!t.files || !t.files[0] || !(t.id === 'chatFile' || t.classList.contains('prooffile'))) return;
  try {
    toast('Uploading photo…');
    const url = await uploadImage(t.files[0]);
    if (t.id === 'chatFile') { await api('POST', CHAT.url, {body: url}); await pollChat(); const m = $('#msgs'); if (m) m.scrollTop = m.scrollHeight; }
    else { await api('POST', `/api/orders/${t.dataset.id}/proof`, {url}); closeModal(); toast('Proof of payment sent.'); render(); }
  } catch (err) { toast(err.message, true); }
  t.value = '';
});
priv.prices = async function () {
  const rows = await api('GET', '/api/prices');
  return {title: 'Price guide', html: `<div class="card"><p class="fine" style="margin-top:0">Based on active listings on FishMatch right now.</p>${rows.length ? `<div class="tw"><table><thead><tr><th>Fish</th><th>Location</th><th>Average / kg</th><th>Lowest</th><th>Highest</th><th>Listings</th></tr></thead><tbody>${rows.map(r => `<tr><td>${esc(r.species)}</td><td>${esc(r.location)}</td><td><b>${peso(r.avg)}</b></td><td>${peso(r.low)}</td><td>${peso(r.high)}</td><td>${r.n}</td></tr>`).join('')}</tbody></table></div>` : '<p class="empty">No active listings yet.</p>'}</div>`};
};

/* follower counts (tap to see who), last seen, follow, direct message, report and block */
function followBox(s) {
  const other = !me.is_admin && s.id !== me.id;
  return `<small class="muted lastseen" data-seen="${s.id}" style="display:block"></small>
  <p style="margin:6px 0"><button type="button" class="lnk" data-act="followList" data-id="${s.id}:followers">${s.followers || 0} ${s.followers === 1 ? 'follower' : 'followers'}</button> · <button type="button" class="lnk" data-act="followList" data-id="${s.id}:following">${s.following_n || 0} following</button></p>
  ${other ? `<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-bottom:8px">${s.blocked ? '' : `<button type="button" class="sm" data-act="followSeller" data-id="${s.id}">${s.following ? '✔ Following' : '+ Follow'}</button>`}${s.can_dm && !s.chat_order_id ? `<a class="sm" href="#/dm/${s.id}">✉ Direct message</a>` : ''}<button type="button" class="sm del" data-act="reportUser" data-id="${s.id}">Report</button><button type="button" class="sm del" data-act="blockUser" data-id="${s.id}">${s.blocked ? 'Unblock' : 'Block'}</button></div>${!s.blocked && !s.can_dm ? '<p class="fine" style="margin:0 0 8px">Direct message opens when you follow each other.</p>' : ''}` : ''}`;
}
const personRow = p => `<a class="convo" href="#/seller/${p.id}"><span class="pav" data-uid="${p.id}">${av(p, 'md')}</span><div class="ctxt"><b>${esc(p.name)}</b>${vBadge(p.verified)}<small>${p.role === 'buyer' ? 'Fish buyer' : 'Fisherfolk'} · ${esc(p.location)}</small></div></a>`;
const peopleHtml = rows => rows.length ? rows.map(personRow).join('') : '<p class="empty">No one found.</p>';
/* Find people: shows only people you opened before (you can remove each one); type to search everyone */
const PR_KEY = () => `fm_recent_people_${me.id}`;
const prGet = () => { try { const v = JSON.parse(localStorage.getItem(PR_KEY())); return Array.isArray(v) ? v : []; } catch (e) { return []; } };
const prSet = l => { try { localStorage.setItem(PR_KEY(), JSON.stringify(l.slice(0, 20))); } catch (e) {} };
const prHtml = () => { const l = prGet();
  return l.length ? `<div class="rhead"><b>Recent</b><button type="button" class="lnk" data-act="prClear">Clear all</button></div>` + l.map(p => `<div class="prow">${personRow(p)}<button type="button" class="rdots" data-act="prDel" data-id="${p.id}" aria-label="Remove ${esc(p.name)}" title="Remove">✕</button></div>`).join('')
    : '<p class="empty">Search a name or place to find people. People you open will show here so you can find them again.</p>'; };
let prRows = [];
priv.people = async function () {
  prRows = [];
  return {title: 'Find people', html: `<div class="card"><input id="peopleQ" type="search" placeholder="Search a name or place" aria-label="Search people" style="width:100%;box-sizing:border-box;margin-bottom:10px"><div id="peopleList">${prHtml()}</div></div>`};
};
let peopleWait;
document.addEventListener('input', e => {
  if (e.target.id !== 'peopleQ') return;
  clearTimeout(peopleWait);
  peopleWait = setTimeout(async () => {
    const q = e.target.value;
    if (!q.trim()) { if ($('#peopleList')) $('#peopleList').innerHTML = prHtml(); return; }
    try { const rows = await api('GET', '/api/people?q=' + encodeURIComponent(q)); prRows = rows; if (e.target.value === q && $('#peopleList')) $('#peopleList').innerHTML = peopleHtml(rows); } catch (err) { toast(err.message, true); }
  }, 300);
});
document.addEventListener('click', e => {
  const a = e.target.closest && e.target.closest('#peopleList a.convo'); if (!a || !me) return;
  const id = a.getAttribute('href').split('/').pop(), p = prRows.find(x => String(x.id) === id); if (!p) return;
  prSet([p, ...prGet().filter(x => String(x.id) !== id)]);
});
priv.saved = async function () {
  FEED.params = {saved: 1}; const d = await api('GET', '/api/feed?saved=1'); FEED.posts = d.posts; FEED.more = d.more;
  return {title: 'Saved', html: `<div class="feedcol"><div id="pfeed">${d.posts.length ? postsHtml(d.posts) : '<div class="card"><p class="empty">Nothing saved yet. Tap 🔖 Save on a post.</p></div>'}</div><div id="pmore">${moreBtn()}</div></div>`};
};
priv.dm = async function (id) {
  const url = '/api/chats/' + encodeURIComponent(id), t = await api('GET', url), o = t.other;
  CHAT.url = url; CHAT.me = t.me; CHAT.m = 0; CHAT.d = 0; CHAT.orders = orderTrack(t.orders); CHAT.other = {id: o.id, blocked: t.blocked};
  t.messages.forEach(m => chatSeen(m.id));
  return {title: 'Chats', html: `<div class="card chat mchat"><div class="chead"><a class="cback" href="#/messages" aria-label="Back to chats">‹</a><span class="pav" data-uid="${o.id}">${uLink(o.id, av(o, 'md'))}</span><div class="cname"><b>${uLink(o.id, esc(o.name))}</b><small class="lastseen" data-seen="${o.id}"></small></div><button type="button" class="cinfo" data-act="chatMenu" data-id="${o.id}" aria-label="Chat settings">⋮</button></div>
    <div id="otrack">${CHAT.orders}</div>
    <div id="msgs" class="msgs">${t.messages.length ? t.messages.map(msgHtml).join('') : '<p class="empty" id="nomsg">No messages yet. Say hello.</p>'}</div>
    ${t.can_send ? `<form data-form="send" class="cform"><div class="err-msg" id="err"></div><button type="button" class="cicon" data-act="chatPhoto" aria-label="Send a photo">${GAL_ICON}</button><input type="file" id="chatFile" accept="image/*" hidden><textarea name="body" rows="1" maxlength="1000" placeholder="Type a message" autocomplete="off" required></textarea><button class="btn csend" aria-label="Send">➤</button></form>` : '<p class="fine" style="padding:14px;text-align:center">You cannot send messages in this chat.</p>'}</div>`,
    after: () => { const m = $('#msgs'); if (m) { m.scrollTop = m.scrollHeight; m.querySelectorAll('img').forEach(i => i.addEventListener('load', () => { m.scrollTop = m.scrollHeight; })); } CHAT.timer = setInterval(pollChat, 4000); }};
};

/* where is my order? shown on top of the chat */
const ORDER_STEPS = ['Ordered', 'Accepted', 'On the way', 'Arrived'];
const orderStep = o => o.delivery === 'arrived' ? 3 : o.delivery === 'on_way' ? 2 : o.accepted ? 1 : 0;
const mapLink = o => 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(o.address);
const whereHtml = o => o.method === 'delivery' ? `<div class="owhere">🚚 <b>Deliver to:</b> ${esc(o.address)}<br>Landmark: ${esc(o.landmark)}<br><a href="${esc(mapLink(o))}" target="_blank" rel="noopener">🗺 Open in Google Maps</a></div>` : o.method === 'pickup' ? '<div class="owhere">🧺 <b>Pickup</b> by the buyer</div>' : '';
function orderTrack(list) {
  return (list || []).map(o => {
    const n = orderStep(o), seller = o.seller_id === me.id;
    const next = !seller ? '' : n === 0 ? ['orderAccept', 'Accept order'] : n === 1 ? (o.method === 'pickup' ? ['orderArrived', '📍 Ready for pickup'] : ['orderOnway', '🚚 On the way']) : n === 2 ? ['orderArrived', '📍 Arrived'] : ['orderDone', '✔ Completed'];
    return `<div class="otrack"><b>${esc(o.species)} · ${kg(o.quantity_kg)}</b><div class="osteps">${(o.method === 'pickup' ? ['Ordered', 'Accepted', 'Ready for pickup'] : ORDER_STEPS).map((s, i) => `<span class="${i <= (o.method === 'pickup' && n === 3 ? 2 : n) ? 'on' : ''}">${s}</span>`).join('')}</div>${whereHtml(o)}${next ? `<button type="button" class="sm" data-act="${next[0]}" data-id="${o.id}">${next[1]}</button>` : ''}</div>`;
  }).join('');
}
const sheet = html => { $('#modal').innerHTML = `<div class="mdl"><div class="mbox">${html}<div class="mact"><button type="button" class="sm" data-act="closeModal">Cancel</button></div></div></div>`; };
Object.assign(actions, {
  async orderOnway(id) { await api('POST', '/api/orders/' + id + '/onway'); toast('The buyer was told the order is on the way.'); render(); },
  async orderArrived(id) { await api('POST', '/api/orders/' + id + '/arrived'); toast('The buyer was notified.'); render(); },
  async chatMenu(id) {
    sheet(`<h3>Chat settings</h3><div class="cmenu"><a class="sm" href="#/seller/${id}" data-act="closeModal">👤 View profile</a><button type="button" class="sm del" data-act="chatDeleteAsk" data-id="${id}">🗑 Delete conversation</button>${me.is_admin ? '' : `<button type="button" class="sm" data-act="chatBlock" data-id="${id}">${CHAT.other.blocked ? 'Unblock' : '🚫 Block'}</button><button type="button" class="sm" data-act="reportUser" data-id="${id}">⚠ Report</button>`}</div>`);
    const a = $('#modal a[href]'); if (a) a.addEventListener('click', () => closeModal());
  },
  async chatDeleteAsk(id) { sheet(`<h3>Delete conversation?</h3><p>It will be removed from your chats only. The other person keeps their copy.</p><button type="button" class="btn" data-act="chatDelete" data-id="${id}">Okay</button>`); },
  async chatDelete(id) { await api('DELETE', '/api/chats/' + id); closeModal(); toast('Conversation deleted.'); go('#/messages'); },
  async chatBlock(id) {
    if (!CHAT.other.blocked) { sheet(`<h3>Block this account?</h3><p>You will not see each other's posts, and they cannot follow, message or order from you.</p><button type="button" class="btn" data-act="chatBlockYes" data-id="${id}">Okay</button>`); return; }
    await actions.chatBlockYes(id);
  },
  async chatBlockYes(id) { const r = await api('POST', '/api/block/' + id); closeModal(); toast(r.blocked ? 'Account blocked.' : 'Account unblocked.'); render(); }
});
document.addEventListener('input', e => {
  if (e.target.id !== 'chatQ') return;
  const q = e.target.value.trim().toLowerCase();
  document.querySelectorAll('#chatRows [data-name]').forEach(r => { r.style.display = r.dataset.name.includes(q) ? '' : 'none'; });
});
document.addEventListener('change', e => {
  if (e.target.name !== 'method') return;
  const f = e.target.closest('form'), box = f.querySelector('#delivBox'), on = e.target.value === 'delivery';
  box.hidden = !on; box.querySelectorAll('input').forEach(i => { i.required = on; });
});
/* recent searches, kept on this device only, each one can be deleted */
const RECENT_BOX = {mq: 'fish'};
let recentAll = {};
const recentKey = kind => `fm_recent_${me.id}_${kind}`;
const recentGet = kind => { try { const v = JSON.parse(localStorage.getItem(recentKey(kind))); return Array.isArray(v) ? v.map(String) : []; } catch (e) { return []; } };
const recentSet = (kind, list) => { try { localStorage.setItem(recentKey(kind), JSON.stringify(list.slice(0, 15))); } catch (e) {} };
function recentPaint(input) {
  const kind = RECENT_BOX[input.id], box = document.querySelector(`.recent[data-kind="${kind}"]`); if (!box) return;
  const list = recentGet(kind), all = recentAll[kind];
  box.hidden = !list.length || !!input.value.trim();
  box.innerHTML = `<div class="rhead"><b>Recent</b>${list.length > 3 ? `<button type="button" class="lnk" data-act="recentMore" data-id="${kind}">${all ? 'Show less' : 'See all'}</button>` : ''}</div>`
    + (all ? list : list.slice(0, 3)).map((t, i) => `<div class="ritem"><button type="button" class="ruse" data-act="recentUse" data-id="${kind}:${i}"><span class="rclock">🕘</span><span>${esc(t)}</span></button><button type="button" class="rdots" data-act="recentMenu" data-id="${kind}:${i}" aria-label="Options">•••</button></div>`).join('')
    + (all && list.length ? `<button type="button" class="lnk" data-act="recentClear" data-id="${kind}">Clear all searches</button>` : '');
}
const recentInput = kind => document.getElementById(kind === 'people' ? 'peopleQ' : 'mq');
const recentRepaint = kind => { const i = recentInput(kind); if (i) recentPaint(i); };
function recentSave(input) {
  const kind = RECENT_BOX[input.id], q = input.value.trim().slice(0, 60); if (!kind || !me || q.length < 2) return;
  recentSet(kind, [q, ...recentGet(kind).filter(x => x.toLowerCase() !== q.toLowerCase())]);
}
document.addEventListener('focusout', e => { if (RECENT_BOX[e.target.id]) recentSave(e.target); });
document.addEventListener('keydown', e => { if (e.key === 'Enter' && RECENT_BOX[e.target.id]) { recentSave(e.target); e.target.blur(); } });
document.addEventListener('input', e => { if (RECENT_BOX[e.target.id]) recentPaint(e.target); });
new MutationObserver(() => {
  if (!me) return;
  for (const id in RECENT_BOX) {
    const input = document.getElementById(id);
    if (!input || document.querySelector(`.recent[data-kind="${RECENT_BOX[id]}"]`)) continue;
    const box = document.createElement('div'); box.className = 'recent'; box.dataset.kind = RECENT_BOX[id];
    (input.closest('.filters') || input).insertAdjacentElement('afterend', box);
    recentAll[RECENT_BOX[id]] = false; recentPaint(input);
  }
}).observe(document.getElementById('root'), {childList: true, subtree: true});
Object.assign(actions, {
  async prDel(id) { prSet(prGet().filter(x => String(x.id) !== String(id))); const l = $('#peopleList'); if (l) l.innerHTML = prHtml(); },
  async prClear() { prSet([]); const l = $('#peopleList'); if (l) l.innerHTML = prHtml(); },
  async recentMore(kind) { recentAll[kind] = !recentAll[kind]; recentRepaint(kind); },
  async recentUse(arg) {
    const [kind, i] = arg.split(':'), input = recentInput(kind), q = recentGet(kind)[+i];
    if (!input || q === undefined) return;
    input.value = q; input.dispatchEvent(new Event('input', {bubbles: true})); recentSave(input);
  },
  async recentMenu(arg) {
    const [kind, i] = arg.split(':'), q = recentGet(kind)[+i];
    sheet(`<h3>Delete this search?</h3><p style="word-break:break-word">${esc(q)}</p><button type="button" class="btn" data-act="recentDelete" data-id="${arg}">Delete</button>`);
  },
  async recentDelete(arg) { const [kind, i] = arg.split(':'), list = recentGet(kind); list.splice(+i, 1); recentSet(kind, list); closeModal(); recentRepaint(kind); },
  async recentClear(kind) { sheet(`<h3>Clear all searches?</h3><button type="button" class="btn" data-act="recentClearYes" data-id="${kind}">Okay</button>`); },
  async recentClearYes(kind) { recentSet(kind, []); closeModal(); recentRepaint(kind); }
});
{ const v = document.querySelector('meta[name=viewport]'); if (v) v.content += ', interactive-widget=resizes-content'; }  // keyboard pushes the chat box up
Object.assign(actions, {
  async followList(arg) {
    const [id, which] = arg.split(':'), r = await api('GET', '/api/follows/' + id);
    $('#modal').innerHTML = `<div class="mdl"><div class="mbox"><h3>${which === 'followers' ? 'Followers' : 'Following'}</h3><div style="max-height:55vh;overflow:auto">${peopleHtml(r[which])}</div><div class="mact"><button type="button" class="sm" data-act="closeModal">Close</button></div></div></div>`;
    $('#modal').querySelectorAll('a.convo').forEach(x => x.addEventListener('click', () => closeModal()));
    paintOnline();
  },
  async blockUser(id) {
    const unblock = document.querySelector(`[data-act="blockUser"][data-id="${id}"]`).textContent === 'Unblock';
    if (!unblock && !confirm('Block this account? You will not see each other\'s posts, and they cannot follow, message or order from you.')) return;
    const r = await api('POST', '/api/block/' + id); toast(r.blocked ? 'Account blocked.' : 'Account unblocked.'); render();
  },
  async savePost(id) {
    const r = await api('POST', '/api/save/' + id); toast(r.saved ? 'Post saved.' : 'Removed from Saved.');
    const p = FEED.posts.find(x => String(x.id) === String(id)); if (p) p.saved = r.saved;
    const b = document.querySelector(`[data-act="savePost"][data-id="${id}"]`); if (b) { b.classList.toggle('on', r.saved); b.textContent = r.saved ? '🔖 Saved' : '🔖 Save'; }
  },
  async sharePost(id) {
    const url = location.origin + '/#/viewpost/' + id;
    try {
      if (navigator.share) await navigator.share({title: 'FishMatch', text: 'Look at this fish on FishMatch', url});
      else { await navigator.clipboard.writeText(url); toast('Link copied. Paste it in Facebook or Messenger.'); }
    } catch (e) { if (e.name !== 'AbortError') prompt('Copy this link:', url); }
  }
});
forms.announce = async d => { const r = await api('POST', '/api/admin/announce', d); toast(`Announcement sent to ${r.sent} ${r.sent === 1 ? 'user' : 'users'}.`); render(); };
/* green dot = online now */
let ONLINE = {ids: [], show: true};
function paintOnline() {
  const on = new Set(ONLINE.ids.map(String));
  document.querySelectorAll('a.plink[href^="#/seller/"]').forEach(a => { const av = a.querySelector('.av'); if (av) a.classList.toggle('isonline', on.has(a.getAttribute('href').split('/').pop())); });
  document.querySelectorAll('[data-uid]').forEach(e => e.classList.toggle('isonline', on.has(e.dataset.uid)));
  document.querySelectorAll('[data-seen]').forEach(e => {
    const id = e.dataset.seen, m = (ONLINE.seen || {})[id];
    const t = on.has(id) ? 'Active now' : m === undefined ? '' : 'Active ' + (m < 60 ? Math.max(1, m) + (m <= 1 ? ' minute' : ' minutes') : Math.floor(m / 60) + (m < 120 ? ' hour' : ' hours')) + ' ago';
    if (e.textContent !== t) e.textContent = t;  // only on change, or the page watcher would loop
  });
}
async function pollOnline() {
  if (!me || document.hidden) return;
  try { ONLINE = await api('GET', '/api/online'); paintOnline(); } catch (e) {}
}
setInterval(pollOnline, 30000);
document.addEventListener('visibilitychange', pollOnline);
window.addEventListener('hashchange', pollOnline);
(() => {
  let wait, last = 0;
  new MutationObserver(() => {
    clearTimeout(wait);
    wait = setTimeout(() => {
      if (me && Date.now() - last > 10000) { last = Date.now(); pollOnline(); }
      paintOnline();
      const grid = document.querySelector('.sgrid');
      if (grid && me && !document.getElementById('onlineCard')) {
        const del = [...grid.children].find(c => /Delete account/.test((c.querySelector('h3') || {}).textContent || ''));
        (del || grid).insertAdjacentHTML(del ? 'beforebegin' : 'beforeend', `<div class="card" id="onlineCard"><h3 class="sh">Active status</h3><p class="sp2">Show a green dot when you are online.</p><label style="display:flex;gap:10px;align-items:center"><input type="checkbox" id="onlineToggle" style="width:20px;height:20px" ${ONLINE.show ? 'checked' : ''}> Show that I am online</label></div>`);
        api('GET', '/api/online').then(r => { ONLINE = r; const t = $('#onlineToggle'); if (t) t.checked = r.show; }).catch(() => {});
      }
    }, 150);
  }).observe(document.body, {childList: true, subtree: true});
})();
document.addEventListener('change', async e => {
  if (e.target.id !== 'onlineToggle') return;
  try { ONLINE = await api('POST', '/api/online', {on: e.target.checked}); toast(ONLINE.show ? 'Others can see when you are online.' : 'Your online status is hidden.'); paintOnline(); }
  catch (err) { toast(err.message, true); }
});
(() => {
  const st = document.createElement('style');
  st.textContent = `.plink{position:relative;display:inline-block}a.plink.isonline::after,.pav.isonline::after{content:"";position:absolute;right:0;bottom:2px;width:11px;height:11px;border-radius:50%;background:#31c453;border:2px solid #fff}
  .pav{position:relative;display:inline-block}.actname{font-weight:700}.actname.isonline::after{content:"";display:inline-block;width:10px;height:10px;border-radius:50%;background:#31c453;margin-left:6px}
  .actbox{margin-bottom:8px}.actbox summary{cursor:pointer;display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}.actbox ul{list-style:none;padding:0;margin:8px 0 0}.actbox li{padding:8px 0;border-top:1px solid var(--line);overflow-wrap:anywhere}.actbox li small{display:block;color:var(--mute)}`;
  document.head.appendChild(st);
})();
