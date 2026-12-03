// Go Topic reel: «Tug'ilgan sanangizdan koreyscha ismingizni toping» — MOTION.md bo'yicha.
// Kanaldagi eng kuchli ikki hook birlashtirildi: «Tug'ilgan oyingizni toping» (262 like, 81 izoh) va
// «Ismingiz koreyscha» (40 izoh). Vaqtlar ElevenLabs (Yusufxon) so'z vaqtlaridan, ovoz 0.1 s kechikib qo'yiladi.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, continueRender, delayRender, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, Cursor, FloatingJamo, GRAD, Glass, KR, Mask, ON, UB, io } from './Ism';

export const ISMIM_DURATION = 780; // 26 s
const D = 3;
const T = (s: number) => Math.round(s * 30) + D;
const win = (f: number, a: number, b: number) => f >= a && f < b;

type Cell = { k: string; h: string; r: string };
const YEAR: Cell[] = [
  { k: '0', h: '김', r: 'Kim' }, { k: '1', h: '이', r: 'Li' }, { k: '2', h: '박', r: 'Pak' }, { k: '3', h: '최', r: 'Choy' },
  { k: '4', h: '정', r: 'Jong' }, { k: '5', h: '강', r: 'Kang' }, { k: '6', h: '조', r: 'Cho' }, { k: '7', h: '윤', r: 'Yun' },
  { k: '8', h: '장', r: 'Jang' }, { k: '9', h: '임', r: 'Im' },
];
const MONTH: Cell[] = [
  { k: 'Yanvar', h: '서', r: 'So' }, { k: 'Fevral', h: '민', r: 'Min' }, { k: 'Mart', h: '지', r: 'Ji' }, { k: 'Aprel', h: '하', r: 'Ha' },
  { k: 'May', h: '유', r: 'Yu' }, { k: 'Iyun', h: '수', r: 'Su' }, { k: 'Iyul', h: '예', r: 'Ye' }, { k: 'Avgust', h: '태', r: 'Te' },
  { k: 'Sentabr', h: '도', r: 'Do' }, { k: 'Oktabr', h: '채', r: 'Che' }, { k: 'Noyabr', h: '현', r: 'Hyon' }, { k: 'Dekabr', h: '나', r: 'Na' },
];
const DAY: Cell[] = [
  { k: '0', h: '준', r: 'jun' }, { k: '1', h: '연', r: 'yon' }, { k: '2', h: '은', r: 'un' }, { k: '3', h: '윤', r: 'yun' },
  { k: '4', h: '진', r: 'jin' }, { k: '5', h: '희', r: 'hi' }, { k: '6', h: '린', r: 'rin' }, { k: '7', h: '호', r: 'xo' },
  { k: '8', h: '원', r: 'von' }, { k: '9', h: '빈', r: 'bin' },
];

// ---------- fon: sekin iridessent nur + katta konturli 이름 ----------
const Aurora: React.FC<{ f: number; hero: number }> = ({ f, hero }) => {
  const t = f / 30;
  const a = 30 + Math.sin(t * 0.4) * 20, b = 25 + Math.cos(t * 0.33) * 12;
  const c = 70 + Math.cos(t * 0.37) * 18, d = 75 + Math.sin(t * 0.29) * 10;
  const sweep = ((t * 0.18) % 1.4) * 100 - 20; // nur chizig'i sekin o'tadi
  return (
    <AbsoluteFill style={{ background: C.bg, overflow: 'hidden' }}>
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${a}% ${b}%, rgba(123,92,240,.62), transparent 48%)` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${c}% ${d}%, rgba(224,71,158,.42), transparent 46%)` }} />
      <AbsoluteFill style={{ background: `linear-gradient(115deg, transparent ${sweep - 12}%, rgba(255,143,208,.10) ${sweep}%, rgba(180,156,255,.10) ${sweep + 6}%, transparent ${sweep + 16}%)` }} />
      {/* katta 이름 (ism) — konturli, chuqurlikda suzadi */}
      <div style={{
        position: 'absolute', left: 540, top: 980, transform: `translate(-50%,-50%) perspective(1400px) rotateY(${Math.sin(t * 0.5) * 14}deg) rotateX(${12 + Math.cos(t * 0.4) * 6}deg) scale(${1 + f * 0.0009})`,
        fontFamily: KR, fontWeight: 900, fontSize: 620, lineHeight: 1, color: 'transparent', whiteSpace: 'nowrap',
        WebkitTextStroke: `4px rgba(180,156,255,${0.10 + hero * 0.16})`, letterSpacing: -20,
      }}>이름</div>
    </AbsoluteFill>
  );
};

// ---------- 1) ilmoq ----------
const ORBIT = ['정지호', '김서연', '박민준', '이하린', '최수빈', '강나은', '윤도윤', '임채원'];
const Hook: React.FC<{ f: number }> = ({ f }) => {
  const leave = io(f, T(3.0), T(3.0) + 8, 0, 1);
  const punch = io(f, 0, 12, 1.35, 1);
  const ring = io(f, 4, 26, 0, 1);
  return (
    <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', opacity: 1 - leave, transform: `scale(${1 + f * 0.0014 + leave * 0.3})` }}>
      {ORBIT.map((n, i) => {
        const ang = (i / ORBIT.length) * Math.PI * 2 + f * 0.016;
        const z = Math.sin(ang);
        const yy = 960 + z * 600 * ring;
        const clear = Math.min(1, Math.abs(yy - 960) / 330); // sarlavha ustiga tushmasin
        return (
          <div key={n} style={{
            ...Glass, position: 'absolute', left: 540 + Math.cos(ang) * 380 * ring, top: yy,
            transform: `translate(-50%,-50%) scale(${0.72 + (z + 1) * 0.18})`, borderRadius: 40, padding: '16px 34px',
            fontFamily: KR, fontWeight: 900, fontSize: 54, color: i % 3 === 0 ? C.pink : C.text, opacity: ring * (0.35 + (z + 1) * 0.3) * clear * clear,
            zIndex: 0, whiteSpace: 'nowrap',
          }}>{n}</div>
        );
      })}
      <div style={{ transform: `scale(${punch})`, textAlign: 'center', zIndex: 2 }}>
        <Mask p={io(f, 0, 8, 0.3, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 124, color: C.text, letterSpacing: -4, lineHeight: 1.05 }}>Koreyscha</div>
        </Mask>
        <Mask p={io(f, 3, 11, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 124, letterSpacing: -4, lineHeight: 1.12, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>ismingiz</div>
        </Mask>
        <Mask p={io(f, T(1.64), T(1.64) + 10, 0, 1)} style={{ marginTop: 26 }}>
          <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 56, color: C.text }}>qanday bo‘lardi? 🇰🇷</div>
        </Mask>
      </div>
    </AbsoluteFill>
  );
};

// ---------- 2) «To'xtating» ----------
const Pause: React.FC<{ f: number }> = ({ f }) => {
  const a = T(3.1);
  const leave = io(f, T(5.15), T(5.15) + 8, 0, 1);
  const pressF = T(3.75);
  const press = f >= pressF && f < pressF + 6 ? Math.sin(((f - pressF) / 6) * Math.PI) : 0;
  const pulse = f >= pressF ? io(f, pressF, pressF + 14, 0, 1) : 0;
  const cx = io(f, a, pressF - 1, 900, 560), cy = io(f, a, pressF - 1, 1500, 790);
  const calc = io(f, T(4.3), T(4.3) + 10, 0, 1);
  return (
    <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', opacity: 1 - leave, transform: `scale(${1 + (f - a) * 0.0012}) translateY(${-leave * 80}px)` }}>
      <div style={{
        ...Glass, width: 300, height: 300, borderRadius: 150, display: 'flex', alignItems: 'center', justifyContent: 'center',
        transform: `scale(${io(f, a, a + 10, 0.5, 1) * (1 - press * 0.05)})`, opacity: io(f, a, a + 8, 0, 1),
        background: `radial-gradient(circle at 50% 40%, rgba(255,143,208,${0.3 + pulse * 0.4}), rgba(18,21,58,.7) 70%)`,
        boxShadow: `0 0 ${40 + pulse * 90}px rgba(255,143,208,${0.25 + pulse * 0.35})`,
      }}>
        <div style={{ display: 'flex', gap: 38 }}>
          <div style={{ width: 44, height: 130, borderRadius: 14, background: C.text }} />
          <div style={{ width: 44, height: 130, borderRadius: 14, background: C.text }} />
        </div>
      </div>
      <Mask p={io(f, a + 4, a + 14, 0, 1)} style={{ marginTop: 80 }}>
        <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 96, color: C.text, letterSpacing: -3 }}>To‘xtating!</div>
      </Mask>
      <div style={{ display: 'flex', gap: 24, marginTop: 40, opacity: calc, transform: `translateY(${(1 - calc) * 30}px)` }}>
        {['Yil', 'Oy', 'Kun'].map((w, i) => (
          <div key={w} style={{ ...Glass, borderRadius: 40, padding: '18px 38px', fontFamily: ON, fontWeight: 700, fontSize: 44, color: i === 1 ? C.pink : C.text }}>{w}</div>
        ))}
      </div>
      <Cursor x={cx} y={cy} press={press} o={io(f, a, a + 6, 0, 1) * (1 - io(f, T(4.6), T(4.6) + 6, 0, 1))} />
    </AbsoluteFill>
  );
};

// ---------- 3) uch qadam: jadval ----------
const STEPS = [
  { from: 5.2, to: 8.45, title: 'Yil oxirgi raqami', sub: 'familiyangiz', cells: YEAR, cols: 2 },
  { from: 8.45, to: 11.2, title: 'Tug‘ilgan oy', sub: 'ismingiz boshi', cells: MONTH, cols: 3 },
  { from: 11.2, to: 15.0, title: 'Kun oxirgi raqami', sub: 'ismingiz oxiri', cells: DAY, cols: 2 },
];

const Progress: React.FC<{ f: number }> = ({ f }) => {
  const active = STEPS.findIndex((s) => f >= T(s.from) && f < T(s.to));
  const o = io(f, T(5.2), T(5.2) + 8, 0, 1) * (1 - io(f, T(15.0), T(15.0) + 6, 0, 1));
  return (
    <div style={{ position: 'absolute', top: 150, width: '100%', display: 'flex', justifyContent: 'center', gap: 18, opacity: o }}>
      {['Familiya', 'Ism boshi', 'Ism oxiri'].map((w, i) => {
        const on = i === active;
        const done = i < active;
        return (
          <div key={w} style={{
            ...Glass, borderRadius: 40, padding: '14px 28px', display: 'flex', alignItems: 'center', gap: 14,
            fontFamily: ON, fontWeight: 700, fontSize: 32, color: on ? C.text : 'rgba(238,240,255,.5)',
            background: on ? 'linear-gradient(120deg, rgba(123,92,240,.55), rgba(224,71,158,.45))' : Glass.background,
          }}>
            <span style={{ width: 18, height: 18, borderRadius: 9, background: on ? C.pink : done ? C.vio : 'rgba(238,240,255,.25)' }} />
            {w}
          </div>
        );
      })}
    </div>
  );
};

const Step: React.FC<{ f: number; i: number }> = ({ f, i }) => {
  const { fps } = useVideoConfig();
  const s = STEPS[i];
  const a = T(s.from), z = T(s.to);
  const leave = io(f, z - 2, z + 7, 0, 1);
  const cols = s.cols, n = s.cells.length, rows = Math.ceil(n / cols);
  const GAP = 22, W = cols === 2 ? 450 : 306, H = cols === 2 ? 190 : 230;
  const x0 = (1080 - (W * cols + GAP * (cols - 1))) / 2;
  const y0 = 560;
  return (
    <AbsoluteFill style={{ transform: `scale(${1 + (f - a) * 0.0005})` }}>
      <div style={{ position: 'absolute', top: 290, width: '100%', textAlign: 'center', opacity: 1 - leave }}>
        <Mask p={io(f, a, a + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 76, color: C.text, letterSpacing: -2 }}>{s.title}</div>
        </Mask>
        <Mask p={io(f, a + 4, a + 14, 0, 1)}>
          <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 52, marginTop: 6, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>= {s.sub}</div>
        </Mask>
      </div>
      {s.cells.map((c, j) => {
        const col = j % cols, row = Math.floor(j / cols);
        const sp = spring({ frame: f - a - 3 - j * 1.5, fps, config: { damping: 200, stiffness: 130 } });
        const out = io(f, z - 4 + (j % 4), z + 5 + (j % 4), 0, 1);
        return (
          <div key={j} style={{
            ...Glass, position: 'absolute', left: x0 + col * (W + GAP), top: y0 + row * (H + GAP), width: W, height: H, borderRadius: 32,
            display: 'flex', alignItems: 'center', justifyContent: cols === 2 ? 'space-between' : 'center', flexDirection: cols === 2 ? 'row' : 'column',
            padding: cols === 2 ? '0 36px' : 0, gap: cols === 2 ? 0 : 2,
            opacity: sp * (1 - out),
            transform: `perspective(1200px) translateY(${(1 - sp) * 150 - out * 60}px) rotateX(${(1 - sp) * 40}deg) rotateY(${out * -50}deg)`,
          }}>
            <div style={{ fontFamily: cols === 2 ? UB : ON, fontWeight: cols === 2 ? 900 : 700, fontSize: cols === 2 ? 64 : 30, color: C.vio, minWidth: cols === 2 ? 70 : 0 }}>{c.k}</div>
            <div style={{ fontFamily: KR, fontWeight: 900, fontSize: cols === 2 ? 92 : 80, color: C.text, lineHeight: 1.1 }}>{c.h}</div>
            <div style={{ fontFamily: ON, fontWeight: 700, fontSize: cols === 2 ? 44 : 32, color: C.pink, minWidth: cols === 2 ? 110 : 0, textAlign: 'right' }}>{c.r}</div>
          </div>
        );
      })}
      {rows > 0 && null}
    </AbsoluteFill>
  );
};

// ---------- 4) misol: 2004 · Mart · 17 → 정지호 ----------
const EX = [
  { at: 16.28, k: '2004', h: '정', r: 'Jong' },
  { at: 17.36, k: 'Mart', h: '지', r: 'Ji' },
  { at: 18.04, k: '17', h: '호', r: 'Xo' },
];
const Example: React.FC<{ f: number }> = ({ f }) => {
  const { fps } = useVideoConfig();
  const a = T(15.0);
  const leave = io(f, T(20.15), T(20.15) + 8, 0, 1);
  const merge = io(f, T(19.12), T(19.12) + 12, 0, 1);
  const glow = spring({ frame: f - T(19.12), fps, config: { damping: 200, stiffness: 120 } });
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave, transform: `scale(${1 + (f - a) * 0.0007 + leave * 0.15})` }}>
      <div style={{ position: 'absolute', top: 330, width: '100%', textAlign: 'center' }}>
        <Mask p={io(f, a, a + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 92, color: C.text, letterSpacing: -3 }}>Masalan</div>
        </Mask>
      </div>
      {EX.map((e, i) => {
        const p = spring({ frame: f - T(e.at), fps, config: { damping: 200, stiffness: 140 } });
        const slot = io(f, a + 6 + i * 3, a + 16 + i * 3, 0, 1);
        const x = 540 + (i - 1) * (320 - merge * 100);
        const y = 900 + merge * 180;
        return (
          <div key={i} style={{ position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%)`, opacity: slot, textAlign: 'center' }}>
            <div style={{
              ...Glass, width: 280, borderRadius: 36, padding: '22px 0', opacity: 1 - merge,
              fontFamily: ON, fontWeight: 700, fontSize: 50, color: C.vio, marginBottom: 20 - merge * 80,
              border: p > 0.5 ? '3px solid rgba(255,143,208,.8)' : Glass.border,
            }}>{p > 0.02 ? e.k : ['Yil', 'Oy', 'Kun'][i]}</div>
            <div style={{ position: 'relative', height: 200 }}>
              <div style={{ position: 'absolute', inset: 0, fontFamily: UB, fontWeight: 900, fontSize: 150, color: 'rgba(238,240,255,.25)', opacity: 1 - p, lineHeight: 1.2 }}>?</div>
              <div style={{ fontFamily: KR, fontWeight: 900, fontSize: 170 + merge * 30, color: C.text, lineHeight: 1, opacity: p, transform: `scale(${0.5 + p * 0.5})` }}>{e.h}</div>
            </div>
          </div>
        );
      })}
      <div style={{
        position: 'absolute', top: 1320, width: '100%', textAlign: 'center', opacity: glow,
        transform: `translateY(${(1 - glow) * 50}px)`,
      }}>
        <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 112, letterSpacing: -3, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>Jong Ji Xo</div>
      </div>
      {/* birlashganda orqasidagi nur */}
      <div style={{
        position: 'absolute', left: 540, top: 1080, width: 900, height: 420, transform: 'translate(-50%,-50%)', borderRadius: 300,
        background: 'radial-gradient(ellipse, rgba(255,143,208,.35), transparent 65%)', opacity: glow * 0.9, zIndex: -1,
      }} />
    </AbsoluteFill>
  );
};

// ---------- 5) izoh chaqirig'i ----------
const COMMENT = '박민준 — Pak Min Jun';
const Comment: React.FC<{ f: number }> = ({ f }) => {
  const a = T(20.2);
  const leave = io(f, T(22.6), T(22.6) + 8, 0, 1);
  const typed = Math.max(0, Math.min(COMMENT.length, Math.floor((f - T(20.9)) / 1.5)));
  const sendF = T(22.05);
  const press = f >= sendF && f < sendF + 6 ? Math.sin(((f - sendF) / 6) * Math.PI) : 0;
  const sent = io(f, sendF + 3, sendF + 12, 0, 1);
  const cx = io(f, T(21.4), T(22.0), 700, 902), cy = io(f, T(21.4), T(22.0), 1500, 1110);
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave, transform: `scale(${1 + (f - a) * 0.0009}) translateY(${-leave * 60}px)` }}>
      <div style={{ marginTop: 480, textAlign: 'center' }}>
        <Mask p={io(f, a, a + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 108, color: C.text, letterSpacing: -3, lineHeight: 1.05 }}>Sizniki</div>
        </Mask>
        <Mask p={io(f, a + 4, a + 14, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 108, letterSpacing: -3, lineHeight: 1.15, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>qanday? 👇</div>
        </Mask>
      </div>
      <div style={{
        ...Glass, position: 'absolute', top: 1040, left: 80, right: 80, height: 140, borderRadius: 70, display: 'flex', alignItems: 'center',
        padding: '0 30px 0 46px', opacity: io(f, T(20.6), T(20.6) + 8, 0, 1), transform: `translateY(${(1 - io(f, T(20.6), T(20.6) + 10, 0, 1)) * 60}px)`,
      }}>
        <span style={{ flex: 1, fontFamily: typed ? KR : ON, fontWeight: 700, fontSize: 44, color: typed ? C.text : 'rgba(238,240,255,.45)', whiteSpace: 'nowrap', overflow: 'hidden' }}>
          {typed ? COMMENT.slice(0, typed) : 'Izoh qoldiring…'}
          {typed > 0 && typed < COMMENT.length && Math.floor(f / 8) % 2 === 0 ? '|' : ''}
        </span>
        <div style={{ width: 96, height: 96, borderRadius: 48, background: GRAD, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${1 - press * 0.05})` }}>
          <svg width="44" height="44" viewBox="0 0 24 24"><path d="M3 11l18-8-8 18-2-7z" fill="#fff" /></svg>
        </div>
      </div>
      <div style={{
        ...Glass, position: 'absolute', top: 1260, left: 80, borderRadius: 36, padding: '26px 40px', display: 'flex', gap: 22, alignItems: 'center',
        opacity: sent, transform: `translateY(${(1 - sent) * 40}px)`,
      }}>
        <div style={{ width: 70, height: 70, borderRadius: 35, background: GRAD }} />
        <div>
          <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 30, color: C.vio }}>siz · hozir</div>
          <div style={{ fontFamily: KR, fontWeight: 700, fontSize: 42, color: C.text }}>{COMMENT}</div>
        </div>
      </div>
      <Cursor x={cx} y={cy} press={press} o={io(f, T(21.3), T(21.3) + 6, 0, 1)} />
    </AbsoluteFill>
  );
};

// ---------- 6) yakun ----------
const OUTRO = T(22.6);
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
      <Mask p={io(f, T(23.6), T(23.6) + 10, 0, 1)} style={{ marginTop: 18 }}>
        <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 58, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>Koreys tili — o‘yin kabi</div>
      </Mask>
      <div style={{ ...Glass, marginTop: 90, borderRadius: 60, padding: '26px 50px', opacity: io(f, T(24.3), T(24.3) + 10, 0, 1) }}>
        <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.text }}>Bepul — havola profilda</span>
      </div>
    </AbsoluteFill>
  );
};

export const Ismim: React.FC = () => {
  const f = useCurrentFrame();
  const [h] = useState(() => delayRender('shriftlar'));
  useEffect(() => {
    const kr = [...YEAR, ...MONTH, ...DAY].map((c) => c.h).join('') + ORBIT.join('') + '이름박민준ㅁㅇㅅㄹㅎㄱ';
    Promise.all([
      document.fonts.load('900 100px "Noto Sans KR"', kr),
      document.fonts.load('700 40px "Noto Sans KR"', kr),
      document.fonts.load('900 100px Unbounded', "Koreyscha ismingiz To‘xtating! Masalan Sizniki qanday? Jong Ji Xo Go Topic Yil oxirgi raqami 0123456789"),
      document.fonts.load('700 40px Onest', "qanday bo‘lardi? Yil Oy Kun Familiya Yanvar Kim"),
    ]).then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Aurora f={f} hero={f < T(3.1) ? 1 : 0.3} />
      <FloatingJamo f={f} dim={f >= OUTRO ? 0.4 : 0.8} />
      {f < T(3.0) + 9 && <Hook f={f} />}
      {win(f, T(3.1), T(5.15) + 9) && <Pause f={f} />}
      <Progress f={f} />
      {STEPS.map((s, i) => win(f, T(s.from), T(s.to) + 10) && <Step key={i} f={f} i={i} />)}
      {win(f, T(15.0), T(20.15) + 9) && <Example f={f} />}
      {win(f, T(20.2), T(22.6) + 9) && <Comment f={f} />}
      {f >= OUTRO && <Outro f={f} />}
    </AbsoluteFill>
  );
};
