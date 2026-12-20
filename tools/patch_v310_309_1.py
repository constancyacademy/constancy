# V310.309.1 · refus du Testeur (20.12 17h21, iMac) : 60 i/s pas tenu (moyenne 47, ville 35), carte dézoomée pas blanche, neige mauve la nuit
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# 1 · CARTE BLANCHE : la photo de la carte se blanchit selon la date (et plus selon le fondu en cours), elle est refaite si la neige change, blanc bleuté la nuit
rep('function satSnow(g, px) {', 'function snowOn() { try { const d = xmasDay(); return !!SNOW.ok && d >= 20 && d <= 37; } catch (e) { return false; } } /* V310.309.1 */\nfunction satSnow(g, px) {')
rep('g.putImageData(im, 0, 0); } catch (e) {} }', 'g.putImageData(im, 0, 0); window.__satSnow = (window.__satSnow || 0) + 1; } catch (e) { window.__satSnowErr = String(e && e.message || e); try { stat("carte-neige-erreur"); } catch (e2) {} } }')
rep('g.drawImage(im, 0, 0, px, px); if (SNOW.k > 0.5) satSnow(g, px);', 'g.drawImage(im, 0, 0, px, px); if (snowOn()) satSnow(g, px);')
rep('function satNight(g, x0, z0, w, px) { g.globalCompositeOperation = "multiply"; g.fillStyle = TOUCH_DEV() ? "rgb(118,96,168)" : "rgb(80,86,155)";',
    'function satNight(g, x0, z0, w, px) { g.globalCompositeOperation = "multiply"; g.fillStyle = snowOn() ? "rgb(175,190,235)" /* V310.309.1 : neige blanc bleuté la nuit */ : TOUCH_DEV() ? "rgb(118,96,168)" : "rgb(80,86,155)";')
# photo prise en direct (ordinateur) : la neige est posée à fond pendant la photo
rep('renderer.setRenderTarget(rt); renderer.setClearColor(nightK > 0.5 ? 0x0b2238 : 0x1f7fa6, 1); renderer.clear(); try { cullInst(null); } catch (e) {} renderer.render(scene, cam);',
    'renderer.setRenderTarget(rt); renderer.setClearColor(nightK > 0.5 ? 0x0b2238 : 0x1f7fa6, 1); renderer.clear(); try { cullInst(null); } catch (e) {} const snu = SNOW.u.value; if (snowOn()) SNOW.u.value = 1; renderer.render(scene, cam); SNOW.u.value = snu;')
# la vue d'ensemble est refaite si la neige change, et dès que les photos satellite sont arrivées (avant : restait la photo en direct, incomplète)
rep('if (far && !M3.ov) m3OvBuild(); if (!M3.ov) return;',
    'if (M3.ov && far && (M3.ovSn !== snowOn() || (!M3.ovImg && SATIMG[satKey(-2200, -3600, 5200)] && SATIMG[satKey(-2200, -3600, 5200)].complete && SATIMG[satKey(-2200, -3600, 5200)].naturalWidth))) { M3.ovSn = snowOn(); M3.ovImg = 1; try { SATIMG.miss = 0; const c = satShot(-2200, -3600, 5200, TOUCH_DEV() ? 1536 : 2048); satEdgeFade(c); M3.ovTex.image = c; M3.ovTex.needsUpdate = true; M3.ovNk = nightK; } catch (e) {} } /* V310.309.1 */ if (far && !M3.ov) { m3OvBuild(); M3.ovSn = snowOn(); M3.ovImg = !!(SATIMG[satKey(-2200, -3600, 5200)] && SATIMG[satKey(-2200, -3600, 5200)].naturalWidth); } if (!M3.ov) return;')
# 3 · neige de nuit : plus blanche et bleutée, moins mauve sous les néons
rep('SNOW.c.value.setRGB(0.92 - 0.3 * nk, 0.94 - 0.27 * nk, 0.97 - 0.17 * nk);', 'SNOW.c.value.setRGB(0.92 - 0.42 * nk, 0.94 - 0.14 * nk, 0.97 - 0.3 * nk); SNOW.e.value.setRGB(0.1 * nk, 0.12 * nk, 0.17 * nk); /* V310.309.1 : moins mauve sous les néons */')
# 2 · 60 i/s SUR GRAND ÉCRAN D'ORDINATEUR : la définition peut descendre jusqu'à environ 1,8 million de pixels (0,6 au plus bas), au lieu de rester à 1,0 sur un écran de 4 Mpx
rep('return fine ? Math.min(1, PR_MAX(), Math.max(0.75, Math.sqrt(2.6e6 / Math.max(1, innerWidth * innerHeight)))) :',
    'return fine ? Math.min(1, PR_MAX(), Math.max(0.6, Math.sqrt(1.8e6 / Math.max(1, innerWidth * innerHeight)))) /* V310.309.1 */ :')
# mesure : temps de calcul par image (processeur) affiché avec ?fps=1, pour savoir si l'ordinateur bloque sur le calcul ou sur la carte graphique
rep('function loop(now) {\n  requestAnimationFrame(loop); loop.beat = performance.now();',
    'function loop(now) {\n  requestAnimationFrame(loop); loop.beat = performance.now(); if (FPSC.on) { const b0 = loop.beat; queueMicrotask(() => { loop.cpu = (loop.cpu || 0) * 0.9 + (performance.now() - b0) * 0.1; }); }')
rep('${PF.cap ? " · plafond " + PF.cap.toFixed(2) : ""}`;', '${PF.cap ? " · plafond " + PF.cap.toFixed(2) : ""}\\ncalcul ${(loop.cpu || 0).toFixed(1)} ms · vue ${(G.viewK || 1).toFixed(2)}${SUNSH && SUNSH.on && !SUNSH.cut ? " · ombres" : ""}`;')

# blanc franc sur la photo de la carte (avant : 72 % de blanc, l'île restait vert pâle)
rep('const l = (r * 0.3 + gg * 0.59 + b * 0.11) / 255, w = 0.72, v = 168 + l * 86;', 'const l = (r * 0.3 + gg * 0.59 + b * 0.11) / 255, w = 0.92, v = 202 + l * 52; /* V310.309.1 */')

rep('M3.ov.material.color.setRGB(1 - 0.74 * nk, 1 - 0.7 * nk, 1 - 0.52 * nk);', 'if (snowOn()) M3.ov.material.color.setRGB(1 - 0.25 * nk, 1 - 0.2 * nk, 1 - 0.08 * nk); else M3.ov.material.color.setRGB(1 - 0.74 * nk, 1 - 0.7 * nk, 1 - 0.52 * nk); /* V310.309.1 : île blanc bleuté la nuit */')

# neige de nuit : un peu de lumière propre (clair de lune) et une teinte qui compense le rose des néons, pour un blanc bleuté
rep('sh.fragmentShader = "uniform float uSnow;\\nuniform vec3 uSnowC;\\nvarying float vSnowUp;\\n" + f.replace("#include <alphamap_fragment>", "#include <alphamap_fragment>\\nif (uSnow > 0.0) diffuseColor.rgb = mix(diffuseColor.rgb, uSnowC, uSnow * (smoothstep(0.35, 0.8, vSnowUp) * 0.9 + 0.06));");',
    'sh.uniforms.uSnowE = SNOW.e; sh.fragmentShader = "uniform float uSnow;\\nuniform vec3 uSnowC;\\nuniform vec3 uSnowE;\\nvarying float vSnowUp;\\nfloat snM = 0.0;\\n" + f.replace("#include <alphamap_fragment>", "#include <alphamap_fragment>\\nif (uSnow > 0.0) { snM = uSnow * (smoothstep(0.35, 0.8, vSnowUp) * 0.9 + 0.06); diffuseColor.rgb = mix(diffuseColor.rgb, uSnowC, snM); }").replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\\ntotalEmissiveRadiance += uSnowE * snM;");')
rep('c: { value: new THREE.Color(0.92, 0.94, 0.97) }, k: 0,', 'c: { value: new THREE.Color(0.92, 0.94, 0.97) }, e: { value: new THREE.Color(0, 0, 0) }, k: 0,')
rep('const GAME_V = "310.309";', 'const GAME_V = "310.309.1";')
open(p, "w", encoding="utf-8").write(s)
print("ok")
