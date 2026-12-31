// façades : la liste complète des fenêtres en relief et le même tirage des pièces, à chaque ouverture
// (le jeu les décide selon l'ordre d'arrivée des photos, donc au hasard d'une page à l'autre)
return await p.evaluate(async () => { const W = window.__W(), L = W.LR2, o = []; L.ok = 1;
 for (let i = 0; i < W.winMats.length; i++) { const m = W.winMats[i]; for (let k = 0; k < 100 && m.map && !m.map.image; k++) await new Promise(r => setTimeout(r, 200));
  const key = m.map && W.lr2Key(m.map.image), d = L.def[key]; let a = m.userData.lr2 ? 1 : 0;
  if (!a && d && !(i < 12 && key === 'gen')) { delete m.userData.lr2x; a = W.lr2Add(m, d) ? 2 : 0; }
  if (a) { const v = m.userData.lr2.uL2M.value; o.push(i + ':' + key + ':' + a + ':' + v.w); v.w = 37 + (v.w % 1); } else o.push(i + ':' + key + ':0'); }
 return o.join(' ') + ' pc' + L.pc; });
