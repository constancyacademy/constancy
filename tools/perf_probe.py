#!/usr/bin/env python3
"""Sonde de chargement (tests seulement, jamais livrée) : mesure dans le vrai Chrome de l'iMac, dans l'outil QA de CrazyGames.
Au loadingStop (SDK CrazyGames enveloppé), le jeu poste à window.top {cstPerf:…} : repères (dcl, load, vidéo, paliers de la barre,
fin du gros script), longues images (long-animation-frame avec scripts attribués), ressources (octets, plus lentes), GPU.
Usage : python3 tools/perf_probe.py index.html [tag]"""
import sys
p = sys.argv[1]; tag = sys.argv[2] if len(sys.argv) > 2 else "x"
s = open(p, encoding="utf-8").read()
PROBE = r"""<script>(function(){try{var P=window.__CP={tag:"%TAG%",m:{},lo:[],n:0,st:[]};P.mark=function(k){if(P.m[k]==null)P.m[k]=Math.round(performance.now())};
try{new PerformanceObserver(function(l){l.getEntries().forEach(function(e){if(P.lo.length<600)P.lo.push(e)})}).observe({type:"long-animation-frame",buffered:true});P.loaf=1}catch(e){try{new PerformanceObserver(function(l){l.getEntries().forEach(function(e){if(P.lo.length<600)P.lo.push(e)})}).observe({type:"longtask",buffered:true})}catch(e){}}
document.addEventListener("DOMContentLoaded",function(){P.mark("dcl")});addEventListener("load",function(){P.mark("load")});
P.send=function(k){try{var t=performance.now(),lo=P.lo.filter(function(e){return e.startTime<t}).map(function(e){var sc=(e.scripts||[]).slice().sort(function(a,b){return b.duration-a.duration}).slice(0,3).map(function(s){return[Math.round(s.duration),String(s.invoker||"").slice(0,50),String(s.sourceFunctionName||"").slice(0,40),s.sourceCharPosition,String(s.sourceURL||"").split("/").pop().slice(0,30),Math.round(s.forcedStyleAndLayoutDuration||0)]});return[Math.round(e.startTime),Math.round(e.duration),Math.round(e.blockingDuration||0),e.renderStart?Math.round(e.renderStart-e.startTime):-1,sc]});
var rs=performance.getEntriesByType("resource"),rb=0,rl=0,nr=0;rs.forEach(function(r){if(r.responseEnd<t){rb+=r.transferSize||0;nr++;if(r.responseEnd>rl)rl=r.responseEnd}});var big=rs.filter(function(r){return r.responseEnd<t}).sort(function(a,b){return(b.responseEnd-b.startTime)-(a.responseEnd-a.startTime)}).slice(0,15).map(function(r){return[r.name.split("?")[0].split("/").slice(-2).join("/").slice(0,48),Math.round(r.startTime),Math.round(r.responseEnd),r.transferSize,r.encodedBodySize]});
var gi="";try{var c=document.createElement("canvas").getContext("webgl"),x=c.getExtension("WEBGL_debug_renderer_info");gi=c.getParameter(x.UNMASKED_RENDERER_WEBGL)}catch(e){}
var nav=performance.getEntriesByType("navigation")[0]||{};window.top.postMessage({cstPerf:{tag:P.tag,k:k,v:String(window.GAME_V||""),t:Math.round(t),m:P.m,loaf:P.loaf||0,lo:lo,rb:rb,nr:nr,rl:Math.round(rl),big:big,gpu:gi,nav:[Math.round(nav.responseEnd||0),Math.round(nav.domInteractive||0)],w:innerWidth,h:innerHeight,dpr:devicePixelRatio,pl:(function(){var W=window,o=Date.now()-performance.now();return{wt:Math.round(W.__plWarmT||0),wd:W.__plWarmD||0,wn:W.__plWarmN||0,sm:W.__plSmooth||0,pt:W.__plPlayT?Math.round(W.__plPlayT-o):0,pct:W.__plPct}})(),st:P.st}},"*")}catch(e){}};
var iv=setInterval(function(){try{P.n++;var g=window.CrazyGames&&CrazyGames.SDK&&CrazyGames.SDK.game;if(g&&!g.__cp){var o=g.loadingStop;g.loadingStop=function(){P.mark("ls");P.send("ls");return o.apply(this,arguments)};var o2=g.gameplayStart;g.gameplayStart=function(){if(!P.m.gs){P.mark("gs");P.send("gs");setTimeout(function(){P.send("gs+3")},3000)}return o2.apply(this,arguments)};g.__cp=1}
var v=document.querySelector("video");if(v&&!v.__cp){v.__cp=1;P.mark("vid");v.addEventListener("playing",function(){P.mark("vplay")});v.addEventListener("loadeddata",function(){P.mark("vdata")})}
var b=document.querySelector("#plLoad b");if(b){var pc=parseFloat(b.textContent);if(pc>=20)P.mark("b20");if(pc>=50)P.mark("b50");if(pc>=80)P.mark("b80");if(pc>=95)P.mark("b95");if(pc>=99.9)P.mark("b100")}
var S=window.__stats;if(S&&S.length>(P.sn||0)){for(var q=P.sn||0;q<S.length&&P.st.length<160;q++)P.st.push([Math.round(performance.now()),String(S[q]).slice(0,40)]);P.sn=S.length}if(window.__plWarmT)P.mark("warm0");if(window.__plWarmD)P.mark("warm1");if(window.__plSmooth)P.mark("smooth");if(window.__plWarmF!=null){var wf=window.__plWarmF;if(wf>=.5)P.mark("w50")}if(P.m.gs&&performance.now()-P.m.gs>5000)clearInterval(iv)}catch(e){}},25)}catch(e){}})();</script>
""".replace("%TAG%", tag)
END = "/*__CP_END__*/"
assert s.startswith("<!doctype html>\n<html")
i = s.index("<script>")
s = s[:i] + PROBE + s[i:]
# fin du gros script principal (le dernier <script> avant </body>) : repère « se »
import re
best = max(((m.end(), s.index("</script>", m.end())) for m in re.finditer(r"<script>", s)), key=lambda ab: ab[1] - ab[0])
s = s[:best[1]] + ";try{window.__CP&&__CP.mark('se')}catch(e){}" + s[best[1]:]
s = s[:best[0]] + "try{window.__CP&&__CP.mark('ms')}catch(e){};" + s[best[0]:]
open(p, "w", encoding="utf-8").write(s)
print("sonde posée", tag)
