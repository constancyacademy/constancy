/* PAGE D'ESSAI DU JEU À DEUX (Cloudflare Worker) · à part de constancy.fr, qui n'est jamais modifié.
   Sert essai-duo.html et les fichiers du jeu pris dans le dépôt public, à un commit précis (env.COMMIT). Si GitHub limite, le même fichier est pris sur constancy.fr. */
const TYPES = { html: "text/html; charset=utf-8", js: "text/javascript; charset=utf-8", json: "application/json; charset=utf-8", css: "text/css; charset=utf-8", glb: "model/gltf-binary", gltf: "model/gltf+json", webp: "image/webp", jpg: "image/jpeg", jpeg: "image/jpeg", png: "image/png", svg: "image/svg+xml", ico: "image/x-icon", mp3: "audio/mpeg", ogg: "audio/ogg", wav: "audio/wav", mp4: "video/mp4", webm: "video/webm", woff2: "font/woff2", webmanifest: "application/manifest+json" };
const BASE = "https://raw.githubusercontent.com/constancyacademy/constancy/";
export default {
  async fetch(req, env) {
    if (req.method !== "GET" && req.method !== "HEAD") return new Response("non", { status: 405 });
    const u = new URL(req.url); let p = u.pathname;
    if (p === "/robots.txt") return new Response("User-agent: *\nDisallow: /\n");
    if (p === "/" || p === "/index.html") p = "/essai-duo.html";
    else if (!/^\/(assets|icons)\/[\w./-]+$/.test(p) && p !== "/manifest.webmanifest" || p.includes("..")) return new Response("introuvable", { status: 404 });
    const page = p === "/essai-duo.html", type = TYPES[p.split(".").pop().toLowerCase()]; if (!type) return new Response("introuvable", { status: 404 });
    const h = {}, plage = req.headers.get("Range"); if (plage) h.Range = plage; /* sons et vidéos sur iPhone */
    const prend = a => fetch(a, { method: req.method, headers: h, cf: { cacheEverything: true, cacheTtl: 86400 } });
    let r = await prend(BASE + env.COMMIT + p); if (!r.ok && r.status !== 416 && !page) r = await prend("https://constancy.fr" + p);
    const s = new Headers({ "Content-Type": type, "X-Robots-Tag": "noindex, nofollow", "Cache-Control": page ? "no-cache" : r.ok ? "public, max-age=86400" : "no-store", "Accept-Ranges": "bytes" });
    for (const k of ["Content-Range", "Content-Length", "ETag"]) { const v = r.headers.get(k); if (v && !(k === "Content-Length" && r.headers.get("Content-Encoding"))) s.set(k, v); }
    return new Response(r.body, { status: r.status, headers: s });
  }
};
