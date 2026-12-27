/* JEU À DEUX · LE RELAIS (Cloudflare Worker + Durable Object)
   Un salon = 2 joueurs au plus. Le relais recopie à l'un ce que l'autre envoie, après contrôle. Il ne garde rien : ni position, ni pseudo, ni adresse IP.
   Essai sans compte ni mise en ligne : npx wrangler dev --local (voir LISEZMOI.txt). */
import { DurableObject } from "cloudflare:workers";

import { PROTO, CODE, JETON, MAX_ETAT, MAX_FICHE, GARDE, nb, etatValide, ficheNette, heureValide, courseValide } from "./regles.mjs";

const DEBIT = 25, RESERVE = 50, FAUTES = 40;            // messages par seconde, rafale permise, messages refusés avant de couper

export class Salon extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env); this.seaux = new Map(); this.garde = new Map(); this.fiches = new Map();
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair("ping", "pong")); // un hôte qui attend seul ne réveille pas le salon et ne coûte rien
  }
  places() { return this.ctx.getWebSockets().filter(w => w.readyState === 1).map(w => ({ w, a: w.deserializeAttachment() })).filter(p => p.a); }
  dire(w, m) { try { w.send(JSON.stringify(m)); } catch (e) {} }

  async fetch(req) {
    const j = new URL(req.url).searchParams.get("j") || ""; const [client, serveur] = Object.values(new WebSocketPair());
    const refus = (code, mot) => { serveur.accept(); serveur.close(code, mot); return new Response(null, { status: 101, webSocket: client }); };
    if (!JETON.test(j)) return refus(4000, "jeton");
    const now = Date.now(), la = this.places(), moi = la.find(p => p.a.j === j);
    for (const [q, g] of this.garde) if (g.fin < now) { this.garde.delete(q); this.fiches.delete(q); }
    const pris = new Map(la.filter(p => p.a.j !== j).map(p => [p.a.n, p.a.j]));
    for (const [q, g] of this.garde) if (q !== j && !pris.has(g.n)) pris.set(g.n, q);
    const rendu = moi ? moi.a.n : this.garde.has(j) ? this.garde.get(j).n : null;
    const n = rendu != null && !pris.has(rendu) ? rendu : !pris.has(0) ? 0 : !pris.has(1) ? 1 : -1;
    if (n < 0) return refus(4003, "complet");
    if (moi) { moi.w.serializeAttachment(null); try { moi.w.close(4001, "remplace"); } catch (e) {} }
    this.garde.delete(j);
    this.ctx.acceptWebSocket(serveur); serveur.serializeAttachment({ n, j });
    const autre = la.find(p => p.a.j !== j);
    this.dire(serveur, ["s", { v: PROTO, n, ami: !!autre }]);
    if (autre) { this.dire(autre.w, ["a", 1]); const f = this.fiches.get(autre.a.j); if (f) this.dire(serveur, ["f", f]); else this.dire(autre.w, ["?"]); }
    return new Response(null, { status: 101, webSocket: client });
  }

  webSocketMessage(ws, brut) {
    const a = ws.deserializeAttachment(); if (!a) return;
    const now = Date.now(), s = this.seaux.get(a.j) || { r: RESERVE, t: now, f: 0 }; this.seaux.set(a.j, s);
    s.r = Math.min(RESERVE, s.r + (now - s.t) / 1000 * DEBIT); s.t = now;
    const faute = () => { if (++s.f > FAUTES) { this.seaux.delete(a.j); try { ws.close(4008, "abus"); } catch (e) {} } };
    if (s.r < 1) return faute(); s.r--;
    if (typeof brut !== "string" || brut.length > MAX_FICHE) return faute();
    let m; try { m = JSON.parse(brut); } catch (e) { return faute(); } if (!Array.isArray(m)) return faute();
    const autre = this.places().find(p => p.a.j !== a.j);
    if (m[0] === "e") { if (brut.length > MAX_ETAT || !etatValide(m)) return faute(); if (autre) { try { autre.w.send(brut); } catch (e) {} } }
    else if (m[0] === "f") { const f = ficheNette(m[1]); if (!f) return faute(); this.fiches.set(a.j, f); if (autre) this.dire(autre.w, ["f", f]); }
    else if (m[0] === "h") { if (a.n !== 0 || !heureValide(m)) return faute(); if (autre) this.dire(autre.w, m); }
    else if (m[0] === "c") { if (!courseValide(m)) return faute(); if (autre) this.dire(autre.w, m); }
    else if (m[0] === "t" && nb(m[1], 1e13)) this.dire(ws, ["t", m[1]]);
    else if (m[0] === "x") { ws.serializeAttachment(null); this.fiches.delete(a.j); if (autre) this.dire(autre.w, ["a", 0]); try { ws.close(1000, "fin"); } catch (e) {} }
    else faute();
  }
  parti(ws) { const a = ws.deserializeAttachment(); if (!a) return; ws.serializeAttachment(null); this.garde.set(a.j, { n: a.n, fin: Date.now() + GARDE }); this.seaux.delete(a.j); for (const p of this.places()) if (p.a.j !== a.j) this.dire(p.w, ["a", 2]); }
  webSocketClose(ws, code) { this.parti(ws); try { ws.close(code === 1006 || code === 1005 ? 1000 : code); } catch (e) {} }
  webSocketError(ws) { this.parti(ws); }
}

export default {
  fetch(req, env) {
    const u = new URL(req.url); if (u.pathname === "/sante") return new Response("ok");
    const m = u.pathname.match(CODE); if (!m) return new Response("introuvable", { status: 404 });
    if ((req.headers.get("Upgrade") || "").toLowerCase() !== "websocket") return new Response("websocket attendu", { status: 426 });
    const permis = (env.ORIGINES || "").split(",").map(s => s.trim()).filter(Boolean), o = req.headers.get("Origin") || "";
    if (permis.length && !permis.some(p => p.startsWith("*.") ? o.endsWith(p.slice(1)) : o === p)) return new Response("origine refusée", { status: 403 });
    return env.SALON.get(env.SALON.idFromName(m[1])).fetch(req);
  }
};
