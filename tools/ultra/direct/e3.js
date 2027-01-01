return await p.evaluate(async () => { const r = await window.__UBANC.lance({ n: 3, nc: 2, coupe: false, lieux: [-225] }); return window.__UBANC.texte(); });
