return await p.evaluate(() => { const c = window.__T().renderer.domElement; return [c.width, c.height]; });
