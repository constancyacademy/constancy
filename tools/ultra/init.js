const r = await p.evaluate(async () => { const W = window.__W(), T = window.__T(), o = {}; W.G.mode = 'play'; 
 W.G.started = true; if (W.P) { W.P.day = 5; W.P.nightStart = 0; W.P.dayT = 840; } window.__wx = 0.85; W.WX.rain = 0.85; W.WX.wet = 1;
 o.mode = W.G.mode; o.foot = W.G.onFoot; o.car = W.G.car && [W.G.car.x, W.G.car.z, W.G.car.h, W.G.car.id]; o.ride = W.G.ride; o.cars = W.CARS && W.CARS.map(c => c.id + ':' + c.name); o.isGL2 = T.renderer.capabilities.isWebGL2; o.lamps = W.lampPos && W.lampPos.length; o.snow = W.SNOW && W.SNOW.k;
 try { if (W.G.onFoot) { T.finishEnter({ own: true }); } } catch (e) { o.e = e.message; } o.foot2 = W.G.onFoot; return o; });
return r;
