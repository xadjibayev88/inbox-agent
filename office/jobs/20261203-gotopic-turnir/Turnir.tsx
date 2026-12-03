// Go Topic reel: «50 kishiga Hori AI Super — 1 oy bepul» (turnir konkursi, 3 hafta). MOTION.md bo'yicha.
// Usullar: sarlavha atrofidagi halqa (50 chipta), shisha pill va nur, bo'lim paneli, kursor bilan UI, 3D telefon, faol ro'yxat, niqobli matn.
// Vaqtlar ElevenLabs (Yusufxon) so'z vaqtlaridan; ovoz 0.1 s kechikib qo'yiladi.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, continueRender, delayRender, staticFile, useCurrentFrame } from 'remotion';
import { C, Cursor, FloatingJamo, GRAD, Glass, KR, Mask, ON, UB, io } from './Ism';

export const TURNIR_DURATION = 828; // 27.6 s
const D = 3;
const T = (s: number) => Math.round(s * 30) + D;
const win = (f: number, a: number, b: number) => f >= a && f < b;
const GOLD = '#FFD23F', GOLD2 = '#E0A100', GREEN = '#5EEAD4';
const GGRAD = `linear-gradient(120deg, ${GOLD} 0%, #FFB547 100%)`;
const S = {
  hook: [0, T(3.8)], rules: [T(3.8), T(4.95)], s1: [T(4.95), T(7.4)], s2: [T(7.4), T(10.45)], s3: [T(10.45), T(13.05)],
  top: [T(13.05), T(16.45)], weeks: [T(16.45), T(21.15)], chance: [T(21.15), T(24.2)], cta: [T(24.2), T(25.8)], outro: [T(25.8), 9999],
} as const;
type K = keyof typeof S;
// sahna ichidagi kadr; chiqish: tez kattalashib, xiralashib ketadi (0.3 s)
const Scene: React.FC<{ f: number; k: K; children: (l: number) => React.ReactNode }> = ({ f, k, children }) => {
  const [a, b] = S[k];
  if (f < a || f >= b + 9) return null;
  const leave = io(f, b, b + 9, 0, 1);
  return (
    <AbsoluteFill style={{ opacity: 1 - leave, transform: `scale(${1 + (f - a) * 0.0009 + leave * 0.18})`, filter: leave ? `blur(${leave * 14}px)` : undefined }}>
      {children(f - a)}
    </AbsoluteFill>
  );
};

const Aurora: React.FC<{ f: number; gold?: number }> = ({ f, gold = 0 }) => {
  const t = f / 30;
  const a = 28 + Math.sin(t * 0.42) * 20, b = 24 + Math.cos(t * 0.33) * 12, c = 72 + Math.cos(t * 0.36) * 18, d = 76 + Math.sin(t * 0.3) * 10;
  return (
    <AbsoluteFill style={{ background: C.bg, overflow: 'hidden' }}>
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${a}% ${b}%, rgba(123,92,240,.6), transparent 48%)` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${c}% ${d}%, rgba(224,71,158,.42), transparent 46%)` }} />
      <AbsoluteFill style={{ opacity: gold, background: 'radial-gradient(circle at 50% 42%, rgba(255,210,63,.22), transparent 50%)' }} />
    </AbsoluteFill>
  );
};

// ---------- oltin chipta ----------
const Ticket: React.FC<{ w?: number; style?: React.CSSProperties }> = ({ w = 150, style }) => (
  <div style={{ width: w, height: w * 0.56, borderRadius: w * 0.1, background: GGRAD, boxShadow: '0 10px 30px rgba(224,161,0,.35)', position: 'absolute',
    display: 'flex', alignItems: 'center', justifyContent: 'center', ...style }}>
    <div style={{ position: 'absolute', left: -w * 0.06, top: '50%', width: w * 0.12, height: w * 0.12, marginTop: -w * 0.06, borderRadius: '50%', background: C.bg }} />
    <div style={{ position: 'absolute', right: -w * 0.06, top: '50%', width: w * 0.12, height: w * 0.12, marginTop: -w * 0.06, borderRadius: '50%', background: C.bg }} />
    <span style={{ fontFamily: UB, fontWeight: 900, fontSize: w * 0.17, color: '#3A2600', letterSpacing: -1 }}>SUPER</span>
  </div>
);

// ---------- shisha pill + nur shar ----------
const HoriPill: React.FC<{ p: number; f: number }> = ({ p, f }) => (
  <div style={{ ...Glass, borderRadius: 80, padding: '22px 46px 22px 24px', display: 'inline-flex', alignItems: 'center', gap: 24, transform: `translateY(${(1 - p) * 60}px) scale(${0.9 + 0.1 * p})`, opacity: p }}>
    <div style={{ width: 96, height: 96, borderRadius: 48, background: `radial-gradient(circle at ${40 + Math.sin(f / 9) * 12}% ${38 + Math.cos(f / 11) * 10}%, #fff 0%, ${C.pink} 30%, ${C.vio2} 72%)`,
      boxShadow: `0 0 ${40 + 14 * Math.sin(f / 6)}px rgba(255,143,208,.7)` }} />
    <span style={{ fontFamily: UB, fontWeight: 900, fontSize: 64, color: C.text, letterSpacing: -2 }}>Hori AI <span style={{ background: GGRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>Super</span></span>
  </div>
);

// ---------- 1) ilmoq ----------
const Hook: React.FC<{ f: number }> = ({ f }) => {
  const n = Math.round(io(f, 0, 22, 1, 50));
  const slam = io(f, 0, 10, 2.2, 1);
  return (
    <AbsoluteFill>
      {/* 50 chipta sarlavha atrofida halqa bo'lib aylanadi va yig'iladi */}
      {Array.from({ length: 22 }, (_, i) => {
        const a = (i / 22) * Math.PI * 2 + f * 0.018, r = io(f, 0, 24, 1400, 430) + Math.sin(i * 1.7) * 40;
        const x = 540 + Math.cos(a) * r - 75, y = 760 + Math.sin(a) * r * 0.78 - 42, z = Math.sin(a);
        return <Ticket key={i} w={150} style={{ left: x, top: y, transform: `rotate(${a * 57 + 90}deg) scale(${0.7 + 0.3 * (z + 1) / 2})`, opacity: 0.55 + 0.45 * (z + 1) / 2, zIndex: z > 0 ? 3 : 1 }} />;
      })}
      <div style={{ position: 'absolute', top: 270, width: '100%', textAlign: 'center', zIndex: 2 }}>
        <Mask p={io(f, 2, 12, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 84, color: C.text, letterSpacing: -2 }}>{n} kishiga</div></Mask>
      </div>
      <div style={{ position: 'absolute', top: 470, width: '100%', textAlign: 'center', zIndex: 2, transform: `scale(${slam})` }}>
        <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 236, lineHeight: 1, letterSpacing: -10, background: GGRAD, WebkitBackgroundClip: 'text', color: 'transparent',
          filter: 'drop-shadow(0 18px 40px rgba(224,161,0,.35))' }}>BEPUL</div>
      </div>
      <div style={{ position: 'absolute', top: 1180, width: '100%', textAlign: 'center', zIndex: 4 }}><HoriPill p={io(f, T(0.95), T(0.95) + 12, 0, 1)} f={f} /></div>
      <div style={{ position: 'absolute', top: 1400, width: '100%', textAlign: 'center', zIndex: 4 }}>
        <Mask p={io(f, T(2.55), T(2.55) + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 110, color: C.text, letterSpacing: -4 }}>1 oy <span style={{ background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>bepul!</span></div>
        </Mask>
      </div>
    </AbsoluteFill>
  );
};

// ---------- bo'lim paneli (3 shart) ----------
const STEPS = ['Obuna', "Ro'yxat", 'Turnir'];
const Panel: React.FC<{ f: number }> = ({ f }) => {
  if (f < S.rules[0] || f >= S.top[0] + 9) return null;
  const act = f >= S.s3[0] ? 2 : f >= S.s2[0] ? 1 : f >= S.s1[0] ? 0 : -1;
  const p = io(f, S.rules[0], S.rules[0] + 12, 0, 1) * (1 - io(f, S.top[0], S.top[0] + 9, 0, 1));
  const dotX = io(f, S.s1[0], S.s1[0] + 8, -1, 0) < 0 ? -1 : act;
  return (
    <div style={{ position: 'absolute', top: 150, left: 70, right: 70, height: 120, ...Glass, borderRadius: 60, display: 'flex', alignItems: 'center', justifyContent: 'space-around', opacity: p, transform: `translateY(${(1 - p) * -60}px)`, zIndex: 10 }}>
      {STEPS.map((s, i) => (
        <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14, opacity: act === i ? 1 : act > i ? 0.75 : 0.4 }}>
          <div style={{ width: 54, height: 54, borderRadius: 27, background: act >= i ? GRAD : 'rgba(255,255,255,.1)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: UB, fontWeight: 900, fontSize: 26, color: '#fff',
            transform: `scale(${act === i ? 1.12 : 1})`, boxShadow: act === i ? '0 0 30px rgba(255,143,208,.7)' : 'none' }}>{act > i ? '✓' : i + 1}</div>
          <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 36, color: C.text }}>{s}</span>
        </div>
      ))}
      {dotX >= 0 && <div style={{ position: 'absolute', bottom: 10, left: `${12 + dotX * 31.5}%`, width: '14%', height: 6, borderRadius: 3, background: GRAD, transition: 'none' }} />}
    </div>
  );
};

const Rules: React.FC<{ l: number }> = ({ l }) => (
  <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
    <Mask p={io(l, 0, 10, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 116, color: C.text, letterSpacing: -4, textAlign: 'center' }}>Shartlari</div></Mask>
    <Mask p={io(l, 5, 15, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 150, letterSpacing: -6, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>oddiy</div></Mask>
  </AbsoluteFill>
);

const StepTitle: React.FC<{ l: number; n: string; t: string; top?: number }> = ({ l, n, t, top = 340 }) => (
  <div style={{ position: 'absolute', top, width: '100%', textAlign: 'center' }}>
    <Mask p={io(l, 0, 10, 0, 1)}><div style={{ fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.vio }}>{n}</div></Mask>
    <Mask p={io(l, 3, 13, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 88, color: C.text, letterSpacing: -3, lineHeight: 1.12 }}>{t}</div></Mask>
  </div>
);

// ---------- 2) obuna: profil kartasi, kursor «Obuna bo'lish» ni bosadi ----------
const Step1: React.FC<{ l: number }> = ({ l }) => {
  const cf = T(6.45) - S.s1[0];
  const press = l >= cf && l < cf + 6 ? Math.sin(((l - cf) / 6) * Math.PI) : 0, done = l >= cf + 3;
  const cx = io(l, 6, cf - 1, 980, 640), cy = io(l, 6, cf - 1, 1800, 1290);
  return (
    <AbsoluteFill>
      <StepTitle l={l} n="1-shart" t="Obuna bo'ling" />
      <div style={{ position: 'absolute', left: 90, right: 90, top: 720, ...Glass, borderRadius: 44, padding: 44, transform: `perspective(1600px) rotateX(${io(l, 0, 16, 18, 4)}deg) translateY(${io(l, 0, 16, 80, 0)}px)` }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 32 }}>
          <div style={{ width: 150, height: 150, borderRadius: 75, padding: 6, background: GRAD }}>
            <div style={{ width: '100%', height: '100%', borderRadius: '50%', background: C.bg, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <Img src={staticFile('icon.svg')} style={{ width: 96, height: 96 }} />
            </div>
          </div>
          <div>
            <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 48, color: C.text }}>gotopic.uz</div>
            <div style={{ fontFamily: ON, fontWeight: 500, fontSize: 32, color: C.vio }}>Koreys tili — o'yin kabi</div>
          </div>
        </div>
        <div style={{ marginTop: 44, height: 108, borderRadius: 30, background: done ? 'rgba(255,255,255,.1)' : GRAD, display: 'flex', alignItems: 'center', justifyContent: 'center',
          transform: `scale(${1 - press * 0.05})`, boxShadow: done ? 'none' : '0 14px 40px rgba(224,71,158,.4)' }}>
          <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 42, color: '#fff' }}>{done ? "Obuna bo'ldingiz ✓" : "Obuna bo'lish"}</span>
        </div>
      </div>
      <Cursor x={cx} y={cy} press={press} o={io(l, 4, 10, 0, 1)} />
    </AbsoluteFill>
  );
};

// ---------- 3) ro'yxat: 3D telefon, ism yoziladi, tugma, +XP ----------
const NAME = 'Malika';
const Step2: React.FC<{ l: number }> = ({ l }) => {
  const typed = NAME.slice(0, Math.max(0, Math.floor((l - 14) / 3)));
  const cf = T(9.85) - S.s2[0];
  const press = l >= cf && l < cf + 6 ? Math.sin(((l - cf) / 6) * Math.PI) : 0, done = l >= cf + 3;
  const xp = io(l, cf + 4, cf + 18, 0, 1);
  return (
    <AbsoluteFill>
      <StepTitle l={l} n="2-shart" t="Ro'yxatdan o'ting" />
      <div style={{ position: 'absolute', left: 250, top: 600, width: 580, height: 1080, borderRadius: 70, background: '#0E1030', border: '6px solid rgba(255,255,255,.18)', boxShadow: '0 50px 120px rgba(0,0,0,.5)',
        transform: `perspective(1800px) rotateY(${io(l, 0, 24, -28, -12) + Math.sin(l / 25) * 2}deg) rotateX(${io(l, 0, 24, 14, 6)}deg)`, overflow: 'hidden', padding: '90px 48px' }}>
        <div style={{ textAlign: 'center', fontFamily: UB, fontWeight: 900, fontSize: 54, color: C.text }}>Go Topic</div>
        <div style={{ textAlign: 'center', fontFamily: KR, fontWeight: 900, fontSize: 120, marginTop: 30, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>안녕!</div>
        <div style={{ marginTop: 60, fontFamily: ON, fontWeight: 500, fontSize: 30, color: C.vio }}>Ismingiz</div>
        <div style={{ marginTop: 12, height: 100, borderRadius: 26, border: `3px solid ${typed ? C.pink : 'rgba(255,255,255,.2)'}`, display: 'flex', alignItems: 'center', padding: '0 30px', fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.text }}>
          {typed}<span style={{ opacity: Math.floor(l / 8) % 2 ? 0 : 1, color: C.pink }}>|</span>
        </div>
        <div style={{ marginTop: 50, height: 110, borderRadius: 30, background: done ? 'rgba(94,234,212,.2)' : GRAD, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${1 - press * 0.05})` }}>
          <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 38, color: '#fff' }}>{done ? 'Xush kelibsiz ✓' : "Ro'yxatdan o'tish"}</span>
        </div>
      </div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 1260 - xp * 140, textAlign: 'center', opacity: xp * (1 - io(l, cf + 40, cf + 50, 0, 1)) }}>
        <span style={{ fontFamily: UB, fontWeight: 900, fontSize: 110, background: GGRAD, WebkitBackgroundClip: 'text', color: 'transparent', filter: 'drop-shadow(0 10px 30px rgba(224,161,0,.5))' }}>+50 XP</span>
      </div>
      <Cursor x={io(l, 6, cf - 1, 960, 560)} y={io(l, 6, cf - 1, 1840, 1380)} press={press} o={io(l, 4, 10, 0, 1)} />
    </AbsoluteFill>
  );
};

// ---------- reyting qatorlari ----------
const ROWS = ['vibe_me', 'Shahzoda', 'Soli', '주호라', 'Ayşe', 'Mnimar', '마프투나', 'Umida', 'Feruza', 'Dilnoza', 'Jasur', 'Sevara'];
const AV = ['🦊', '🐯', '🐯', '🐯', '🥷', '🐯', '🇰🇷', '🐯', '🐯', '🐼', '🐯', '🐰'];
const RowBox: React.FC<{ rank: number; name: string; av: string; xp: number; me?: boolean; up?: boolean; y: number }> = ({ rank, name, av, xp, me, up, y }) => (
  <div style={{ position: 'absolute', left: 80, right: 80, top: y, height: 104, borderRadius: 30, display: 'flex', alignItems: 'center', padding: '0 34px', gap: 26,
    background: me ? GRAD : up ? 'rgba(94,234,212,.12)' : 'rgba(18,21,58,.72)', border: me ? 'none' : '2px solid rgba(255,255,255,.08)', boxShadow: me ? '0 20px 50px rgba(224,71,158,.45)' : 'none', zIndex: me ? 5 : 1 }}>
    <span style={{ width: 60, fontFamily: UB, fontWeight: 900, fontSize: 36, color: me ? '#fff' : up ? GREEN : 'rgba(238,240,255,.7)' }}>{rank}</span>
    <span style={{ fontSize: 48 }}>{av}</span>
    <span style={{ flex: 1, fontFamily: name.match(/[가-힣]/) ? KR : ON, fontWeight: 700, fontSize: 40, color: C.text }}>{name}</span>
    <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 36, color: me ? '#fff' : 'rgba(238,240,255,.75)' }}>{xp} XP</span>
  </div>
);

// ---------- 4) turnirda yuqoriga: «Siz» qatori 23 → 4 ----------
const Step3: React.FC<{ l: number }> = ({ l }) => {
  const climb = io(l, 22, 70, 0, 1);
  const myRank = Math.round(23 - climb * 19);
  const myXp = Math.round(118 + climb * 152);
  const yMe = 1700 - climb * (1700 - 560 - 3 * 116);
  return (
    <AbsoluteFill>
      <StepTitle l={l} n="3-shart" t="Turnirda yuqoriga!" top={330} />
      {ROWS.slice(0, 11).map((nm, i) => {
        const rank = i + 1 + (myRank <= i + 1 ? 1 : 0);
        return <RowBox key={nm} rank={rank} name={nm} av={AV[i]} xp={273 - i * 14} up={rank <= 10} y={560 + (rank - 1) * 116 + io(l, i * 2, i * 2 + 14, 300, 0)} />;
      })}
      <RowBox rank={myRank} name="Siz" av="😎" xp={myXp} me y={yMe} />
    </AbsoluteFill>
  );
};

// ---------- 5) endi TOP 10 ko'tariladi: zona chizig'i 5 dan 10 ga tushadi ----------
const Top10: React.FC<{ l: number }> = ({ l }) => {
  const grow = io(l, T(14.1) - S.top[0], T(14.1) - S.top[0] + 22, 0, 1);
  const k = Math.round(5 + grow * 5);
  const top = 600, h = 96;
  return (
    <AbsoluteFill>
      <div style={{ position: 'absolute', top: 250, width: '100%', textAlign: 'center' }}>
        <Mask p={io(l, 0, 10, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 80, color: C.text, letterSpacing: -3 }}>Endi har hafta</div></Mask>
        <Mask p={io(l, 4, 14, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 150, letterSpacing: -6, lineHeight: 1.05, background: `linear-gradient(120deg, ${GREEN}, ${C.vio})`, WebkitBackgroundClip: 'text', color: 'transparent' }}>TOP {k}</div></Mask>
      </div>
      <div style={{ position: 'absolute', left: 80, right: 80, top: top - 64, fontFamily: ON, fontWeight: 700, fontSize: 32, letterSpacing: 4, color: GREEN, opacity: io(l, 8, 16, 0, 1) }}>▲ KO'TARILISH ZONASI · 1–{k}</div>
      <div style={{ position: 'absolute', left: 64, right: 64, top: top - 12, height: k * (h + 8) + 16, borderRadius: 36, border: `3px solid ${GREEN}`, boxShadow: `0 0 50px rgba(94,234,212,${0.25 + 0.2 * grow})`, background: 'rgba(94,234,212,.05)' }} />
      {ROWS.slice(0, 11).map((nm, i) => (
        <div key={nm} style={{ position: 'absolute', left: 90, right: 90, top: top + i * (h + 8), height: h, borderRadius: 26, display: 'flex', alignItems: 'center', padding: '0 30px', gap: 24,
          background: 'rgba(18,21,58,.8)', opacity: io(l, i * 1.5, i * 1.5 + 10, 0, 1), transform: `translateX(${io(l, i * 1.5, i * 1.5 + 12, 200, 0)}px)` }}>
          <span style={{ width: 54, fontFamily: UB, fontWeight: 900, fontSize: 34, color: i < k ? GREEN : 'rgba(238,240,255,.5)' }}>{i + 1}</span>
          <span style={{ fontSize: 44 }}>{AV[i]}</span>
          <span style={{ flex: 1, fontFamily: nm.match(/[가-힣]/) ? KR : ON, fontWeight: 700, fontSize: 38, color: C.text }}>{nm}</span>
          <span style={{ fontSize: 40, opacity: i < k ? 1 : 0 }}>⬆️</span>
        </div>
      ))}
    </AbsoluteFill>
  );
};

// ---------- 6) 3 hafta → 50 g'olib ----------
const Weeks: React.FC<{ l: number }> = ({ l }) => {
  const w = [0, 1, 2].map(i => io(l, 6 + i * 12, 18 + i * 12, 0, 1));
  const g0 = T(18.8) - S.weeks[0];
  const lit = Math.round(io(l, g0, g0 + 26, 0, 50));
  const win50 = io(l, T(19.6) - S.weeks[0], T(19.6) - S.weeks[0] + 12, 0, 1);
  return (
    <AbsoluteFill>
      <div style={{ position: 'absolute', top: 230, width: '100%', textAlign: 'center' }}>
        <Mask p={io(l, 0, 10, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 130, letterSpacing: -5, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>3 hafta</div></Mask>
      </div>
      <div style={{ position: 'absolute', top: 470, left: 90, right: 90, display: 'flex', gap: 22 }}>
        {w.map((p, i) => (
          <div key={i} style={{ flex: 1, height: 96, borderRadius: 30, ...Glass, overflow: 'hidden', position: 'relative' }}>
            <div style={{ position: 'absolute', inset: 0, width: `${p * 100}%`, background: GRAD }} />
            <div style={{ position: 'relative', textAlign: 'center', lineHeight: '96px', fontFamily: ON, fontWeight: 700, fontSize: 34, color: '#fff' }}>{i + 1}-hafta</div>
          </div>
        ))}
      </div>
      {/* 50 nuqta: eng ko'p XP yig'ganlar oltin rangda yonadi */}
      <div style={{ position: 'absolute', top: 650, left: 120, right: 120, display: 'grid', gridTemplateColumns: 'repeat(10, 1fr)', gap: 18 }}>
        {Array.from({ length: 50 }, (_, i) => {
          const on = i < lit;
          return <div key={i} style={{ aspectRatio: '1', borderRadius: '50%', background: on ? GGRAD : 'rgba(255,255,255,.1)', boxShadow: on ? '0 0 22px rgba(255,210,63,.6)' : 'none',
            transform: `scale(${on ? 1 : 0.8})`, opacity: io(l, 10 + (i % 10), 20 + (i % 10), 0, 1), display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 34 }}>{on ? '★' : ''}</div>;
        })}
      </div>
      <div style={{ position: 'absolute', top: 1170, width: '100%', textAlign: 'center' }}>
        <Mask p={io(l, T(17.4) - S.weeks[0], T(17.4) - S.weeks[0] + 10, 0, 1)}><div style={{ fontFamily: ON, fontWeight: 700, fontSize: 52, color: C.text }}>eng ko'p <span style={{ color: GOLD }}>XP</span> yig'gan</div></Mask>
        <Mask p={io(l, g0, g0 + 10, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 150, letterSpacing: -6, lineHeight: 1.1, background: GGRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>{Math.max(lit, 1)} kishi</div></Mask>
      </div>
      <div style={{ position: 'absolute', top: 1520, width: '100%', textAlign: 'center' }}>
        <HoriPill p={win50} f={l} />
      </div>
      {Array.from({ length: 9 }, (_, i) => (
        <Ticket key={i} w={120} style={{ left: 60 + i * 110, top: io(l, g0 + 20 + i * 2, g0 + 70 + i * 2, -200, 2100), transform: `rotate(${(i % 2 ? 1 : -1) * (20 + l * 2)}deg)`, opacity: win50 * 0.45, zIndex: 0 }} />
      ))}
    </AbsoluteFill>
  );
};

// ---------- 7) qancha faol → shuncha imkoniyat ----------
const Chance: React.FC<{ l: number }> = ({ l }) => {
  const p = io(l, 12, 70, 0.08, 1);
  return (
    <AbsoluteFill>
      <div style={{ position: 'absolute', top: 300, width: '100%', textAlign: 'center' }}>
        <Mask p={io(l, 0, 10, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 96, color: C.text, letterSpacing: -3 }}>Ko'proq <span style={{ color: GOLD }}>XP</span></div></Mask>
        <Mask p={io(l, 10, 20, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 96, color: C.text, letterSpacing: -3 }}>=</div></Mask>
        <Mask p={io(l, 18, 28, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 104, letterSpacing: -4, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>ko'proq imkoniyat</div></Mask>
      </div>
      {/* ustunlar: har kuni o'sadi */}
      <div style={{ position: 'absolute', left: 120, right: 120, bottom: 360, height: 700, display: 'flex', alignItems: 'flex-end', gap: 28 }}>
        {[0.18, 0.3, 0.42, 0.55, 0.7, 0.84, 1].map((h, i) => {
          const g = io(l, 10 + i * 5, 30 + i * 5, 0, 1);
          return (
            <div key={i} style={{ flex: 1, height: `${h * 100 * g * (0.4 + 0.6 * p)}%`, borderRadius: 26, background: i === 6 ? GGRAD : GRAD, boxShadow: i === 6 ? '0 0 50px rgba(255,210,63,.55)' : 'none', position: 'relative' }}>
              <div style={{ position: 'absolute', top: -64, width: '100%', textAlign: 'center', fontSize: 46, opacity: i === 6 ? g : 0 }}>🏆</div>
            </div>
          );
        })}
      </div>
      <div style={{ position: 'absolute', bottom: 250, width: '100%', textAlign: 'center', fontFamily: ON, fontWeight: 700, fontSize: 40, color: C.vio }}>Har kuni dars = har kuni XP</div>
    </AbsoluteFill>
  );
};

// ---------- 8) chaqiruv ----------
const Cta: React.FC<{ l: number }> = ({ l }) => {
  const cf = 18, press = l >= cf && l < cf + 6 ? Math.sin(((l - cf) / 6) * Math.PI) : 0;
  return (
    <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
      <Mask p={io(l, 0, 10, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 120, color: C.text, letterSpacing: -4 }}>Havola</div></Mask>
      <Mask p={io(l, 4, 14, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 140, letterSpacing: -5, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>profilda</div></Mask>
      <div style={{ marginTop: 80, height: 120, padding: '0 70px', borderRadius: 60, background: GRAD, display: 'flex', alignItems: 'center', transform: `scale(${(1 - press * 0.05) * io(l, 6, 16, 0.8, 1)})`, opacity: io(l, 6, 14, 0, 1), boxShadow: '0 20px 60px rgba(224,71,158,.5)' }}>
        <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 46, color: '#fff' }}>Obuna bo'lish + ilova</span>
      </div>
      <Cursor x={io(l, 2, cf - 1, 980, 640)} y={io(l, 2, cf - 1, 1800, 1170)} press={press} o={io(l, 2, 8, 0, 1)} />
    </AbsoluteFill>
  );
};

const Outro: React.FC<{ l: number }> = ({ l }) => (
  <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
    <div style={{ transform: `scale(${io(l, 0, 14, 0.6, 1)})`, opacity: io(l, 0, 8, 0, 1) }}><Img src={staticFile('icon.svg')} style={{ width: 280, height: 280 }} /></div>
    <Mask p={io(l, 4, 14, 0, 1)} style={{ marginTop: 60 }}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 130, color: C.text, letterSpacing: -3 }}>Go Topic</div></Mask>
    <Mask p={io(l, 9, 19, 0, 1)} style={{ marginTop: 14 }}><div style={{ fontFamily: ON, fontWeight: 700, fontSize: 52, background: GGRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>50 × Hori AI Super · 3 hafta</div></Mask>
  </AbsoluteFill>
);

export const Turnir: React.FC = () => {
  const f = useCurrentFrame();
  const [h] = useState(() => delayRender('shriftlar'));
  useEffect(() => {
    Promise.all([
      document.fonts.load('900 100px "Noto Sans KR"', '안녕주호라마프투나ㅁㅇㅅㄹㅎㄱ'),
      document.fonts.load('700 40px "Noto Sans KR"', '주호라마프투나'),
      document.fonts.load('900 100px Unbounded', "50 kishiga BEPUL Hori AI Super 1 oy bepul! Shartlari oddiy Sahifaga obuna Ro'yxatdan o'ting Turnirda yuqoriga TOP 10 3 hafta Ko'proq XP = imkoniyat Havola profilda Go Topic SUPER Endi har"),
      document.fonts.load('700 40px Onest', "Obuna Ro'yxat Turnir gotopic.uz Koreys tili — o'yin kabi bo'lish bo'ldingiz ✓ Ismingiz Malika Xush kelibsiz XP KO'TARILISH ZONASI 1-hafta eng ko'p yig'gan kishi Siz Har kuni dars"),
      document.fonts.load('500 40px Onest', "Koreys tili Ismingiz"),
    ]).then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Aurora f={f} gold={win(f, 0, S.hook[1]) || win(f, S.weeks[0], S.weeks[1]) ? 1 : 0.2} />
      <FloatingJamo f={f} dim={0.6} />
      <Scene f={f} k="hook">{() => <Hook f={f} />}</Scene>
      <Scene f={f} k="rules">{l => <Rules l={l} />}</Scene>
      <Scene f={f} k="s1">{l => <Step1 l={l} />}</Scene>
      <Scene f={f} k="s2">{l => <Step2 l={l} />}</Scene>
      <Scene f={f} k="s3">{l => <Step3 l={l} />}</Scene>
      <Scene f={f} k="top">{l => <Top10 l={l} />}</Scene>
      <Scene f={f} k="weeks">{l => <Weeks l={l} />}</Scene>
      <Scene f={f} k="chance">{l => <Chance l={l} />}</Scene>
      <Scene f={f} k="cta">{l => <Cta l={l} />}</Scene>
      <Scene f={f} k="outro">{l => <Outro l={l} />}</Scene>
      <Panel f={f} />
    </AbsoluteFill>
  );
};
