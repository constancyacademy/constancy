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
/* ["f", fiche] : la fiche est reconstruite champ par champ, tout ce qui n'est pas prévu disparaît */
export function ficheNette(f) {
  if (!f || typeof f !== "object" || Array.isArray(f)) return null;
  const r = { v: PROTO, n: String(f.n || "").replace(/[^\p{L}\p{N} _.\-]/gu, "").trim().slice(0, 16) };
  if (!mot(f.auto, 16) || !mot(f.engin, 16)) return null;
  r.auto = f.auto; r.engin = f.engin;
  const l = f.look && typeof f.look === "object" ? f.look : {}; r.look = {};
  for (const k of Object.keys(l).slice(0, 24)) if (/^[a-zA-Z]{1,14}$/.test(k) && (nb(l[k], 1e8) || typeof l[k] === "boolean" || (typeof l[k] === "string" && mot(l[k], 16)))) r.look[k] = l[k];
  if (Array.isArray(f.siege) && f.siege.length === 4 && f.siege.every(v => nb(v, 5))) r.siege = f.siege;
  return r;
}
