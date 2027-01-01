// Sıkıştırılmış dokular (KTX2): ekran kartında sıkışık kalır, 2048'lik doku eski 1024'lükten az bellek tutar
import * as THREE from 'three';
import BASIS from './basis.js';
let mod = null, bic = null; const bekle = () => new Promise(r => setTimeout(r));
export function ktxHazirla(renderer, wasm) { const e = n => renderer.extensions.has(n); // [çözücü biçimi, three biçimi]: UASTC (normal) ve ETC1S (renk) için ayrı
  const astc = e('WEBGL_compressed_texture_astc'), bc7 = e('EXT_texture_compression_bptc'), etc = e('WEBGL_compressed_texture_etc'), s3 = e('WEBGL_compressed_texture_s3tc') && e('WEBGL_compressed_texture_s3tc_srgb');
  const A = [10, THREE.RGBA_ASTC_4x4_Format], B = [7, THREE.RGBA_BPTC_Format], C = [1, THREE.RGBA_ETC2_EAC_Format], D = [3, THREE.RGBA_S3TC_DXT5_Format], R = [13, THREE.RGBAFormat];
  const zor = new URLSearchParams(location.search).get('ktx'); if (zor) { const q = { astc: A, bc7: B, etc: C, s3: D, ham: R }[zor]; bic = { u: q, e: q }; } else bic = { u: astc ? A : bc7 ? B : s3 ? D : etc ? C : R, e: bc7 ? B : etc ? C : astc ? A : s3 ? D : R }; return mod = (async () => { const m = await BASIS({ wasmBinary: wasm instanceof Promise ? await wasm : wasm }); m.initializeBasis(); return m; })(); }
// atla: zayıf telefonda en büyük kademe yüklenmez
export async function ktxDoku(buf, srgb, { atla = 0, aniso = 4, nefes = false } = {}) { const m = await mod, f = new m.KTX2File(new Uint8Array(buf)); try {
  if (!f.isValid() || !f.startTranscoding()) throw Error('ktx2 açılamadı'); const [tf, bf] = bic[f.isUASTC() ? 'u' : 'e'], L = f.getLevels(), M = []; if (L < 6) atla = 0;
  for (let i = atla; i < L; i++) { const q = f.getImageLevelInfo(i, 0, 0), d = new Uint8Array(f.getImageTranscodedSizeInBytes(i, 0, 0, tf)); if (!f.transcodeImage(d, i, 0, 0, tf, 0, -1, -1)) throw Error('ktx2 kademe ' + i); M.push({ data: d, width: q.origWidth, height: q.origHeight }); if (nefes && i < atla + 2) await bekle(); }
  const t = bf === THREE.RGBAFormat ? new THREE.DataTexture(M[0].data, M[0].width, M[0].height, bf) : new THREE.CompressedTexture(M, M[0].width, M[0].height, bf); if (bf === THREE.RGBAFormat) t.mipmaps = M; t.generateMipmaps = false; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = aniso; t.onUpdate = () => { t.onUpdate = null; if (bf !== THREE.RGBAFormat) M.forEach(m => m.data = null); }; t.needsUpdate = true; return t;
 } finally { f.close(); f.delete(); } }
