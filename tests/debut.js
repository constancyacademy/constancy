// node debut.js <url> <tag> : captures toutes les 100 ms pendant les 4 premières secondes (ordinateur)
const { chromium } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url, tag] = process.argv.slice(2); const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader','--mute-audio'] });
 const { devices } = require('/home/claude/pw/node_modules/playwright'); const ctx = await b.newContext(process.env.MOB ? { ...devices['iPhone 13'] } : { viewport: { width: 1440, height: 860 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
 const p = await ctx.newPage(); const cdp = await ctx.newCDPSession(p); const shots = [];
 await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 60, everyNthFrame: 1 }); const t0 = Date.now();
 cdp.on('Page.screencastFrame', async f => { shots.push([Date.now() - t0, f.data]); try { await cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }); } catch (e) {} });
 await p.goto(url, { waitUntil: 'commit' }); await p.waitForTimeout(+(process.env.DUR || 5000)); await cdp.send('Page.stopScreencast').catch(() => {});
 const fs = require('fs'); fs.mkdirSync('/home/claude/cap/' + (process.env.DIR || 'debut'), { recursive: true }); shots.forEach(([t, d], i) => fs.writeFileSync(`/home/claude/cap/${process.env.DIR || 'debut'}/${tag}_${String(i).padStart(3, '0')}_${t}.jpg`, Buffer.from(d, 'base64')));
 console.log(tag, shots.length, 'images'); await b.close(); })();
