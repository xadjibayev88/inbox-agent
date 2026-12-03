// Go Topic reel: «Ismingiz koreyscha qanday yoziladi?» — MOTION.md bo'yicha (ranglar, shriftlar, easing).
// Vaqtlar ElevenLabs (Yusufxon) ovozining so'z vaqtlaridan olingan (voice.words.json), ovoz 0.1 s kechikib qo'yiladi.
import React, { useEffect, useState } from 'react';
import {
  AbsoluteFill, Easing, Img, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig,
} from 'remotion';
import '@fontsource/noto-sans-kr/700.css';
import '@fontsource/noto-sans-kr/900.css';
import '@fontsource/unbounded/800.css';
import '@fontsource/unbounded/900.css';
import '@fontsource/onest/500.css';
import '@fontsource/onest/700.css';

export const DURATION = 576; // 19.2 s
const D = 3; // ovoz kechikishi (kadr)
const T = (s: number) => Math.round(s * 30) + D;

export const C = {
  bg: '#0B0D24', card: '#12153A', vio: '#B49CFF', vio2: '#7B5CF0', pink: '#FF8FD0', pink2: '#E0479E', text: '#EEF0FF',
};
export const KR = '"Noto Sans KR", sans-serif';
export const UB = 'Unbounded, sans-serif';
export const ON = 'Onest, sans-serif';
export const GRAD = `linear-gradient(120deg, ${C.vio} 0%, ${C.pink} 100%)`;

export const out = Easing.out(Easing.exp);
export const io = (f: number, a: number, b: number, x: number, y: number, e = out) =>
  interpolate(f, [a, b], [x, y], { easing: e, extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
const win = (f: number, a: number, b: number) => f >= a && f < b;

// ---------- umumiy elementlar ----------
export const Background: React.FC<{ f: number }> = ({ f }) => {
  const t = f / 30;
  const g1x = 30 + Math.sin(t * 0.35) * 18, g1y = 22 + Math.cos(t * 0.28) * 10;
  const g2x = 72 + Math.cos(t * 0.31) * 16, g2y = 78 + Math.sin(t * 0.25) * 9;
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${g1x}% ${g1y}%, rgba(123,92,240,.55), transparent 46%)` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${g2x}% ${g2y}%, rgba(224,71,158,.38), transparent 44%)` }} />
    </AbsoluteFill>
  );
};

const JAMO = [
  { ch: 'ㅇ', x: 120, y: 260, s: 150, sp: 0.6 }, { ch: 'ㅁ', x: 860, y: 380, s: 120, sp: 0.9 },
  { ch: 'ㅅ', x: 180, y: 1500, s: 130, sp: 0.75 }, { ch: 'ㄹ', x: 900, y: 1640, s: 110, sp: 0.5 },
  { ch: 'ㅎ', x: 760, y: 980, s: 90, sp: 1.1 }, { ch: 'ㄱ', x: 70, y: 920, s: 80, sp: 0.8 },
];
export const FloatingJamo: React.FC<{ f: number; dim?: number }> = ({ f, dim = 1 }) => (
  <AbsoluteFill>
    {JAMO.map((j, i) => (
      <span key={i} style={{
        position: 'absolute', left: j.x, top: j.y - f * j.sp, fontFamily: KR, fontWeight: 900, fontSize: j.s,
        color: 'transparent', WebkitTextStroke: `3px rgba(180,156,255,${0.22 * dim})`, transform: `rotate(${(i % 2 ? -1 : 1) * 12}deg)`,
      }}>{j.ch}</span>
    ))}
  </AbsoluteFill>
);

export const Cursor: React.FC<{ x: number; y: number; press?: number; o?: number }> = ({ x, y, press = 0, o = 1 }) => (
  <svg width="64" height="64" viewBox="0 0 24 24" style={{
    position: 'absolute', left: x, top: y, opacity: o, transform: `scale(${1 - press * 0.12})`, transformOrigin: '10% 10%',
    filter: 'drop-shadow(0 6px 14px rgba(0,0,0,.45))',
  }}>
    <path d="M4 2l15 8.5-6.6 1.6L9.6 19z" fill="#fff" stroke="#1A1640" strokeWidth="1.3" strokeLinejoin="round" />
  </svg>
);

export const Glass: React.CSSProperties = {
  background: 'rgba(18,21,58,.62)', border: '2px solid rgba(255,255,255,.16)', backdropFilter: 'blur(18px)',
  boxShadow: '0 30px 80px rgba(0,0,0,.35)',
};

// Niqob ortidan chiqadigan so'z
export const Mask: React.FC<{ p: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ p, children, style }) => (
  <div style={{ overflow: 'hidden', ...style }}>
    <div style={{ transform: `translateY(${(1 - p) * 110}%)` }}>{children}</div>
  </div>
);

// ---------- 1) ilmoq ----------
const Hook: React.FC<{ f: number }> = ({ f }) => {
  const p = io(f, 0, 7, 0.35, 1);
  const leave = io(f, T(0.82), T(0.82) + 8, 0, 1);
  const punch = io(f, 0, 14, 1.35, 1);
  return (
    <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', opacity: 1 - leave }}>
      <div style={{
        position: 'absolute', top: 330, fontFamily: KR, fontWeight: 900, fontSize: 450, lineHeight: 1,
        background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent', opacity: 0.9,
        transform: `scale(${punch * (1 + f * 0.002)}) translateY(${-leave * 120}px)`,
      }}>이름</div>
      <Mask p={p} style={{ marginTop: 520, transform: `translateY(${-leave * 90}px)` }}>
        <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 132, color: C.text, letterSpacing: -2 }}>TO‘XTANG!</div>
      </Mask>
      <div style={{ marginTop: 26, fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.vio, opacity: io(f, 6, 14, 0, 1) }}>
        이름 = ism
      </div>
    </AbsoluteFill>
  );
};

// ---------- 2) savol: faol nuqtali ro'yxat ----------
const QWORDS = [
  { w: 'Ismingiz', t: 0.88 }, { w: 'koreyscha', t: 1.4, key: true }, { w: 'qanday', t: 1.88 }, { w: 'yoziladi?', t: 2.2 },
];
const Question: React.FC<{ f: number }> = ({ f }) => {
  const start = T(0.82);
  const end = T(3.62);
  const leave = io(f, end - 6, end + 2, 0, 1);
  let active = 0;
  QWORDS.forEach((q, i) => { if (f >= T(q.t)) active = i; });
  const dotY = io(f, T(QWORDS[active].t) - 1, T(QWORDS[active].t) + 7, active === 0 ? 0 : (active - 1) * 170, active * 170);
  const push = 1 + (f - start) * 0.0009;
  return (
    <AbsoluteFill style={{ justifyContent: 'center', paddingLeft: 150, transform: `scale(${push}) translateY(${-leave * 260}px)`, opacity: 1 - leave }}>
      <div style={{ position: 'relative' }}>
        <div style={{
          position: 'absolute', left: -78, top: 52 + dotY, width: 34, height: 34, borderRadius: 20, background: GRAD,
          boxShadow: '0 0 40px rgba(255,143,208,.8)', opacity: io(f, T(0.88), T(0.88) + 5, 0, 1),
        }} />
        {QWORDS.map((q, i) => {
          const p = io(f, T(q.t) - 2, T(q.t) + 9, 0, 1);
          const on = i === active;
          return (
            <Mask key={q.w} p={p} style={{ height: 170 }}>
              <div style={{
                fontFamily: UB, fontWeight: 900, fontSize: 112, lineHeight: '150px', letterSpacing: -2,
                color: q.key ? 'transparent' : C.text, opacity: on ? 1 : 0.32,
                background: q.key ? GRAD : undefined, WebkitBackgroundClip: q.key ? 'text' : undefined,
              }}>{q.w}</div>
            </Mask>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------- 3) ismlar ----------
const NAMES = [
  { lat: 'Malika', a: 3.8, b: 4.76, syl: [['말', 'ma'], ['리', 'li'], ['카', 'ka']] },
  { lat: 'Aziz', a: 4.76, b: 5.4, syl: [['아', 'a'], ['지', 'zi'], ['즈', 'z']] },
  { lat: 'Dilnoza', a: 5.4, b: 6.36, syl: [['딜', 'dil'], ['노', 'no'], ['자', 'za']] },
  { lat: 'Jasur', a: 6.36, b: 7.16, syl: [['자', 'ja'], ['수', 'su'], ['르', 'r']] },
];
const Names: React.FC<{ f: number }> = ({ f }) => {
  const { fps } = useVideoConfig();
  const s0 = T(3.62);
  const sEnd = T(7.16);
  const pill = io(f, s0, s0 + 10, 0, 1);
  const leave = io(f, sEnd - 2, sEnd + 7, 0, 1);
  const idx = NAMES.reduce((acc, n, i) => (f >= T(n.a) - 3 ? i : acc), 0);
  const n = NAMES[idx];
  const na = T(n.a) - 3;
  const nb = idx < NAMES.length - 1 ? T(NAMES[idx + 1].a) - 3 : sEnd + 30;
  const typed = Math.min(n.lat.length, Math.max(0, Math.floor((f - na) / 1.2)));
  const exitP = io(f, nb - 5, nb, 0, 1);
  const blink = Math.floor(f / 8) % 2 === 0;
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave * 0.0, transform: `translateY(${-leave * 40}px)` }}>
      {/* progress paneli */}
      <div style={{ position: 'absolute', top: 300, display: 'flex', gap: 16, opacity: pill * (1 - leave) }}>
        {NAMES.map((_, i) => (
          <div key={i} style={{ width: 110, height: 10, borderRadius: 6, background: i <= idx ? GRAD : 'rgba(255,255,255,.14)' }} />
        ))}
      </div>
      {/* shisha kiritish pili */}
      <div style={{
        ...Glass, position: 'absolute', top: 420, width: 760, height: 150, borderRadius: 80, display: 'flex', alignItems: 'center',
        paddingLeft: 56, transform: `scaleX(${0.35 + pill * 0.65})`, opacity: pill * (1 - leave),
      }}>
        <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 72, color: C.text, opacity: io(f, s0 + 6, s0 + 10, 0, 1) }}>
          {n.lat.slice(0, typed)}
          <span style={{ color: C.pink, opacity: blink ? 1 : 0.15 }}>|</span>
        </span>
        <div style={{ position: 'absolute', right: 22, width: 106, height: 106, borderRadius: 60, background: GRAD, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          <span style={{ fontFamily: KR, fontWeight: 900, fontSize: 50, color: '#fff' }}>한</span>
        </div>
      </div>
      {/* bo'g'in kartalari */}
      <div style={{ position: 'absolute', top: 760, display: 'flex', gap: 36 }}>
        {n.syl.map(([k, r], i) => {
          const st = na + 4 + i * 3;
          const sp = spring({ frame: f - st, fps, config: { damping: 200, stiffness: 180 } });
          const ex = io(f, nb - 5 + i, nb + i, 0, 1);
          return (
            <div key={`${idx}-${i}`} style={{
              display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 24,
              opacity: Math.min(sp * 1.4, 1) * (1 - ex) * (1 - leave),
              transform: `translateY(${(1 - sp) * 160 - ex * 140}px) scale(${0.7 + sp * 0.3})`,
            }}>
              <div style={{ ...Glass, width: 280, height: 280, borderRadius: 40, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                <span style={{ fontFamily: KR, fontWeight: 900, fontSize: 190, lineHeight: 1, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>{k}</span>
              </div>
              <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 46, color: C.vio }}>{r}</span>
            </div>
          );
        })}
      </div>
      {/* katta lotin ism */}
      <div style={{ position: 'absolute', top: 1260, opacity: (1 - exitP) * (1 - leave) }}>
        <Mask p={io(f, na + 2, na + 10, 0, 1)}>
          <div style={{ fontFamily: KR, fontWeight: 900, fontSize: 150, color: C.text, letterSpacing: 6 }}>
            {n.syl.map((s) => s[0]).join('')}
          </div>
        </Mask>
      </div>
      <div style={{ position: 'absolute', top: 1470, fontFamily: ON, fontWeight: 500, fontSize: 40, color: 'rgba(238,240,255,.6)', opacity: (1 - exitP) * (1 - leave) * io(f, na + 6, na + 12, 0, 1) }}>
        {`${n.lat} — koreyschada`}
      </div>
    </AbsoluteFill>
  );
};

// ---------- 4) bitta bo'g'in = bitta kvadrat ----------
const Block: React.FC<{ f: number }> = ({ f }) => {
  const s0 = T(7.16);
  const sEnd = T(10.3);
  const { fps } = useVideoConfig();
  const inn = spring({ frame: f - s0, fps, config: { damping: 200, stiffness: 160 } });
  const split = io(f, T(8.55), T(8.55) + 12, 0, 1);
  const draw = io(f, T(9.28), T(9.28) + 16, 0, 1);
  const leave = io(f, sEnd - 3, sEnd + 6, 0, 1);
  const push = 1 + (f - s0) * 0.0012;
  const size = 640;
  const per = size * 4;
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave, transform: `scale(${push * (1 + leave * 0.25)})` }}>
      <div style={{ position: 'absolute', top: 290, textAlign: 'center' }}>
        <Mask p={io(f, s0, s0 + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 96, color: C.text, letterSpacing: -1 }}>Ko‘rdingizmi?</div>
        </Mask>
      </div>
      <div style={{ position: 'absolute', top: 560, width: size, height: size, transform: `scale(${0.6 + inn * 0.4})`, opacity: inn }}>
        <div style={{ ...Glass, position: 'absolute', inset: 0, borderRadius: 48 }} />
        {/* yo'naltiruvchi chiziqlar */}
        <div style={{ position: 'absolute', left: '50%', top: 40, bottom: 40, borderLeft: '3px dashed rgba(180,156,255,.35)', opacity: split }} />
        <div style={{ position: 'absolute', top: '52%', left: 40, right: 40, borderTop: '3px dashed rgba(180,156,255,.35)', opacity: split }} />
        {/* butun bo'g'in */}
        <div style={{ position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: 1 - split }}>
          <span style={{ fontFamily: KR, fontWeight: 900, fontSize: 440, lineHeight: 1, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>말</span>
        </div>
        {/* bo'laklar: ㅁ ㅏ ㄹ */}
        {[
          { ch: 'ㅁ', r: 'm', x: 80, y: 60, dx: -40, dy: -30 },
          { ch: 'ㅏ', r: 'a', x: 330, y: 40, dx: 20, dy: -30 },
          { ch: 'ㄹ', r: 'l', x: 200, y: 340, dx: 0, dy: 40 },
        ].map((j) => (
          <div key={j.ch} style={{
            position: 'absolute', left: j.x + j.dx * split, top: j.y + j.dy * split, opacity: split,
            display: 'flex', alignItems: 'flex-end', gap: 10,
          }}>
            <span style={{ fontFamily: KR, fontWeight: 900, fontSize: 220, lineHeight: 1, color: j.ch === 'ㅏ' ? C.pink : C.vio }}>{j.ch}</span>
            <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 48, color: C.text, marginBottom: 20 }}>{j.r}</span>
          </div>
        ))}
        {/* kvadrat chiziladi */}
        <svg width={size} height={size} style={{ position: 'absolute', inset: 0 }}>
          <rect x="6" y="6" width={size - 12} height={size - 12} rx="44" fill="none" stroke={C.pink} strokeWidth="10"
            strokeDasharray={per} strokeDashoffset={per * (1 - draw)} style={{ filter: 'drop-shadow(0 0 18px rgba(255,143,208,.9))' }} />
        </svg>
      </div>
      <div style={{ position: 'absolute', top: 1320, display: 'flex', gap: 28, alignItems: 'baseline' }}>
        <Mask p={io(f, T(8.28), T(8.28) + 9, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 92, color: C.text }}>1 bo‘g‘in</div>
        </Mask>
      </div>
      <div style={{ position: 'absolute', top: 1460 }}>
        <Mask p={io(f, T(9.28), T(9.28) + 9, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 92, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>= 1 kvadrat</div>
        </Mask>
      </div>
    </AbsoluteFill>
  );
};

// ---------- 5) endi siz: izoh ----------
const You: React.FC<{ f: number }> = ({ f }) => {
  const { fps } = useVideoConfig();
  const s0 = T(10.3);
  const sEnd = T(14.35);
  const big = io(f, T(10.36) - 2, T(10.36) + 8, 0, 1);
  const bigUp = io(f, T(11.1), T(11.1) + 10, 0, 1);
  const card = spring({ frame: f - T(11.1), fps, config: { damping: 200, stiffness: 150 } });
  const name = 'Islom';
  const typed = Math.min(name.length, Math.max(0, Math.floor((f - T(11.35)) / 2.4)));
  const curX = io(f, T(11.2), T(12.05), 1100, 838, Easing.inOut(Easing.cubic));
  const curY = io(f, T(11.2), T(12.05), 1500, 1010, Easing.inOut(Easing.cubic));
  const click = T(12.12);
  const press = f >= click && f < click + 5 ? Math.sin(((f - click) / 5) * Math.PI) : 0;
  const reply = spring({ frame: f - T(12.6), fps, config: { damping: 200, stiffness: 170 } });
  const leave = io(f, sEnd - 2, sEnd + 6, 0, 1);
  const blink = Math.floor(f / 8) % 2 === 0;
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave }}>
      {/* «Endi siz» */}
      <div style={{
        position: 'absolute', top: interpolate(bigUp, [0, 1], [760, 250]), textAlign: 'center',
        transform: `scale(${interpolate(bigUp, [0, 1], [1.12, 0.82])})`,
      }}>
        <Mask p={big}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 140, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent', letterSpacing: -3, whiteSpace: 'nowrap' }}>Endi siz!</div>
        </Mask>
      </div>
      <div style={{ position: 'absolute', top: 470, opacity: io(f, T(11.24), T(11.24) + 8, 0, 1) }}>
        <Mask p={io(f, T(11.24), T(11.24) + 9, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 800, fontSize: 70, color: C.text, textAlign: 'center' }}>Ismingizni izohga yozing</div>
        </Mask>
      </div>
      {/* izoh kartasi */}
      <div style={{
        ...Glass, position: 'absolute', top: 640, width: 900, borderRadius: 40, padding: 40,
        opacity: card, transform: `translateY(${(1 - card) * 220}px) perspective(1400px) rotateX(${(1 - card) * 18}deg)`,
      }}>
        <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 36, color: 'rgba(238,240,255,.6)', marginBottom: 26 }}>Izohlar</div>
        {/* foydalanuvchi izohi */}
        <div style={{ display: 'flex', alignItems: 'center', gap: 24 }}>
          <div style={{ width: 92, height: 92, borderRadius: 50, background: 'linear-gradient(140deg,#7B5CF0,#12153A)', border: '2px solid rgba(255,255,255,.2)' }} />
          <div style={{ flex: 1, height: 110, borderRadius: 60, background: 'rgba(255,255,255,.08)', display: 'flex', alignItems: 'center', paddingLeft: 36 }}>
            <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 58, color: C.text }}>
              {name.slice(0, typed)}<span style={{ color: C.pink, opacity: f < click && blink ? 1 : 0 }}>|</span>
            </span>
          </div>
          <div style={{
            width: 104, height: 104, borderRadius: 54, background: GRAD, display: 'flex', alignItems: 'center', justifyContent: 'center',
            transform: `scale(${1 - press * 0.05})`,
          }}>
            <svg width="50" height="50" viewBox="0 0 24 24"><path d="M3 11.5L21 3l-6.5 18-3.2-7.3z" fill="#fff" /></svg>
          </div>
        </div>
        {/* javob */}
        <div style={{
          display: 'flex', alignItems: 'center', gap: 24, marginTop: 34, height: reply * 250, overflow: 'hidden',
          opacity: reply, transform: `translateY(${(1 - reply) * 40}px)`,
        }}>
          <Img src={staticFile('icon.svg')} style={{ width: 92, height: 92, borderRadius: 26 }} />
          <div style={{ borderRadius: 40, background: 'rgba(123,92,240,.28)', border: '2px solid rgba(180,156,255,.45)', padding: '22px 44px' }}>
            <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 34, color: C.vio }}>Go Topic</div>
            <div style={{ fontFamily: KR, fontWeight: 900, fontSize: 130, lineHeight: 1.1, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>이슬롬</div>
          </div>
        </div>
      </div>
      <div style={{ position: 'absolute', top: 1360, opacity: io(f, T(13.3), T(13.3) + 8, 0, 1) }}>
        <Mask p={io(f, T(13.3), T(13.3) + 9, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 84, color: C.text, textAlign: 'center' }}>Yozib beramiz!</div>
        </Mask>
      </div>
      {f < click + 18 && <Cursor x={curX} y={curY} press={press} o={io(f, T(11.2), T(11.2) + 5, 0, 1) * io(f, click + 10, click + 18, 1, 0)} />}
    </AbsoluteFill>
  );
};

// ---------- 6) logo kartasi ----------
const Outro: React.FC<{ f: number }> = ({ f }) => {
  const { fps } = useVideoConfig();
  const s0 = T(14.3);
  const logo = spring({ frame: f - s0, fps, config: { damping: 200, stiffness: 140 } });
  const push = 1 + Math.max(0, f - s0) * 0.0007;
  return (
    <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', transform: `scale(${push})` }}>
      <div style={{
        width: 300, height: 300, borderRadius: 80, overflow: 'hidden', opacity: logo,
        transform: `scale(${0.4 + logo * 0.6}) rotate(${(1 - logo) * -25}deg)`, boxShadow: '0 40px 120px rgba(123,92,240,.55)',
      }}>
        <Img src={staticFile('icon.svg')} style={{ width: 300, height: 300 }} />
      </div>
      <Mask p={io(f, T(14.4), T(14.4) + 10, 0, 1)} style={{ marginTop: 70 }}>
        <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 130, color: C.text, letterSpacing: -3 }}>Go Topic</div>
      </Mask>
      <Mask p={io(f, T(15.4), T(15.4) + 10, 0, 1)} style={{ marginTop: 18 }}>
        <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 58, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>O‘yin kabi o‘rganing</div>
      </Mask>
      <div style={{
        ...Glass, marginTop: 90, borderRadius: 60, padding: '26px 50px', opacity: io(f, T(16.4), T(16.4) + 10, 0, 1),
        transform: `translateY(${io(f, T(16.4), T(16.4) + 10, 30, 0)}px)`,
      }}>
        <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.text }}>Bepul — havola profilda</span>
      </div>
    </AbsoluteFill>
  );
};

export const Ism: React.FC = () => {
  const f = useCurrentFrame();
  const [handle] = useState(() => delayRender('shriftlar'));
  useEffect(() => {
    Promise.all([
      document.fonts.load('900 100px "Noto Sans KR"', '이름말리카아지즈딜노자수르이슬롬한ㅁㅏㄹㅇㅅㅎㄱ'),
      document.fonts.load('700 100px "Noto Sans KR"', '이름'),
      document.fonts.load('900 100px Unbounded', 'TO‘XTANG!'),
      document.fonts.load('800 100px Unbounded', 'Ismingizni'),
      document.fonts.load('700 40px Onest', 'Malika'),
      document.fonts.load('500 40px Onest', 'Malika'),
    ]).then(() => continueRender(handle)).catch(() => continueRender(handle));
  }, [handle]);
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Background f={f} />
      <FloatingJamo f={f} dim={win(f, T(14.3), DURATION) ? 0.4 : 1} />
      {f < T(0.82) + 9 && <Hook f={f} />}
      {win(f, T(0.82), T(3.62) + 3) && <Question f={f} />}
      {win(f, T(3.62), T(7.16) + 8) && <Names f={f} />}
      {win(f, T(7.16), T(10.3) + 7) && <Block f={f} />}
      {win(f, T(10.3), T(14.35) + 7) && <You f={f} />}
      {f >= T(14.3) && <Outro f={f} />}
    </AbsoluteFill>
  );
};
