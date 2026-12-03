// Go Topic reel: «O'zbekcha eshitiladi, ma'nosi boshqa» — 바보 / 오빠 / 아파 / 차. MOTION.md bo'yicha.
// Kanalda bo'lmagan mavzu; hook — kursor «Bobo» deb yozadi, koreys suhbatdosh «바보?!» deb javob beradi.
// Vaqtlar ElevenLabs (Yusufxon) so'z vaqtlaridan, ovoz 0.1 s kechikib qo'yiladi.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, continueRender, delayRender, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, Cursor, FloatingJamo, GRAD, Glass, KR, Mask, ON, UB, io } from './Ism';

export const SOXTA_DURATION = 774; // 25.8 s
const D = 3;
const T = (s: number) => Math.round(s * 30) + D;
const win = (f: number, a: number, b: number) => f >= a && f < b;

const Aurora: React.FC<{ f: number }> = ({ f }) => {
  const t = f / 30;
  const a = 28 + Math.sin(t * 0.42) * 20, b = 24 + Math.cos(t * 0.33) * 12;
  const c = 72 + Math.cos(t * 0.36) * 18, d = 76 + Math.sin(t * 0.3) * 10;
  const sweep = ((t * 0.2) % 1.4) * 100 - 20;
  return (
    <AbsoluteFill style={{ background: C.bg, overflow: 'hidden' }}>
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${a}% ${b}%, rgba(123,92,240,.6), transparent 48%)` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${c}% ${d}%, rgba(224,71,158,.42), transparent 46%)` }} />
      <AbsoluteFill style={{ background: `linear-gradient(115deg, transparent ${sweep - 12}%, rgba(255,143,208,.10) ${sweep}%, rgba(180,156,255,.10) ${sweep + 6}%, transparent ${sweep + 16}%)` }} />
    </AbsoluteFill>
  );
};

// ---------- 1) ilmoq: chat ----------
const MSG = 'Bobo, salom! 👋';
const Hook: React.FC<{ f: number }> = ({ f }) => {
  const { fps } = useVideoConfig();
  const leave = io(f, T(3.1), T(3.1) + 8, 0, 1);
  const typed = Math.min(MSG.length, Math.floor(f / 1.2));
  const sendF = 16;
  const press = f >= sendF && f < sendF + 6 ? Math.sin(((f - sendF) / 6) * Math.PI) : 0;
  const mine = spring({ frame: f - sendF - 2, fps, config: { damping: 200, stiffness: 160 } });
  const dots = f > sendF + 8 && f < 30;
  const reply = spring({ frame: f - 30, fps, config: { damping: 200, stiffness: 150 } });
  const title = io(f, T(0.75), T(0.75) + 10, 0, 1);
  const cx = io(f, 0, sendF - 1, 960, 870), cy = io(f, 0, sendF - 1, 1700, 1500);
  return (
    <AbsoluteFill style={{ opacity: 1 - leave, transform: `scale(${1 + f * 0.0012 + leave * 0.25})` }}>
      {/* sarlavha */}
      <div style={{ position: 'absolute', top: 230, width: '100%', textAlign: 'center' }}>
        <Mask p={io(f, 2, 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 92, color: C.text, letterSpacing: -3 }}>Koreyada</div>
        </Mask>
        <Mask p={title}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 132, letterSpacing: -4, lineHeight: 1.1, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>«bobo» demang!</div>
        </Mask>
      </div>
      {/* chat */}
      <div style={{ position: 'absolute', left: 80, right: 80, top: 700, height: 760, ...Glass, borderRadius: 48, transform: `perspective(1600px) rotateX(${io(f, 0, 14, 20, 6)}deg)` }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 20, padding: '28px 36px', borderBottom: '2px solid rgba(255,255,255,.08)' }}>
          <div style={{ width: 72, height: 72, borderRadius: 36, background: GRAD, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: KR, fontWeight: 900, fontSize: 34, color: '#fff' }}>민</div>
          <div>
            <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 36, color: C.text }}>Min-jun</div>
            <div style={{ fontFamily: ON, fontWeight: 500, fontSize: 26, color: C.vio }}>Seul · onlayn</div>
          </div>
        </div>
        {/* mening xabarim */}
        <div style={{
          position: 'absolute', right: 36, top: 170, padding: '24px 34px', borderRadius: '36px 36px 10px 36px', background: GRAD,
          fontFamily: ON, fontWeight: 700, fontSize: 46, color: '#fff', opacity: mine, transform: `translateY(${(1 - mine) * 40}px) scale(${0.8 + mine * 0.2})`, transformOrigin: 'right bottom',
        }}>{MSG}</div>
        {dots && (
          <div style={{ position: 'absolute', left: 36, top: 330, padding: '22px 30px', borderRadius: 30, background: 'rgba(238,240,255,.1)', display: 'flex', gap: 12 }}>
            {[0, 1, 2].map((i) => <span key={i} style={{ width: 16, height: 16, borderRadius: 8, background: C.text, opacity: 0.35 + 0.65 * Math.abs(Math.sin((f + i * 4) / 5)) }} />)}
          </div>
        )}
        {/* koreys javobi */}
        <div style={{
          position: 'absolute', left: 36, top: 320, padding: '26px 38px', borderRadius: '36px 36px 36px 10px', background: 'rgba(238,240,255,.12)',
          border: '2px solid rgba(255,143,208,.6)', fontFamily: KR, fontWeight: 900, fontSize: 92, color: C.text, opacity: reply,
          transform: `scale(${0.6 + reply * 0.4})`, transformOrigin: 'left top', boxShadow: `0 0 ${50 * reply}px rgba(255,143,208,.35)`,
        }}>바보?! 😳</div>
        {/* yozish maydoni */}
        <div style={{ position: 'absolute', left: 28, right: 28, bottom: 28, height: 112, borderRadius: 56, background: 'rgba(11,13,36,.55)', border: '2px solid rgba(255,255,255,.1)', display: 'flex', alignItems: 'center', padding: '0 20px 0 36px' }}>
          <span style={{ flex: 1, fontFamily: ON, fontWeight: 700, fontSize: 40, color: f < sendF ? C.text : 'rgba(238,240,255,.4)' }}>
            {f < sendF ? MSG.slice(0, typed) : 'Xabar…'}
          </span>
          <div style={{ width: 80, height: 80, borderRadius: 40, background: GRAD, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${1 - press * 0.05})` }}>
            <svg width="38" height="38" viewBox="0 0 24 24"><path d="M3 11l18-8-8 18-2-7z" fill="#fff" /></svg>
          </div>
        </div>
      </div>
      <Cursor x={cx} y={cy} press={press} o={1 - io(f, sendF + 6, sendF + 12, 0, 1)} />
    </AbsoluteFill>
  );
};

// ---------- 2) «O'zbekcha eshitiladi — ma'nosi boshqa» + halqa ----------
const WORDS = ['바보', '오빠', '아파', '차'];
const Intro: React.FC<{ f: number }> = ({ f }) => {
  const a = T(3.2);
  const leave = io(f, T(7.5), T(7.5) + 8, 0, 1);
  const ring = io(f, a, a + 18, 0, 1);
  return (
    <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', opacity: 1 - leave, transform: `scale(${1 + (f - a) * 0.001 + leave * 0.3})` }}>
      {WORDS.map((w, i) => {
        const ang = (i / 4) * Math.PI * 2 + f * 0.02 + 0.6;
        const yy = 960 + Math.sin(ang) * 560 * ring;
        const clear = Math.min(1, Math.abs(yy - 960) / 300);
        return (
          <div key={w} style={{
            position: 'absolute', left: 540 + Math.cos(ang) * 360 * ring, top: yy, transform: 'translate(-50%,-50%)',
            fontFamily: KR, fontWeight: 900, fontSize: 120, color: i % 2 ? C.pink : C.vio, opacity: ring * clear, whiteSpace: 'nowrap',
          }}>{w}</div>
        );
      })}
      <div style={{ textAlign: 'center' }}>
        <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 210, lineHeight: 1, color: C.text, transform: `scale(${io(f, a, a + 10, 0.4, 1)})`, opacity: io(f, a, a + 6, 0, 1) }}>4</div>
        <Mask p={io(f, T(4.08), T(4.08) + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 72, color: C.text, letterSpacing: -2 }}>o‘zbekcha</div>
        </Mask>
        <Mask p={io(f, T(4.56), T(4.56) + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 72, color: C.text, letterSpacing: -2 }}>eshitiladi</div>
        </Mask>
        <Mask p={io(f, T(5.68), T(5.68) + 10, 0, 1)} style={{ marginTop: 18 }}>
          <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 58, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>ma’nosi — boshqa</div>
        </Mask>
      </div>
    </AbsoluteFill>
  );
};

// ---------- 3) so'zlar ----------
type W = { from: number; to: number; k: string; r: string; fake?: string; fakeAt?: number; real: string; realAt: number; real2?: string; real2At?: number; note?: string; noteAt?: number };
const LIST: W[] = [
  { from: 7.55, to: 10.65, k: '바보', r: 'babo', fake: 'bobo', fakeAt: 8.45, real: 'ahmoq', realAt: 9.48 },
  { from: 10.65, to: 14.75, k: '오빠', r: 'oppa', fake: 'opa', fakeAt: 11.6, real: 'aka', realAt: 12.52, note: 'qiz yigitga aytadi', noteAt: 13.17 },
  { from: 14.75, to: 16.95, k: '아파', r: 'apa', real: 'og‘riyapti 🤕', realAt: 15.6 },
  { from: 16.95, to: 19.6, k: '차', r: 'cha', real: 'choy 🍵', realAt: 17.68, real2: 'mashina 🚗', real2At: 19.0 },
];

const Dots: React.FC<{ f: number }> = ({ f }) => {
  const active = LIST.findIndex((w) => f >= T(w.from) && f < T(w.to));
  const o = io(f, T(7.55), T(7.55) + 8, 0, 1) * (1 - io(f, T(19.6), T(19.6) + 6, 0, 1));
  return (
    <div style={{ position: 'absolute', top: 160, width: '100%', display: 'flex', justifyContent: 'center', gap: 18, opacity: o }}>
      {LIST.map((w, i) => (
        <div key={i} style={{
          ...Glass, borderRadius: 34, padding: '12px 26px', fontFamily: KR, fontWeight: 900, fontSize: 36,
          color: i === active ? C.text : 'rgba(238,240,255,.45)',
          background: i === active ? 'linear-gradient(120deg, rgba(123,92,240,.6), rgba(224,71,158,.5))' : Glass.background,
        }}>{w.k}</div>
      ))}
    </div>
  );
};

const Word: React.FC<{ f: number; w: W }> = ({ f, w }) => {
  const { fps } = useVideoConfig();
  const a = T(w.from), z = T(w.to);
  const leave = io(f, z - 3, z + 6, 0, 1);
  const big = spring({ frame: f - a, fps, config: { damping: 200, stiffness: 140 } });
  const fake = w.fakeAt ? io(f, T(w.fakeAt), T(w.fakeAt) + 8, 0, 1) : 0;
  const strike = w.fakeAt ? io(f, T(w.fakeAt) + 10, T(w.fakeAt) + 18, 0, 1) : 0;
  const real = spring({ frame: f - T(w.realAt), fps, config: { damping: 200, stiffness: 150 } });
  const real2 = w.real2At ? spring({ frame: f - T(w.real2At), fps, config: { damping: 200, stiffness: 150 } }) : 0;
  const note = w.noteAt ? io(f, T(w.noteAt), T(w.noteAt) + 10, 0, 1) : 0;
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave, transform: `scale(${1 + (f - a) * 0.0008}) translateX(${-leave * 140}px)` }}>
      <div style={{
        marginTop: 470, fontFamily: KR, fontWeight: 900, fontSize: 330, lineHeight: 1, color: C.text,
        transform: `perspective(1200px) rotateX(${(1 - big) * 50}deg) scale(${0.6 + big * 0.4})`, opacity: big,
        textShadow: '0 30px 90px rgba(123,92,240,.55)',
      }}>{w.k}</div>
      <div style={{ ...Glass, marginTop: 26, borderRadius: 40, padding: '14px 44px', fontFamily: UB, fontWeight: 800, fontSize: 56, color: C.vio, opacity: io(f, a + 4, a + 12, 0, 1) }}>{w.r}</div>
      {w.fake && (
        <div style={{ position: 'relative', marginTop: 60, opacity: fake * (1 - real * 0.45), transform: `translateY(${(1 - fake) * 30}px)` }}>
          <span style={{ fontFamily: UB, fontWeight: 900, fontSize: 96, color: C.text, letterSpacing: -2 }}>{w.fake}</span>
          <div style={{ position: 'absolute', left: -14, top: '52%', height: 12, borderRadius: 6, width: `calc(${strike * 100}% + 28px)`, background: C.pink2, transform: 'rotate(-4deg)' }} />
          <span style={{ position: 'absolute', left: '100%', marginLeft: 24, top: 18, fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.pink, opacity: strike, whiteSpace: 'nowrap' }}>emas</span>
        </div>
      )}
      <div style={{
        marginTop: w.fake ? 30 : 90, display: 'flex', alignItems: 'center', gap: 26, opacity: real,
        transform: `translateY(${(1 - real) * 50}px) scale(${0.85 + real * 0.15})`,
      }}>
        <span style={{ fontFamily: UB, fontWeight: 900, fontSize: 74, color: C.text }}>=</span>
        <span style={{ fontFamily: UB, fontWeight: 900, fontSize: w.real.split(' ')[0].length > 8 ? 92 : 112, letterSpacing: -3, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent', whiteSpace: 'nowrap' }}>{w.real.split(' ')[0]}</span>
        {w.real.includes(' ') && <span style={{ fontSize: 90 }}>{w.real.split(' ').slice(1).join(' ')}</span>}
      </div>
      {w.real2 && (
        <div style={{ marginTop: 20, display: 'flex', alignItems: 'center', gap: 22, opacity: real2, transform: `translateY(${(1 - real2) * 50}px)` }}>
          <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 56, color: C.vio }}>va</span>
          <span style={{ fontFamily: UB, fontWeight: 900, fontSize: 96, letterSpacing: -3, color: C.text, whiteSpace: 'nowrap' }}>{w.real2}</span>
        </div>
      )}
      {w.note && (
        <div style={{ ...Glass, marginTop: 40, borderRadius: 40, padding: '18px 40px', fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.text, opacity: note, transform: `translateY(${(1 - note) * 30}px)` }}>👧 → 👦 {w.note}</div>
      )}
    </AbsoluteFill>
  );
};

// ---------- 4) izoh chaqirig'i ----------
const COMMENT = '나 — men 😄';
const Comment: React.FC<{ f: number }> = ({ f }) => {
  const a = T(19.6);
  const leave = io(f, T(22.3), T(22.3) + 8, 0, 1);
  const typed = Math.max(0, Math.min(COMMENT.length, Math.floor((f - T(20.5)) / 2)));
  const sendF = T(21.6);
  const press = f >= sendF && f < sendF + 6 ? Math.sin(((f - sendF) / 6) * Math.PI) : 0;
  const sent = io(f, sendF + 3, sendF + 12, 0, 1);
  const cx = io(f, T(21.0), T(21.55), 700, 902), cy = io(f, T(21.0), T(21.55), 1500, 1110);
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave, transform: `scale(${1 + (f - a) * 0.0009}) translateY(${-leave * 60}px)` }}>
      <div style={{ marginTop: 470, textAlign: 'center' }}>
        <Mask p={io(f, a, a + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 96, color: C.text, letterSpacing: -3, lineHeight: 1.05 }}>Yana qaysi</div>
        </Mask>
        <Mask p={io(f, a + 4, a + 14, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 96, letterSpacing: -3, lineHeight: 1.15, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>so‘zni bilasiz?</div>
        </Mask>
      </div>
      <div style={{
        ...Glass, position: 'absolute', top: 1040, left: 80, right: 80, height: 140, borderRadius: 70, display: 'flex', alignItems: 'center',
        padding: '0 30px 0 46px', opacity: io(f, T(20.2), T(20.2) + 8, 0, 1), transform: `translateY(${(1 - io(f, T(20.2), T(20.2) + 10, 0, 1)) * 60}px)`,
      }}>
        <span style={{ flex: 1, fontFamily: typed ? KR : ON, fontWeight: 700, fontSize: 46, color: typed ? C.text : 'rgba(238,240,255,.45)', whiteSpace: 'nowrap' }}>
          {typed ? COMMENT.slice(0, typed) : 'Izoh qoldiring…'}
        </span>
        <div style={{ width: 96, height: 96, borderRadius: 48, background: GRAD, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${1 - press * 0.05})` }}>
          <svg width="44" height="44" viewBox="0 0 24 24"><path d="M3 11l18-8-8 18-2-7z" fill="#fff" /></svg>
        </div>
      </div>
      <div style={{ ...Glass, position: 'absolute', top: 1260, left: 80, borderRadius: 36, padding: '26px 40px', display: 'flex', gap: 22, alignItems: 'center', opacity: sent, transform: `translateY(${(1 - sent) * 40}px)` }}>
        <div style={{ width: 70, height: 70, borderRadius: 35, background: GRAD }} />
        <div>
          <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 30, color: C.vio }}>siz · hozir</div>
          <div style={{ fontFamily: KR, fontWeight: 700, fontSize: 42, color: C.text }}>{COMMENT}</div>
        </div>
      </div>
      <Cursor x={cx} y={cy} press={press} o={io(f, T(20.9), T(20.9) + 6, 0, 1)} />
    </AbsoluteFill>
  );
};

// ---------- 5) yakun ----------
const OUTRO = T(22.3);
const Outro: React.FC<{ f: number }> = ({ f }) => {
  const { fps } = useVideoConfig();
  const logo = spring({ frame: f - OUTRO, fps, config: { damping: 200, stiffness: 140 } });
  return (
    <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', transform: `scale(${1 + Math.max(0, f - OUTRO) * 0.0007})` }}>
      <div style={{ width: 300, height: 300, borderRadius: 80, overflow: 'hidden', opacity: logo, transform: `scale(${0.4 + logo * 0.6}) rotate(${(1 - logo) * -25}deg)`, boxShadow: '0 40px 120px rgba(123,92,240,.55)' }}>
        <Img src={staticFile('icon.svg')} style={{ width: 300, height: 300 }} />
      </div>
      <Mask p={io(f, OUTRO + 3, OUTRO + 13, 0, 1)} style={{ marginTop: 70 }}>
        <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 130, color: C.text, letterSpacing: -3 }}>Go Topic</div>
      </Mask>
      <Mask p={io(f, T(23.4), T(23.4) + 10, 0, 1)} style={{ marginTop: 18 }}>
        <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 58, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>Koreys tili — o‘yin kabi</div>
      </Mask>
      <div style={{ ...Glass, marginTop: 90, borderRadius: 60, padding: '26px 50px', opacity: io(f, T(24.1), T(24.1) + 10, 0, 1) }}>
        <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.text }}>Bepul — havola profilda</span>
      </div>
    </AbsoluteFill>
  );
};

export const Soxta: React.FC = () => {
  const f = useCurrentFrame();
  const [h] = useState(() => delayRender('shriftlar'));
  useEffect(() => {
    const kr = '바보오빠아파차나민?!ㅁㅇㅅㄹㅎㄱ';
    Promise.all([
      document.fonts.load('900 100px "Noto Sans KR"', kr),
      document.fonts.load('700 40px "Noto Sans KR"', kr),
      document.fonts.load('900 100px Unbounded', "Koreyada «bobo» demang! 4 o‘zbekcha eshitiladi ahmoq aka og‘riyapti choy mashina = Yana qaysi so‘zni bilasiz? Go Topic"),
      document.fonts.load('800 100px Unbounded', 'babo oppa apa cha'),
      document.fonts.load('700 40px Onest', "Min-jun Bobo, salom! ma’nosi boshqa emas va"),
      document.fonts.load('500 40px Onest', 'Seul onlayn'),
    ]).then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Aurora f={f} />
      <FloatingJamo f={f} dim={f >= OUTRO ? 0.4 : 0.8} />
      {f < T(3.1) + 9 && <Hook f={f} />}
      {win(f, T(3.2), T(7.5) + 9) && <Intro f={f} />}
      <Dots f={f} />
      {LIST.map((w, i) => win(f, T(w.from), T(w.to) + 7) && <Word key={i} f={f} w={w} />)}
      {win(f, T(19.6), T(22.3) + 9) && <Comment f={f} />}
      {f >= OUTRO && <Outro f={f} />}
    </AbsoluteFill>
  );
};
