// d'où vient chaque changement d'argent · T, DUREE
const pil=`()=>{__EV('__pil()')}`;module.exports=async({p,E,step,log})=>{const e=process.env,src=require('fs').readFileSync(__dirname+'/trois.js','utf8'),pi=/window\.__pil=\(\)=>\{[\s\S]*?vm-c\.v\)\)\};/.exec(src)[0];await p.evaluate(s=>{window.__HZ=30;__EV(s+';0')},pi);
await p.evaluate(()=>__EV(`(()=>{let c=P.cash;window.__ar=[];Object.defineProperty(P,'cash',{configurable:true,enumerable:true,get(){return c},set(v){if(v!==c)__ar.push([v-c,P.deliveries||0,(new Error().stack.split('\\n').slice(2,6).map(q=>(/at (\\S+)/.exec(q)||[])[1]).join('<'))]);c=v}});return 1})()`));
await step(+(e.DUREE||45),30,pil);log(e.T,await p.evaluate(()=>JSON.stringify(__ar.map(q=>q.join(' ')))))};
