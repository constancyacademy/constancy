S () 
{ 
    t=$1;
    shift;
    echo "const O=[]; for (const N of [$(echo $* | tr ' ' ',')]) { const r = await p.evaluate(N => { const UL = window.__ULTRA; window.__norender = true; while (UL.fr < N - 2) { window.__step(1000 / 60); window.__step(1000 / 60); UL.simT += 1 / 30; UL.fr++; } window.__norender = false; window.__FRAME(false); return window.__FRAME(window.__STD||false); }, N); save('/home/user/ultra/o/$t' + String(N).padStart(3,'0') + '.jpg', r.b); if (r.a) save('/home/user/ultra/o/$t' + String(N).padStart(3,'0') + 's.jpg', r.a); delete r.a; delete r.b; O.push(r); } return O;"
}
