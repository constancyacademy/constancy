# V310.174 · « feux d'artifice en tache blanche » vus sur téléphone (expert jeu 3/12 10h30, réserve 1) : les étincelles sont des points additifs dont la taille
# était plafonnée à 60 pixels quelle que soit la définition de l'écran · sur téléphone (image rendue en petite définition), 150 étincelles de 60 px se superposent
# et saturent en une tache blanche. Maintenant : taille des points proportionnelle à la hauteur de l'image (référence 1 000 px), plafond 60 px sur ordinateur et
# 24 px sur téléphone, éclat 1,6 → 1,15 sur téléphone · rien ne change sur ordinateur en 1080p
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('''FW.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexColors: true,
    vertexShader: "attribute float psize; varying vec3 vC; void main(){ vC = color; vec4 mv = modelViewMatrix * vec4(position, 1.0); gl_PointSize = clamp(psize * (900.0 / -mv.z), 1.5, 60.0); gl_Position = projectionMatrix * mv; }",
    fragmentShader: "varying vec3 vC; void main(){ float d = length(gl_PointCoord - 0.5); float a = smoothstep(0.5, 0.0, d); gl_FragColor = vec4(vC * a * 1.6, 1.0); }" });''',
    '''FW.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexColors: true, uniforms: { uK: { value: 1 }, uMax: { value: 60 }, uI: { value: 1.6 } }, /* V310.174 : taille selon la définition de l'image, plafond et éclat plus bas sur téléphone (plus de tache blanche) */
    vertexShader: "attribute float psize; uniform float uK; uniform float uMax; varying vec3 vC; void main(){ vC = color; vec4 mv = modelViewMatrix * vec4(position, 1.0); gl_PointSize = clamp(psize * uK * (900.0 / -mv.z), 1.5, uMax); gl_Position = projectionMatrix * mv; }",
    fragmentShader: "uniform float uI; varying vec3 vC; void main(){ float d = length(gl_PointCoord - 0.5); float a = smoothstep(0.5, 0.0, d); gl_FragColor = vec4(vC * a * uI, 1.0); }" });''')
rep('''function updateFireworks(dt) {
  if (!FW.pts) return;''', '''function updateFireworks(dt) {
  if (!FW.pts) return; try { const H = renderer.domElement.height || 1000, k = clamp(H / 1000, 0.3, 1.3), tel = TOUCH_DEV(); FW.mat.uniforms.uK.value = k; FW.mat.uniforms.uMax.value = (tel ? 24 : 60) * Math.min(1, k * 1.25); FW.mat.uniforms.uI.value = tel ? 1.15 : 1.6; } catch (e) {} /* V310.174 */''')
open(p, "w", encoding="utf-8").write(s); print("OK feux d'artifice", p)
