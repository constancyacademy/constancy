const o=[]; const E0=[['insta',{ios:true,app:'Instagram',browser:'safari'}],['appli android',{android:true,app:'app',browser:'chrome-android'}]];
for(const l of ['en','pt','ru']){ await p.goto('http://localhost:8765/t_n.html?nostat=1&noreve=1&portail=y8&lang='+l); await p.waitForTimeout(9000);
 const rd=()=>p.evaluate(()=>[...document.querySelectorAll('.panel')].filter(e=>e.getClientRects().length).map(e=>e.innerText.replace(/\n+/g,' / ').slice(0,900)).join(' || '));
 await ev("(installDesktopGuide(),1)"); await p.waitForTimeout(1200); o.push(l+' ordi '+await rd());
 for(const [n,e] of E0){ await ev(`(envInfo=()=>(${JSON.stringify(e)}),installGuide(),1)`); await p.waitForTimeout(900); o.push(l+' '+n+' '+await rd()); } }
return o.join('\n');
