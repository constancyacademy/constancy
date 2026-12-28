return await p.evaluate(() => { const W = window.__W(); let n = 0, v = 0; W.carMesh.traverse(m => { if (m.isMesh) { n++; v += m.geometry.attributes.position.count; } }); return [n, v]; });
