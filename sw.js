// Guarda uma cópia do painel no aparelho, para abrir sem internet.
// Com internet vale sempre a versão do site; a cópia só entra se a rede falhar ou demorar.
// O Firebase não passa por aqui.
const COPIA='palco-aceso-1',ESPERA=3000;
const ARQUIVOS=['./','manual.html','logo.svg','app.webmanifest','icone-192.png'];
const FONTES='https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700..800&family=Figtree:wght@400..700&display=swap';
const RAIZ=new URL('./',self.location).href;
const chave=u=>{const x=new URL(u);x.search='';x.hash='';return x.href===RAIZ+'index.html'?RAIZ:x.href};   // ?demo e ?v= são a mesma página

async function guardaFontes(c){const r=await fetch(FONTES,{mode:'cors'});if(!r.ok)return;await c.put(FONTES,r.clone());
  await Promise.all([...(await r.text()).matchAll(/url\((https:\/\/fonts\.gstatic\.com[^)]+)\)/g)].map(async m=>{const f=await fetch(m[1],{mode:'cors'});if(f.ok)await c.put(m[1],f)}))}

self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(COPIA);
  await c.addAll(ARQUIVOS.map(a=>new Request(a,{cache:'reload'})));
  await guardaFontes(c).catch(()=>{});   // sem a fonte o painel abre igual, só com outra letra
  await self.skipWaiting()})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  for(const n of await caches.keys())if(n.startsWith('palco-aceso-')&&n!==COPIA)await caches.delete(n);
  await self.clients.claim()})()));

async function daRede(req,k){const r=await fetch(req.url,{cache:'no-cache'});
  if(r.ok&&!r.redirected){const c=await caches.open(COPIA);await c.put(k,r.clone())}
  return r}
async function responde(e){const k=chave(e.request.url),rede=daRede(e.request,k);
  e.waitUntil(rede.catch(()=>{}));   // se a rede só demorou, a cópia fica atualizada para a próxima
  const copia=await (await caches.open(COPIA)).match(k);if(!copia)return rede;
  let t;const demora=new Promise(ok=>{t=setTimeout(ok,ESPERA)});
  try{const r=await Promise.race([rede,demora]);return r&&r.ok?r:copia}catch{return copia}finally{clearTimeout(t)}}
async function fonte(req){const c=await caches.open(COPIA),v=await c.match(req.url);if(v)return v;
  const r=await fetch(req);if(r.ok)c.put(req.url,r.clone()).catch(()=>{});return r}

self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET')return;
  if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){e.respondWith(fonte(q));return}
  if(!u.href.startsWith(RAIZ)||u.searchParams.has('nc'))return;   // ?nc= é a conferência de versão: só vale a rede
  e.respondWith(responde(e))});
