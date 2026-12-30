await p.addScriptTag({ path: '/home/user/ultra/rue.js' });
return await p.evaluate(async () => { const R = window.__RUE; const nf = await R.props(R.row(-186,-80,-1,4.5)); const res = await R.go(R.crowd(-186,-78,[-1],2.6), [{m:'c3',x:-7,z:-146,h:0},{m:'c1',x:-7,z:-128,h:0},{m:'c7',x:-7,z:-94,h:0},{m:'c6',x:-7,z:-86,h:0}]); return [nf].concat(res); });
