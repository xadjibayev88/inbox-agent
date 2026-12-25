// Kadr quvuri: tez harakatda haqiqiy motion blur (ko'p kadr yig'indisi), sokin kadrda bitta toza chizish (MSAA) → fokus xiraligi → bloom → rang.
import * as THREE from 'three';
export { THREE };
export const W = 1080, H = 1920;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t, seg = (t, a, b) => clamp((t - a) / (b - a));
export const ss = (x) => x * x * (3 - 2 * x), eo = (x) => 1 - Math.pow(1 - x, 3), eo5 = (x) => 1 - Math.pow(1 - x, 5), ei = (x) => x * x * x;
export const eio = (x) => (x < 0.5 ? 16 * x ** 5 : 1 - Math.pow(-2 * x + 2, 5) / 2), eio3 = (x) => (x < 0.5 ? 4 * x ** 3 : 1 - Math.pow(-2 * x + 2, 3) / 2);
/** Kritik so'ndirilgan prujina 0 → 1, oshib ketmaydi (MOTION.md: sakrovchi easing yo'q). */
export const pr = (x, w = 9) => (x <= 0 ? 0 : 1 - (1 + w * x) * Math.exp(-w * x));
export const rng = (s) => () => { s |= 0; s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
export const SHOVQIN = `float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}`;
const TEP = 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}', N = (v = null) => ({ value: v });
const kv = (fragmentShader, uniforms, extra = {}) => new THREE.ShaderMaterial({ vertexShader: TEP, fragmentShader, uniforms, depthTest: false, depthWrite: false, toneMapped: false, ...extra });

export class Kadr {
  constructor({ fps = 30, qopqoq = 0.55, bloom = 0.3, chegara = 1.1, eks = 1, vinyet = 0.2, don = 0.02, toy = 1.04, fokus = 0.0, namuna = 4 } = {}) {
    Object.assign(this, { fps, qopqoq, chegara });
    this.r = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' }); const r = this.r;
    r.setPixelRatio(1); r.setSize(W, H); r.toneMapping = THREE.NoToneMapping; r.outputColorSpace = THREE.LinearSRGBColorSpace; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; document.body.prepend(r.domElement);
    const rt = (w, h, o = {}) => new THREE.WebGLRenderTarget(Math.round(w), Math.round(h), { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, ...o });
    const dt = new THREE.DepthTexture(W, H); dt.type = THREE.UnsignedIntType;
    this.sahna = rt(W, H, { depthBuffer: true, samples: namuna, depthTexture: dt }); this.TEZ = 0.6; const dt2 = new THREE.DepthTexture(W * 0.6, H * 0.6); dt2.type = THREE.UnsignedIntType; this.tez = rt(W * 0.6, H * 0.6, { depthBuffer: true, depthTexture: dt2 }); this.dt = [dt, dt2]; this.acc = rt(W, H); this.xira = [2, 4, 8].map((k) => rt(W / k, H / k)); this.mip = [2, 4, 8, 16, 32].map((k) => rt(W / k, H / k)); this.up = [2, 4, 8, 16].map((k) => rt(W / k, H / k));
    this.oc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.q.frustumCulled = false; this.qs = new THREE.Scene(); this.qs.add(this.q);
    this.mAdd = kv('varying vec2 v;uniform sampler2D a;uniform float k;void main(){gl_FragColor=vec4(min(texture2D(a,v).rgb,vec3(30.))*k,1.);}', { a: N(), k: N(1) }, { blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, transparent: true });
    this.mDown = kv('varying vec2 v;uniform sampler2D a;uniform vec2 p;uniform float c;void main(){vec3 s=texture2D(a,v).rgb*4.;s+=texture2D(a,v+p).rgb;s+=texture2D(a,v-p).rgb;s+=texture2D(a,v+vec2(p.x,-p.y)).rgb;s+=texture2D(a,v+vec2(-p.x,p.y)).rgb;s/=8.;if(c>0.){float l=max(s.r,max(s.g,s.b));s*=smoothstep(c*.8,c*1.7,l);}gl_FragColor=vec4(s,1.);}', { a: N(), p: N(new THREE.Vector2()), c: N(0) });
    this.mUp = kv('varying vec2 v;uniform sampler2D a,b;uniform vec2 p;void main(){vec3 s=texture2D(a,v+vec2(p.x*2.,0.)).rgb+texture2D(a,v-vec2(p.x*2.,0.)).rgb+texture2D(a,v+vec2(0.,p.y*2.)).rgb+texture2D(a,v-vec2(0.,p.y*2.)).rgb;s+=2.*(texture2D(a,v+p).rgb+texture2D(a,v-p).rgb+texture2D(a,v+vec2(p.x,-p.y)).rgb+texture2D(a,v+vec2(-p.x,p.y)).rgb);gl_FragColor=vec4(texture2D(b,v).rgb+s/12.*.9,1.);}', { a: N(), b: N(), p: N(new THREE.Vector2()) });
    this.mFin = kv(`varying vec2 v;uniform sampler2D a,b,x1,x2,x3,dp;uniform float bl,ex,vi,dn,ty,s,fk,fz,yn,uz,pr;
      float h(vec2 p){p=fract(p*vec2(443.897,441.423));p+=dot(p,p.yx+19.19);return fract((p.x+p.y)*p.x);}
      vec3 neytral(vec3 c){const float S=.76,D=.15;float x=min(c.r,min(c.g,c.b));float o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p<S)return c;float d=1.-S;float n=1.-d*d/(p+d-S);c*=n/p;float g=1.-1./(D*(p-n)+1.);return mix(c,vec3(n),g);}
      void main(){vec3 c=texture2D(a,v).rgb;
        if(fk>0.){float z=texture2D(dp,v).r;float l=yn*uz/(uz-z*(uz-yn));float k=clamp((abs(l-fz)-2.2)/l*fk,0.,1.);
          vec3 q1=texture2D(x1,v).rgb,q2=texture2D(x2,v).rgb,q3=texture2D(x3,v).rgb;c=k<.33?mix(c,q1,k*3.):k<.66?mix(q1,q2,(k-.33)*3.):mix(q2,q3,(k-.66)*3.);}
        vec2 d=v-.5;c+=texture2D(b,v).rgb*bl;c*=ex*(1.-vi*smoothstep(.12,.95,dot(d*vec2(1.1,1.),d*vec2(1.1,1.))*2.6));float l=dot(c,vec3(.2126,.7152,.0722));c=max(mix(vec3(l),c,ty),0.);c=neytral(c);
        c=mix(c*12.92,1.055*pow(max(c,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,c));c+=(h(v*vec2(1080.,1920.)+s)-.5)*dn+(h(v*vec2(1920.,1080.)-s)-.5)/255.;gl_FragColor=vec4(mix(c,vec3(1.),pr),1.);}`,
    { a: N(this.acc.texture), b: N(this.up[0].texture), x1: N(this.xira[0].texture), x2: N(this.xira[1].texture), x3: N(this.xira[2].texture), dp: N(dt), bl: N(bloom), ex: N(eks), vi: N(vinyet), dn: N(don), ty: N(toy), s: N(0), fk: N(fokus), fz: N(16), yn: N(0.1), uz: N(200), pr: N(0) });
    this.f = this.mFin.uniforms;
  }
  pass(m, t) { this.q.material = m; this.r.setRenderTarget(t); this.r.render(this.qs, this.oc); }
  /** chiz(t, target, jitter); tezlik — ekrandagi siljish (px/kadr taxminan): shunga qarab namunalar soni. */
  chiz(t, n, chiz) {
    // tez harakatda (5+ namuna) kichikroq o'lchamda, MSAA'siz: xiralik farqni yashiradi, kadr ~3 barobar tez chiziladi. Soya kadrda bir marta.
    const r = this.r, past = n >= 5, T = past ? this.tez : this.sahna, js = past ? 1 / this.TEZ : 1; this.f.dp.value = this.dt[past ? 1 : 0]; r.shadowMap.autoUpdate = false; r.setRenderTarget(this.acc); r.setClearColor(0, 1); r.clear();
    for (let i = 0; i < n; i++) {
      const j = n > 1 ? [(((i * 0.754877666 + 0.5) % 1) - 0.5) * js, (((i * 0.569840291 + 0.5) % 1) - 0.5) * js] : [0, 0];
      if (!i) r.shadowMap.needsUpdate = true; chiz(Math.max(0, t + (n > 1 ? ((i + 0.5) / n - 0.5) * this.qopqoq / this.fps : 0)), T, j);
      this.mAdd.uniforms.a.value = T.texture; this.mAdd.uniforms.k.value = 1 / n; r.autoClear = false; this.pass(this.mAdd, this.acc); r.autoClear = true;
    }
    const down = (src, m, c) => { this.mDown.uniforms.a.value = src.texture; this.mDown.uniforms.p.value.set(1 / src.width, 1 / src.height); this.mDown.uniforms.c.value = c; this.pass(this.mDown, m); };
    if (this.f.fk.value > 0) { let s = this.acc; for (const m of this.xira) { down(s, m, 0); s = m; } }
    let src = this.acc; this.mip.forEach((m, i) => { down(src, m, i ? 0 : this.chegara); src = m; });
    let hi = this.mip[4]; for (let i = 3; i >= 0; i--) { this.mUp.uniforms.a.value = hi.texture; this.mUp.uniforms.b.value = this.mip[i].texture; this.mUp.uniforms.p.value.set(1 / hi.width, 1 / hi.height); this.pass(this.mUp, this.up[i]); hi = this.up[i]; }
    this.f.s.value = (t * 7.13) % 1; this.pass(this.mFin, null);
  }
}
