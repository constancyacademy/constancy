// tour court d'une version : ville, à pied, campagne, vol, menus, dans le format demandé
module.exports=async({p,log,ev})=>{const n=process.env.NOM||'t';const s=async k=>p.screenshot({path:`/home/user/t/to_${n}_${k}.jpg`,type:'jpeg',quality:78,timeout:120000});
const T=()=>p.evaluate(()=>[...document.querySelectorAll('#screen *')].filter(e=>!e.children.length&&e.offsetParent&&e.nodeName!=='STYLE').map(e=>e.textContent.trim()).filter(Boolean).join(' · ').slice(0,260));
await p.waitForTimeout(9000);await ev("(()=>{G.mission=null;if(G.onFoot){G.inside=false;finishEnter({own:true});}G.mode='play';G.car.x=4;G.car.z=150;G.car.h=3.14;G.car.v=14;return 1})()");await p.waitForTimeout(4000);await s('ville');log('ville',await ev("[renderer.info.render.calls,GAME_V,LANG].join(' ')"));
await ev("(()=>{G.car.x=4;G.car.z=1500;G.car.v=10;return 1})()");await p.waitForTimeout(6000);await s('camp');log('campagne',await ev("renderer.info.render.calls"));
for(const [k,f] of [['shop','openNeonShop()'],['carte','openMap3D()'],['tel','(setMode("menu"),phoneShop())']]){await ev(`(()=>{try{${f};return 1}catch(e){return String(e)}})()`).then(r=>r!==1&&log(k,r));await p.waitForTimeout(3000);await s(k);log(k,await T());await ev("(()=>{try{resume()}catch(e){}return 1})()");await p.waitForTimeout(800);}
};
