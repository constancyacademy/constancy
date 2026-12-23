/* Règles de contrôle du relais, à part pour pouvoir être essayées seules */
export const PROTO = 1;
export const CODE = /^\/s\/([A-HJ-NP-Z2-9]{8})$/, JETON = /^[a-z0-9]{16}$/;
export const MAX_ETAT = 220, MAX_FICHE = 900, GARDE = 90000;   // octets, octets, ms pendant lesquelles la place d'un joueur coupé reste à lui

export const nb = (v, max) => typeof v === "number" && Number.isFinite(v) && Math.abs(v) <= max;
const mot = (v, max) => typeof v === "string" && v.length <= max && /^[\w \-|.]*$/.test(v);

/* ["e", heure, mode, x, y, z, cap, tangage, roulis, vitesse, volant, drapeaux, geste, rythme du geste] */
export function etatValide(m) {
  return m.length === 14 && nb(m[1], 1e13) && [0, 1, 2, 3].includes(m[2]) && nb(m[3], 20000) && nb(m[4], 5000) && nb(m[5], 20000)
    && nb(m[6], 1e4) && nb(m[7], 7) && nb(m[8], 7) && nb(m[9], 400) && nb(m[10], 2) && Number.isInteger(m[11]) && m[11] >= 0 && m[11] < 256
    && mot(m[12], 32) && nb(m[13], 10);
}
/* ["h", heure du jeu, pluie] · seulement de celui qui invite */
export const heureValide = m => m.length === 3 && typeof m[1] === "number" && m[1] >= 0 && m[1] < 24.01 && typeof m[2] === "number" && m[2] >= 0 && m[2] <= 1;
/* ["c", acte, numéro, x, z, valeur] · course, convoi et fuite */
export const courseValide = m => m.length === 6 && Number.isInteger(m[1]) && m[1] >= 0 && m[1] <= 6 && Number.isInteger(m[2]) && m[2] >= 0 && m[2] < 1e6 && nb(m[3], 20000) && nb(m[4], 20000) && nb(m[5], 1e13);
/* pseudos : un nom grossier devient « ton ami » chez l'autre · lettres remplacées par des chiffres, accents, points et répétitions compris */
const GROS = /f+u+c+k|s+h+i+t+([tsyhf]|$)|b+i+t+c+h|n+i+g+g+(e+r|a)|^n+i+g+(a+|e+r+)s?$|^n+e+g+r+[oe]|c+u+n+t|f+a+g+(g?o+t|$)|w+h+o+r+e|s+l+u+t|p+o+r+n|^r+a+p+(e|i)|h+i+t+l+e+r|n+a+z+i+s?$|^p+u+t+(e+$|a+$|a+i+n|o+$)|s+a+l+o+p|c+o+n+(a+r+d|a+s+e)|e+n+c+u+l|^n+i+q+u|n+i+q+u+e+(r|t+a)|b+a+t+a+r+d|m+e+r+d|^p+e+d+e+$|f+i+c+k|s+c+h+l+a+m+p|h+u+r+e+n|f+o+t+z+e|a+r+s+c+h+l|m+i+e+r+d|j+o+d+e+r|c+a+b+r+o+n|m+a+r+i+c+o+n|p+e+n+d+e+j|c+a+r+a+l+h|b+u+c+e+t|v+i+a+d+o|х+у+(й|е|я)|п+и+з+д|б+л+я+(т|д)|е+б+а+(т|н|л)|с+у+к+а|п+и+д+(о|а)+р|м+у+д+а+к/u;
export function nomPropre(n) { const s = n.toLowerCase().replace(/й/g, "\u0001").normalize("NFD").replace(/\p{M}/gu, "").replace(/\u0001/g, "й").replace(/[013457@$!|]/g, c => ({ 0: "o", 1: "i", 3: "e", 4: "a", 5: "s", 7: "t", "@": "a", $: "s", "!": "i", "|": "i" })[c]).replace(/[^\p{L}]/gu, ""); return GROS.test(s) ? "" : n; }
/* ["f", fiche] : la fiche est reconstruite champ par champ, tout ce qui n'est pas prévu disparaît */
export function ficheNette(f) {
  if (!f || typeof f !== "object" || Array.isArray(f)) return null;
  const r = { v: PROTO, n: nomPropre(String(f.n || "").replace(/[^\p{L}\p{N} _.\-]/gu, "").trim().slice(0, 16)) };
  if (!mot(f.auto, 16) || !mot(f.engin, 16)) return null;
  r.auto = f.auto; r.engin = f.engin;
  if (typeof f.mod === "string" && /^[\w.]{1,24}$/.test(f.mod)) r.mod = f.mod;
  if (Number.isInteger(f.col) && f.col >= 0 && f.col <= 0xffffff) r.col = f.col;
  for (const k of ["gv", "gm"]) if (typeof f[k] === "string" && /^(g\d\d\.\d(-|$)){1,10}$/.test(f[k])) r[k] = f[k];
  const l = f.look && typeof f.look === "object" ? f.look : {}; r.look = {};
  for (const k of Object.keys(l).slice(0, 24)) if (/^[a-zA-Z]{1,14}$/.test(k) && (nb(l[k], 1e8) || typeof l[k] === "boolean" || (typeof l[k] === "string" && mot(l[k], 16)))) r.look[k] = l[k];
  if (Array.isArray(f.gr) && f.gr.length === 3 && f.gr.every(v => nb(v, 20000))) r.gr = f.gr;
  if (Array.isArray(f.siege) && f.siege.length === 4 && f.siege.every(v => nb(v, 5))) r.siege = f.siege;
  return r;
}
