await p.addScriptTag({ path: '/home/user/ultra/rue.js' });
return await p.evaluate(async () => { const R = window.__RUE; const nf = await R.props(R.row(-124,-24,-1,4.5)); const res = await R.go(R.crowd(-124,-22,[-1],2.6), [{m:'c6',x:-7,z:-90,h:0},{m:'c3',x:-7,z:-72,h:0},{m:'c1',x:-7,z:-40,h:0},{m:'c2',x:-7,z:-32,h:0}]); return [nf].concat(res); });
