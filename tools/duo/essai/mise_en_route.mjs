/* Code à lancer avec l'outil « execute » du connecteur Cloudflare de Claude, pour (re)poser constancy-duo et constancy-essai. Aucune clé dedans.
   usage : node tools/duo/essai/mise_en_route.mjs <commit de jeu-a-deux à servir>  → écrit /tmp/deploy.js après un essai à blanc
   Avant, avec esbuild : tools/duo/relais/salon.mjs → /tmp/salon.min.js (--bundle --format=esm --minify --external:cloudflare:workers --charset=utf8) et tools/duo/essai/page.mjs → /tmp/page.min.js (--format=esm --minify --charset=utf8) */
import fs from 'fs';import crypto from 'crypto';
const COMMIT=process.argv[2];if(!/^[0-9a-f]{40}$/.test(COMMIT||''))throw new Error('commit complet attendu');
const lit=f=>JSON.stringify(fs.readFileSync(f,'utf8').trimEnd()).replace(/[\u0000-\u001f\u2028\u2029]/g,c=>'\\u'+c.charCodeAt(0).toString(16).padStart(4,'0'));
const h=f=>crypto.createHash('sha256').update(fs.readFileSync(f,'utf8').trimEnd()).digest('hex').slice(0,16);
const code=`async () => {
const A = "/accounts/" + accountId + "/workers", COMMIT = "${COMMIT}";
const salon = ${lit('/tmp/salon.min.js')};
const page = ${lit('/tmp/page.min.js')};
const h = async s => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)))].map(b => b.toString(16).padStart(2, "0")).join("").slice(0, 16);
const hs = await h(salon), hp = await h(page);
if (hs !== "${h('/tmp/salon.min.js')}" || hp !== "${h('/tmp/page.min.js')}") return { arret: "texte recopié différent, rien créé", hs, hp };
let sub = null; try { sub = (await cloudflare.request({ method: "GET", path: A + "/subdomain" })).result?.subdomain; } catch (e) {}
if (!sub) for (const n of ["constancy-jeu", "constancy-essais", "constancy-city"]) { try { sub = (await cloudflare.request({ method: "PUT", path: A + "/subdomain", body: { subdomain: n } })).result?.subdomain; if (sub) break; } catch (e) { if (n === "constancy-city") throw e; } }
const la = ((await cloudflare.request({ method: "GET", path: A + "/scripts" })).result || []).map(s => s.id);
const pose = async (nom, fichier, texte, meta) => { const f = new FormData(); f.append("metadata", new Blob([JSON.stringify({ main_module: fichier, compatibility_date: "2026-12-01", ...meta })], { type: "application/json" })); f.append(fichier, new Blob([texte], { type: "application/javascript+module" }), fichier);
  const r = await cloudflare.request({ method: "PUT", path: A + "/scripts/" + nom, body: f }); const s = await cloudflare.request({ method: "POST", path: A + "/scripts/" + nom + "/subdomain", body: { enabled: true, previews_enabled: false } }); return [r.success, s.success]; };
const duo = await pose("constancy-duo", "salon.mjs", salon, { bindings: [{ type: "durable_object_namespace", name: "SALON", class_name: "Salon" }, { type: "plain_text", name: "ORIGINES", text: "https://constancy-essai." + sub + ".workers.dev" }], ...(la.includes("constancy-duo") ? {} : { migrations: { new_tag: "v1", new_sqlite_classes: ["Salon"] } }) });
const essai = await pose("constancy-essai", "page.mjs", page, { bindings: [{ type: "plain_text", name: "COMMIT", text: COMMIT }] });
return { avant: la, sub, duo, essai, lien: "https://constancy-essai." + sub + ".workers.dev/" };
}`;
fs.writeFileSync('/tmp/deploy.js',code);
// essai à blanc avec une fausse API
const vus=[];globalThis.accountId='x';globalThis.cloudflare={request:async o=>{vus.push([o.method,o.path,o.body instanceof FormData?[...o.body.keys()].join():JSON.stringify(o.body)]);if(o.path.endsWith('/subdomain')&&o.method==='GET')return{result:null};if(o.path.endsWith('workers/subdomain'))return{result:o.body};return{success:true,result:[]}}};
console.log(await (0,eval)('('+code+')')(),vus,code.length);
