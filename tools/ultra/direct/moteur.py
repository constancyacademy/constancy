# moteur.py source(three@0.128.0/build/three.js) sortie : moteur de dessin de la page d'essai. Le même three.js r128, avec en plus :
#  1. propriétés gardées sur l'objet lui-même au lieu d'une table (mêmes valeurs, accès direct)
#  2. une liste plate déjà triée par l'Ultra est lue sans repasser par l'arbre (scene.__uuPlat)
#  3. dans la liste de dessin, les objets immobiles voisins de même matière partent ensemble (renderer.__uuLots, lots.js)
# Sans __uuPlat ni __uuLots, le chemin est celui d'origine, ligne pour ligne. Licence MIT de three.js gardée en tête.
import sys
s = open(sys.argv[1]).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
def dans(debut, a, b):
    global s
    i = s.index(debut); j = s.index(a, i); s = s[:j] + b + s[j + len(a):]
# 1. propriétés
rep("""		let properties = new WeakMap();

		function get(object) {
			let map = properties.get(object);

			if (map === undefined) {
				map = {};
				properties.set(object, map);
			}

			return map;
		}

		function remove(object) {
			properties.delete(object);
		}

		function update(object, key, value) {
			properties.get(object)[key] = value;
		}

		function dispose() {
			properties = new WeakMap();
		}
""", """		let cle = Symbol('p');

		function get(object) {
			let map = object[cle];

			if (map === undefined) {
				map = {};
				Object.defineProperty(object, cle, { value: map, writable: true, configurable: true });
			}

			return map;
		}

		function remove(object) {
			if (object[cle] !== undefined) object[cle] = undefined;
		}

		function update(object, key, value) {
			object[cle][key] = value;
		}

		function dispose() {
			cle = Symbol('p');
		}
""")
# 2 et 3
dans("		this.render = function (scene, camera) {", "projectObject(scene, camera, 0, _this.sortObjects);", "if (scene.__uuPlat === true) projectPlat(scene, camera);else projectObject(scene, camera, 0, _this.sortObjects);")
rep("		function renderObjects(renderList, scene, camera) {\n", """		/* liste plate de l'Ultra : mêmes contrôles que projectObject, sans descendre dans l'arbre. uuVu : le champ de vision vient d'être vérifié avec la même sphère */
		function projectPlat(scene, camera) {
			const L = scene.children, pm = _projScreenMatrix.elements, vu = scene.__uuVu, nF = _this.__uuLots ? _this.__uuLots.nF : 0;
			for (let i = 0, l = L.length; i < l; i++) {
				const o = L[i];
				if (o.visible === false) continue;
				if (o.isMesh !== true || o.children.length !== 0 || o.isImmediateRenderObject === true) { projectObject(o, camera, 0, _this.sortObjects); continue; }
				if (!o.layers.test(camera.layers)) continue;
				if (o.isSkinnedMesh && o.skeleton.frame !== info.render.frame) { o.skeleton.update(); o.skeleton.frame = info.render.frame; }
				if (o.frustumCulled && !(vu !== null && vu(o)) && !_frustum.intersectsObject(o)) continue;
				const e = o.matrixWorld.elements, x = e[12], y = e[13], zz = e[14], w = 1 / (pm[3] * x + pm[7] * y + pm[11] * zz + pm[15]), z = (pm[2] * x + pm[6] * y + pm[10] * zz + pm[14]) * w;
				const g0 = o.geometry, geometry = !uuA.v && nF > 0 && g0.__uuGF === nF && o.isInstancedMesh !== true && g0.isInstancedBufferGeometry !== true ? g0 : objects.update(o), material = o.material; if (geometry === g0) g0.__uuGF = nF; /* déjà vérifiée cette image */
				if (Array.isArray(material)) {
					const groups = geometry.groups;
					for (let k = 0; k < groups.length; k++) { const group = groups[k], gm = material[group.materialIndex]; if (gm && gm.visible) currentRenderList.push(o, geometry, gm, 0, z, group); }
				} else if (material.visible) currentRenderList.push(o, geometry, material, 0, z, null);
			}
		}

		const _lotS = [], _lotC = [], _lotX = { page: null }; let _lotA = new Int32Array(4096), _lotB = new Int32Array(4096), _md;
		/* un lot : plusieurs morceaux de la même grande géométrie, une matière, un seul envoi, dans l'ordre de la liste */
		function renderLot(camera, scene, material, page, rs) {
			const n = _lotS.length, o = page.mesh, geometry = o.geometry; o.receiveShadow = rs;
			o.modelViewMatrix.multiplyMatrices(camera.matrixWorldInverse, o.matrixWorld); o.normalMatrix.getNormalMatrix(o.modelViewMatrix);
			const program = setProgram(camera, scene, material, o); state.setMaterial(material, false); objects.update(o); bindingStates.setup(o, material, program, geometry, geometry.index);
			if (_lotA.length < n) { _lotA = new Int32Array(n * 2); _lotB = new Int32Array(n * 2); }
			let m = 0, t = 0; for (let i = 0; i < n; i++) { const a = _lotS[i], c = _lotC[i]; t += c; if (m > 0 && _lotA[m - 1] + _lotB[m - 1] * 4 === a * 4) _lotB[m - 1] += c;else { _lotA[m] = a * 4; _lotB[m++] = c; } }
			if (_md === undefined) _md = extensions.get('WEBGL_multi_draw');
			if (m === 1) _gl.drawElements(4, _lotB[0], 5125, _lotA[0]);else if (_md) _md.multiDrawElementsWEBGL(4, _lotB, 0, 5125, _lotA, 0, m);else for (let i = 0; i < m; i++) _gl.drawElements(4, _lotB[i], 5125, _lotA[i]);
			info.update(t, 4, 1); _lotS.length = _lotC.length = 0;
		}

		/* exemplaires : le même objet répété (roues floues, troncs, tiges de parapluie) part en un seul envoi. Le programme est celui de la matière, mot pour mot, sauf que la place de chaque exemplaire (modelMatrix, modelViewMatrix, normalMatrix, calculées comme avant) est lue dans un tableau au lieu d'être un réglage. __uuA.i = true : un dessin par objet */
		const _insL = [], _insO = new Mesh(); let _insN = 0; _insO.matrixAutoUpdate = false; _insO.frustumCulled = false; _insO.__uuIns = true; _this.__uuTw = [];
		function seul(o, g, m, group) { return group === null && o.isMesh === true && o.isInstancedMesh !== true && o.isSkinnedMesh !== true && o.onBeforeRender === Object3D.prototype.onBeforeRender && o.onAfterRender === Object3D.prototype.onAfterRender && g.isInstancedBufferGeometry !== true && m.wireframe !== true && m.morphTargets !== true && m.skinning !== true && m.isRawShaderMaterial !== true; }
		function suiteIns(L, i, l, T) { const q = L[i], g = q.geometry, m = q.material, o = q.object; if (L[i + 1].geometry !== g || L[i + 2].geometry !== g || !seul(o, g, m, q.group)) return 0; const sg = o.matrixWorld.determinant() < 0; let n = 1; for (let k = i + 1; k < l; k++) { const r = L[k]; if (r.geometry !== g || (r.material !== m && !T.jum(m, r.material)) || r.object.receiveShadow !== o.receiveShadow || r.object.matrixWorld.determinant() < 0 !== sg || !seul(r.object, g, r.material, r.group)) break; n++; } return n; }
		const INS_A = '#define uuRG(A_, B_, C_) mat4(vec4(A_.x, B_.x, C_.x, 0.0), vec4(A_.y, B_.y, C_.y, 0.0), vec4(A_.z, B_.z, C_.z, 0.0), vec4(A_.w, B_.w, C_.w, 1.0))\\nattribute vec4 uuI0; attribute vec4 uuI1; attribute vec4 uuI2; attribute vec4 uuI3; attribute vec4 uuI4; attribute vec4 uuI5; attribute vec3 uuI6; attribute vec3 uuI7; attribute vec3 uuI8;\\n#define modelMatrix uuRG(uuI0, uuI1, uuI2)\\n#define modelViewMatrix uuRG(uuI3, uuI4, uuI5)\\n#define normalMatrix mat3(uuI6, uuI7, uuI8)';
		function jumeau(pr) { /* programme jumeau : préparé en tâche de fond par la carte, utilisé seulement une fois prêt */
			let j = pr.uuJ; if (j !== undefined) return j; pr.uuJ = j = { pret: false, mort: false, id: programIdCount++, program: null, u: null, a: null };
			let v = _gl.getShaderSource(pr.vertexShader) || ''; const f = _gl.getShaderSource(pr.fragmentShader) || '', na = Object.keys(pr.getAttributes()).length, t = ['uniform mat4 modelMatrix;', 'uniform mat4 modelViewMatrix;', 'uniform mat3 normalMatrix;'];
			if (na > 7 || t.some(x => v.split(x).length !== 2) || /\\b(modelMatrix|modelViewMatrix|normalMatrix)\\b/.test(f.indexOf('#define OBJECTSPACE_NORMALMAP') < 0 ? f.replace(/uniform mat3 normalMatrix;/g, '').replace(/normal = normalize\\( normalMatrix \\* normal \\);/g, '') : f)) { j.mort = true; return j; }
			v = v.replace(t[0], INS_A).replace(t[1], '').replace(t[2], ''); const mk = (ty, src) => { const s = _gl.createShader(ty); _gl.shaderSource(s, src); _gl.compileShader(s); return s; }, p = _gl.createProgram(), a = mk(35633, v), b = mk(35632, f); _gl.attachShader(p, a); _gl.attachShader(p, b); _gl.linkProgram(p); _gl.deleteShader(a); _gl.deleteShader(b); j.program = p; j.t = _gl.getExtension('KHR_parallel_shader_compile');
			j.getUniforms = () => j.u || (j.u = new WebGLUniforms(_gl, p)); j.getAttributes = () => j.a || (j.a = fetchAttributeLocations(_gl, p)); return j;
		}
		function jumPret(pr) { if (pr === undefined) return false; const j = jumeau(pr); if (j.pret) return true; if (j.mort) return false; if (j.t && !_gl.getProgramParameter(j.program, 37297)) return false; if (!_gl.getProgramParameter(j.program, 35714)) { j.mort = true; _this.__uuJE = _gl.getProgramInfoLog(j.program); return false; } j.pret = true; _this.__uuTw.push(j); return true; }
		_this.__uuJum = m => { const q = properties.get(m).currentProgram; if (q !== undefined) jumPret(q); };
		function renderIns(camera, scene, m, g) {
			if (m.version !== properties.get(m).__version || !jumPret(properties.get(m).currentProgram)) return false;
			const n = _insL.length, V = camera.matrixWorldInverse; let P = g.__uuIg;
			if (P === undefined) { Object.defineProperty(g, '__uuIg', { value: P = { a: [], k: 0 } }); g.addEventListener('dispose', () => { for (const x of P.a) x.dispose(); P.a.length = 0; }); }
			P.k = (P.k + 1) % 4; let x = P.a[P.k], bon = x !== undefined && x.index === g.index && x.__uuB.count >= n; if (bon) for (const k in g.attributes) if (x.attributes[k] !== g.attributes[k]) { bon = false; break; }
			if (!bon) { if (P.a.length <= P.k) P.k = P.a.length; x = new InstancedBufferGeometry(); x.index = g.index; for (const k in g.attributes) x.attributes[k] = g.attributes[k]; let c = 8; while (c < n) c *= 2; const B = x.__uuB = new InstancedInterleavedBuffer(new Float32Array(c * 33), 33, 1); B.setUsage(DynamicDrawUsage); for (let k = 0; k < 9; k++) x.attributes['uuI' + k] = new InterleavedBufferAttribute(B, k < 6 ? 4 : 3, k < 6 ? k * 4 : 24 + (k - 6) * 3); P.a[P.k] = x; }
			const B = x.__uuB, A = B.array; for (let i = 0, k = 0; i < n; i++, k += 33) {
				const o = _insL[i], w = o.matrixWorld.elements, v = o.modelViewMatrix.multiplyMatrices(V, o.matrixWorld).elements, N = o.normalMatrix.getNormalMatrix(o.modelViewMatrix).elements;
				for (let r = 0; r < 3; r++) { A[k + r * 4] = w[r]; A[k + r * 4 + 1] = w[4 + r]; A[k + r * 4 + 2] = w[8 + r]; A[k + r * 4 + 3] = w[12 + r]; A[k + 12 + r * 4] = v[r]; A[k + 13 + r * 4] = v[4 + r]; A[k + 14 + r * 4] = v[8 + r]; A[k + 15 + r * 4] = v[12 + r]; }
				for (let r = 0; r < 9; r++) A[k + 24 + r] = N[r];
			}
			B.updateRange.count = n * 33; B.needsUpdate = true; x.instanceCount = n; const o = _insO; o.geometry = x; o.material = m; o.matrixWorld = _insL[0].matrixWorld; o.receiveShadow = _insL[0].receiveShadow; objects.update(o); _this.renderBufferDirect(camera, scene, x, m, o, null); return true;
		}

		function renderObjectsLots(renderList, scene, camera, T) {
			const ov = scene.isScene === true ? scene.overrideMaterial : null, l = renderList.length; let i = 0;
			if (!uuA.v && !uuA.t) while (i < l) {
				const m = ov === null ? renderList[i].material : ov; let j = i + 1;
				if (ov === null) { if (m.transparent === true) break; while (j < l && (renderList[j].material === m || T.jum(m, renderList[j].material))) j++; } else j = l;
				if (j === i + 1) { const q = renderList[i]; renderObject(q.object, scene, camera, q.geometry, m, q.group); i = j; continue; }
				for (let k = i; k < j; k++) { const q = renderList[k]; q.lot = T.ent(q.object, q.geometry, m, q.group, ov); }
				for (let k = i; k < j; k++) {
					const q = renderList[k], e = q.lot; if (e === null || e === _lotX) continue;
					const page = e.page, rs = q.object.receiveShadow;
					for (let h = k; h < j; h++) { const r = renderList[h], f = r.lot; if (f !== null && f.page === page && (ov !== null || r.object.receiveShadow === rs)) { _lotS.push(f.a); _lotC.push(f.n); r.lot = _lotX; } }
					if (_lotS.length === 1) { _lotS.length = _lotC.length = 0; q.lot = null; } else renderLot(camera, scene, m, page, rs);
				}
				if (!uuA.i && j - i > 2) {
					_insN++; let nb = 0; for (let k = i; k < j; k++) { const q = renderList[k], g = q.geometry; if (q.lot !== null || !seul(q.object, g, m, q.group)) continue; if (g.__uuSt !== _insN) { g.__uuSt = _insN; g.__uuCn = 0; } if (++g.__uuCn === 3) nb++; }
					if (nb > 0) for (let k = i; k < j; k++) {
						const q = renderList[k], g = q.geometry; if (q.lot !== null || g.__uuSt !== _insN || g.__uuCn < 3 || !seul(q.object, g, m, q.group)) continue;
						const rs = q.object.receiveShadow, sg = q.object.matrixWorld.determinant() < 0; _insL.length = 0;
						for (let h = k; h < j; h++) { const r = renderList[h]; if (r.lot === null && r.geometry === g && (ov !== null || r.object.receiveShadow === rs) && r.object.matrixWorld.determinant() < 0 === sg && seul(r.object, g, m, r.group)) { _insL.push(r.object); r.lot = _lotX; } }
						if (_insL.length < 3 || !renderIns(camera, scene, m, g)) { for (let h = k; h < j; h++) { const r = renderList[h]; if (r.lot === _lotX && r.geometry === g && _insL.indexOf(r.object) >= 0) r.lot = null; } g.__uuCn = 0; }
					}
				}
				for (let k = i; k < j; k++) { const q = renderList[k]; if (q.lot === null) renderObject(q.object, scene, camera, q.geometry, ov === null ? q.material : ov, q.group); else q.lot = null; }
				i = j;
			}
			for (; i < l; i++) {
				if (!uuA.v && !uuA.i && ov === null && i + 2 < l) { const q = renderList[i], n = suiteIns(renderList, i, l, T); if (n > 2) { _insL.length = 0; for (let k = 0; k < n; k++) _insL.push(renderList[i + k].object); if (renderIns(camera, scene, q.material, q.geometry)) { i += n - 1; continue; } } }
				const it = renderList[i], o = it.object, m = ov === null ? it.material : ov; let j = i + 1;
				if (j < l && (ov !== null || renderList[j].material === m || !uuA.v && T.jum(m, renderList[j].material))) {
					const e = T.ent(o, it.geometry, m, it.group, ov);
					if (e !== null) {
						let e2, k = j; for (; k < l; k++) { const q = renderList[k]; if (ov === null && q.material !== m && (uuA.v || !T.jum(m, q.material)) || ov === null && q.object.receiveShadow !== o.receiveShadow) break; e2 = T.ent(q.object, q.geometry, m, q.group, ov); if (e2 === null || e2.page !== e.page) break; if (k === j) { _lotS.push(e.a); _lotC.push(e.n); } _lotS.push(e2.a); _lotC.push(e2.n); }
						if (k > j) { renderLot(camera, scene, m, e.page, o.receiveShadow); i = k - 1; continue; }
					}
				}
				renderObject(o, scene, camera, it.geometry, m, it.group);
			}
		}

		function renderObjects(renderList, scene, camera) {
			if (scene.__uuPlat === true && _this.__uuLots && _this.__uuLots.on && !camera.isArrayCamera) { renderObjectsLots(renderList, scene, camera, _this.__uuLots); return; }
""")
rep("		this.capabilities = capabilities;" if s.count("		this.capabilities = capabilities;") == 1 else "			_this.capabilities = capabilities;", ("		this" if s.count("		this.capabilities = capabilities;") == 1 else "			_this") + ".capabilities = capabilities;\n			_this.__uuA = uuA; _this.__uuAttr = attributes;")

# 3 bis. tri par programme (three.js r128 le prévoit, mais lit un champ qui n'existe plus : rien n'était trié par programme), et réunion des morceaux d'une même matière opaque même s'ils ne se suivent pas. Profondeur seule : tout ce qui peut être réuni l'est, l'ordre n'y change rien. __uuA.v ou __uuA.t : ancien ordre
rep("program: materialProperties.program || defaultProgram,", "program: uuA.v || uuA.t ? defaultProgram : materialProperties.currentProgram || defaultProgram,")
rep("renderItem.program = materialProperties.program || defaultProgram;", "renderItem.program = uuA.v || uuA.t ? defaultProgram : materialProperties.currentProgram || defaultProgram;")
# 3 ter. programme jumeau des exemplaires, dans setProgram
rep("			let refreshProgram = false;\n			let refreshMaterial = false;", "			let listeU = null; if (object.__uuIns === true) { program = jumeau(program); let q = materialProperties.uuTL; if (q === undefined || q.p !== program || q.u !== materialProperties.uniforms) q = materialProperties.uuTL = { p: program, u: materialProperties.uniforms, l: WebGLUniforms.seqWithValue(program.getUniforms().seq, materialProperties.uniforms) }; listeU = q.l; }\n			let refreshProgram = false;\n			let refreshMaterial = false;")
rep("WebGLUniforms.upload(_gl, materialProperties.uniformsList, m_uniforms, textures);", "WebGLUniforms.upload(_gl, listeU || materialProperties.uniformsList, m_uniforms, textures);", 2)
# 3 quater. les trois matrices d'un objet changent presque toujours : envoyées sans la comparaison ni la copie. Passe de profondeur seule : pas de matrice des normales, elle n'y sert pas
rep("			p_uniforms.setValue(_gl, 'modelViewMatrix', object.modelViewMatrix);\n			p_uniforms.setValue(_gl, 'normalMatrix', object.normalMatrix);\n			p_uniforms.setValue(_gl, 'modelMatrix', object.matrixWorld);", """			if (uuA.v) { p_uniforms.setValue(_gl, 'modelViewMatrix', object.modelViewMatrix);
			p_uniforms.setValue(_gl, 'normalMatrix', object.normalMatrix);
			p_uniforms.setValue(_gl, 'modelMatrix', object.matrixWorld); } else if (object.__uuIns !== true) {
				let q = p_uniforms.uuQ; if (q === undefined) { const M = p_uniforms.map; q = p_uniforms.uuQ = [M.modelViewMatrix || null, M.normalMatrix || null, M.modelMatrix || null]; }
				if (q[0] !== null) { _m16.set(object.modelViewMatrix.elements); _gl.uniformMatrix4fv(q[0].addr, false, _m16); q[0].cache[0] = NaN; }
				if (q[1] !== null) { _m9.set(object.normalMatrix.elements); _gl.uniformMatrix3fv(q[1].addr, false, _m9); q[1].cache[0] = NaN; }
				if (q[2] !== null) { _m16.set(object.matrixWorld.elements); _gl.uniformMatrix4fv(q[2].addr, false, _m16); q[2].cache[0] = NaN; }
			}""")
rep("		function setProgram(camera, scene, material, object) {", "		const _m16 = new Float32Array(16), _m9 = new Float32Array(9);\n\n		function setProgram(camera, scene, material, object) {")
rep("			object.normalMatrix.getNormalMatrix(object.modelViewMatrix);\n\n			if (object.isImmediateRenderObject)", "			if (uuA.v || scene.overrideMaterial === null || scene.__uuPlat !== true) object.normalMatrix.getNormalMatrix(object.modelViewMatrix);\n\n			if (object.isImmediateRenderObject)")
# 3 quinquies. petits modèles : leurs points restent lisibles même après que le jeu a libéré sa copie, sinon lots.js devait les relire sur la carte graphique, et chaque lecture la fait attendre
rep("			attribute.onUploadCallback();\n			let type = gl.FLOAT;", "			if (attribute.count <= 6000) Object.defineProperty(attribute, '__uuArr', { value: array, writable: true, configurable: true });\n			attribute.onUploadCallback();\n			let type = gl.FLOAT;")
# 4. appels répétés retirés : mêmes états envoyés à la carte, sans les renvoyer quand ils y sont déjà
#    a. image déjà en place dans son emplacement : rien à faire (4 000 changements d'emplacement par image avant)
rep("		function unbindTexture() {\n			const boundTexture", """		function bindAt(slot, webglType, webglTexture) {
			const b = currentBoundTextures[slot];
			if (!uuA.v && b !== undefined && b.type === webglType && b.texture === webglTexture && webglTexture !== undefined) return;
			activeTexture(slot); bindTexture(webglType, webglTexture);
		}

		function unbindTexture() {
			const boundTexture""")
rep("			bindTexture: bindTexture,", "			bindTexture: bindTexture,\n			bindAt: bindAt,")
rep("			state.activeTexture(_gl.TEXTURE0 + slot);\n			state.bindTexture(_gl.TEXTURE_2D, textureProperties.__webglTexture);\n		}\n\n		function setTexture2DArray", "			state.bindAt(33984 + slot, 3553, textureProperties.__webglTexture);\n		}\n\n		function setTexture2DArray")
rep("				uploadCubeTexture(textureProperties, texture, slot);\n				return;\n			}\n\n			state.activeTexture(_gl.TEXTURE0 + slot);\n			state.bindTexture(_gl.TEXTURE_CUBE_MAP, textureProperties.__webglTexture);", "				uploadCubeTexture(textureProperties, texture, slot);\n				return;\n			}\n\n			state.bindAt(33984 + slot, 34067, textureProperties.__webglTexture);")
s = s.replace("textures.setTexture2D(texture, 0);", "textures.setTexture2D(texture, 0); state.activeTexture(33984);").replace("textures.setTexture2D(dstTexture, 0);", "textures.setTexture2D(dstTexture, 0); state.activeTexture(33984);")
#    b. séries : les liaisons d'une série sont gardées par série, au lieu d'être refaites à chaque dessin
rep("				const state = getBindingState(geometry, program, material);\n", """				let state, im = null, ic = null;
				if (!uuA.v && object.isInstancedMesh === true && material.wireframe !== true && (im = attributes.get(object.instanceMatrix)) !== undefined) {
					ic = object.instanceColor ? attributes.get(object.instanceColor) : null; const p0 = attributes.get(geometry.attributes.position), L = im.bs || (im.bs = []);
					for (let i = 0; i < L.length; i++) { const q = L[i]; if (q.pid === program.id && q.gid === geometry.id && q.p0 === p0 && q.ic === ic) { state = q; break; } }
					if (state === undefined) { state = createBindingState(createVertexArrayObject()); state.pid = program.id; state.gid = geometry.id; state.p0 = p0; state.ic = ic; L.push(state); } else im.ok = true;
				} else { im = null; state = getBindingState(geometry, program, material); }
""")
rep("				updateBuffers = needsUpdate(geometry, index);\n				if (updateBuffers) saveCache(geometry, index);", "				updateBuffers = needsUpdate(geometry, index);\n				if (updateBuffers) saveCache(geometry, index);\n				if (im) { if (updateBuffers) { setupVertexAttributes(object, material, program, geometry); if (index !== null) { attributes.update(index, gl.ELEMENT_ARRAY_BUFFER); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, attributes.get(index).buffer); } } else if (index !== null) attributes.update(index, gl.ELEMENT_ARRAY_BUFFER); return; }")
#    c. tableaux de réglages : comparés avant l'envoi, comme three.js le fait déjà pour les réglages simples
def tab(nom):
    global s
    i = s.index("	function " + nom + "(gl, v"); j = s.index("\n	}", i); b = s[i:j]; print(b) if "-v" in sys.argv else None
    return i, j, b
for nom in ["setValueV1fArray", "setValueV2fArray", "setValueV3fArray", "setValueV4fArray", "setValueM2Array", "setValueM3Array", "setValueM4Array"]:
    i, j, b = tab(nom); L = b.split("\n"); k = [n for n, x in enumerate(L) if "gl.uniform" in x]; assert len(k) == 1, b
    arg = L[k[0]].split(",")[-1].strip().rstrip(";").rstrip(")"); L.insert(k[0], "		if (deja(this, " + arg + ")) return;"); s = s[:i] + "\n".join(L) + s[j:]
i, j, b = tab("setValueT1Array"); L = b.split("\n"); k = [n for n, x in enumerate(L) if "gl.uniform1iv" in x]; assert len(k) == 1; L[k[0]] = "		if (!deja(this, units)) " + L[k[0]].strip(); s = s[:i] + "\n".join(L) + s[j:]
rep("	function setValueV1fArray(gl, v", "	const uuA = { v: false }; /* renderer.__uuA.v = true : tout est renvoyé, comme avant */\n\n	function deja(u, d) { const c = u.uuC; if (!uuA.v && c !== undefined && c.length === d.length) { let k = 0; const n = d.length; while (k < n && c[k] === d[k]) k++; if (k === n) return true; for (; k < n; k++) c[k] = d[k]; return false; } u.uuC = d instanceof Int32Array ? Int32Array.from(d) : Float32Array.from(d); return false; }\n\n	function setValueV1fArray(gl, v")
#    d. os des personnages : l'image des os est remplie sur place au lieu d'être recréée
rep("		function uploadTexture(textureProperties, texture, slot) {\n", """		function uploadTexture(textureProperties, texture, slot) {
			if (!uuA.v && texture.isDataTexture && texture.type === FloatType && texture.mipmaps.length === 0 && texture.format === RGBAFormat && !texture.generateMipmaps && texture.flipY === false && texture.premultiplyAlpha === false && texture.unpackAlignment === 1 && textureProperties.uuT === texture.image.width * 65536 + texture.image.height && textureProperties.__webglInit) {
				state.activeTexture(33984 + slot); state.bindTexture(3553, textureProperties.__webglTexture);
				_gl.pixelStorei(37440, false); _gl.pixelStorei(37441, false); _gl.pixelStorei(3317, 1); _gl.pixelStorei(37443, 0);
				_gl.texSubImage2D(3553, 0, 0, 0, texture.image.width, texture.image.height, 6408, 5126, texture.image.data);
				textureProperties.__version = texture.version; if (texture.onUpdate) texture.onUpdate(texture); return;
			}
			if (texture.isDataTexture) textureProperties.uuT = texture.image.width * 65536 + texture.image.height;
""")
open(sys.argv[2], "w").write(s)
