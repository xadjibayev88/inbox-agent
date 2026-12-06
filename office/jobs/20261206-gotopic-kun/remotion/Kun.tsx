// Go Topic reel: «Tug'ilgan kuningiz — koreyscha laqabingiz» — MOTION.md bo'yicha.
// Kanaldagi eng ko'p ko'rilgan reel'lar (Koreyscha ismingiz 93k, TO'XTANG 42k) formulasi: shaxsiy savol + to'xtatish + izoh.
// Vaqtlar ElevenLabs (Yusufxon) so'z vaqtlaridan; ovoz 0.1 s kechikib qo'yiladi.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, continueRender, delayRender, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { Background, C, Cursor, FloatingJamo, GRAD, Glass, KR, Mask, ON, UB, io } from './Ism';

export const KUN_DURATION = 504; // 16.8 s
const D = 3;
const T = (s: number) => Math.round(s * 30) + D;

export const DAYS: [string, string][] = [
  ['햇살', 'quyosh nuri'], ['별', 'yulduz'], ['천사', 'farishta'], ['보물', 'xazina'], ['꽃', 'gul'],
  ['호랑이', "yo'lbars"], ['행운', 'omad'], ['바다', 'dengiz'], ['달', 'oy'], ['영웅', 'qahramon'],
  ['무지개', 'kamalak'], ['사탕', 'konfet'], ['토끼', 'quyoncha'], ['하늘', 'osmon'], ['천재', 'daho'],
  ['봄', 'bahor'], ['불꽃', 'uchqun'], ['고양이', 'mushukcha'], ['진주', 'marvarid'], ['꿈', 'orzu'],
  ['바람', 'shamol'], ['곰돌이', 'ayiqcha'], ['별빛', 'yulduz nuri'], ['비타민', 'vitamin'], ['여우', 'tulki'],
  ['보석', 'javohir'], ['구름', 'bulut'], ['마법사', 'sehrgar'], ['사자', 'sher'], ['첫눈', 'birinchi qor'],
  ['기적', "mo'jiza"],
];
// Ovoz shu kunlarni aytganda karta yonadi (indeks: kun-1)
const CALLS: Record<number, [number, number]> = { 0: [5.0, 6.95], 14: [7.1, 9.0], 28: [9.05, 11.2] };

// ---------- 1) ilmoq ----------
const Hook: React.FC<{ f: number }> = ({ f }) => {
  const leave = io(f, T(4.05), T(4.05) + 9, 0, 1);
  const punch = io(f, 0, 12, 1.3, 1);
  const ring = io(f, T(1.9), T(1.9) + 14, 0, 1);
  const ringWords = DAYS.filter((_, i) => i % 3 === 0);
  return (
    <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', opacity: 1 - leave, transform: `scale(${1 + f * 0.0012 + leave * 0.25})` }}>
      {ringWords.map(([k], i) => {
        const a = (i / ringWords.length) * Math.PI * 2 + f * 0.012;
        const rx = 420 * ring, ry = 660 * ring;
        const side = Math.min(1, Math.abs(Math.sin(a)) / 0.45); // gorizontal yonlarda xira — sarlavhani yopmasin
        return (
          <span key={i} style={{
            position: 'absolute', left: 540 + Math.cos(a) * rx, top: 960 + Math.sin(a) * ry, transform: 'translate(-50%,-50%)',
            fontFamily: KR, fontWeight: 900, fontSize: 54, color: i % 3 === 0 ? C.pink : C.vio, opacity: ring * side * (0.6 + 0.4 * Math.sin(a + 1)), whiteSpace: 'nowrap',
          }}>{k}</span>
        );
      })}
      <div style={{ transform: `scale(${punch})`, textAlign: 'center' }}>
        <Mask p={io(f, 0, 8, 0.3, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 118, color: C.text, letterSpacing: -3, lineHeight: 1.05 }}>Tug‘ilgan</div>
        </Mask>
        <Mask p={io(f, 3, 11, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 118, letterSpacing: -3, lineHeight: 1.1, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>kuningiz</div>
        </Mask>
        <Mask p={io(f, T(1.92), T(1.92) + 10, 0, 1)} style={{ marginTop: 34 }}>
          <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 54, color: C.text }}>= koreyscha laqabingiz 🐯</div>
        </Mask>
      </div>
    </AbsoluteFill>
  );
};

// ---------- 2) «To'xtating» + 31 kunlik kalendar ----------
const COLS = 5, CW = 188, CH = 162, GX = 14, GY = 14;
const GRID_X = (1080 - (CW * COLS + GX * (COLS - 1))) / 2, GRID_Y = 400;

const Grid: React.FC<{ f: number }> = ({ f }) => {
  const { fps } = useVideoConfig();
  const start = T(4.1);
  const leave = io(f, T(11.25), T(11.25) + 8, 0, 1);
  const push = 1 + Math.max(0, f - start) * 0.0004;
  const pillIn = io(f, T(4.1), T(4.1) + 10, 0, 1);
  const pillOut = io(f, T(5.3), T(5.3) + 8, 0, 1);
  const pressF = T(4.65);
  const press = f >= pressF && f < pressF + 6 ? Math.sin(((f - pressF) / 6) * Math.PI) : 0;
  const cx = io(f, T(4.1), T(4.6), 980, 600), cy = io(f, T(4.1), T(4.6), 1850, 1800);
  const anyOn = Object.values(CALLS).some(([a, b]) => f >= T(a) && f < T(b));
  return (
    <AbsoluteFill style={{ opacity: 1 - leave, transform: `scale(${push}) translateY(${-leave * 80}px)` }}>
      <div style={{ position: 'absolute', top: 230, width: '100%', textAlign: 'center' }}>
        <Mask p={io(f, start, start + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 80, color: C.text, letterSpacing: -2 }}>TO‘XTATING!</div>
        </Mask>
        <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 40, color: C.vio, marginTop: 10, opacity: io(f, start + 6, start + 16, 0, 1) }}>
          Kuningizni toping ⏸
        </div>
      </div>
      {DAYS.map(([k, u], i) => {
        const col = i % COLS, row = Math.floor(i / COLS);
        const s = spring({ frame: f - start - 3 - i, fps, config: { damping: 200, stiffness: 130 } });
        const call = CALLS[i];
        const on = call ? io(f, T(call[0]), T(call[0]) + 7, 0, 1) * (1 - io(f, T(call[1]), T(call[1]) + 6, 0, 1)) : 0;
        const dim = anyOn && on < 0.05 ? 0.38 : 1;
        // oxirgi qatordagi yolg'iz 31 markazda
        const left = i === 30 ? 540 - CW / 2 : GRID_X + col * (CW + GX);
        return (
          <div key={i} style={{
            ...Glass, position: 'absolute', left, top: GRID_Y + row * (CH + GY), width: CW, height: CH,
            borderRadius: 26, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 2,
            opacity: s * dim, zIndex: on > 0.01 ? 5 : 1,
            transformOrigin: col === 0 && i !== 30 ? 'left center' : col === COLS - 1 ? 'right center' : 'center',
            transform: `perspective(1200px) translateY(${(1 - s) * 140}px) rotateX(${(1 - s) * 35}deg) scale(${1 + on * 0.32})`,
            border: on > 0.01 ? `3px solid rgba(255,143,208,${0.4 + on * 0.6})` : Glass.border,
            boxShadow: on > 0.01 ? `0 0 ${70 * on}px rgba(255,143,208,.6), 0 30px 80px rgba(0,0,0,.4)` : Glass.boxShadow,
            background: on > 0.01 ? `rgba(18,21,58,${0.6 + on * 0.3})` : Glass.background,
          }}>
            <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 30, color: on > 0.5 ? C.pink : C.vio, lineHeight: 1 }}>{i + 1}</div>
            <div style={{ fontFamily: KR, fontWeight: 900, fontSize: k.length > 2 ? 44 : 50, color: C.text, whiteSpace: 'nowrap', lineHeight: 1.25 }}>{k}</div>
            <div style={{ fontFamily: ON, fontWeight: 600, fontSize: 26, color: C.text, opacity: 0.85, whiteSpace: 'nowrap' }}>{u}</div>
          </div>
        );
      })}
      <div style={{
        ...Glass, position: 'absolute', left: 540, top: 1730, width: 140, height: 140, marginLeft: -70, borderRadius: 70,
        display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: pillIn * (1 - pillOut),
        transform: `scale(${(0.6 + pillIn * 0.4) * (1 - press * 0.05)})`,
        background: `radial-gradient(circle at 50% 40%, rgba(255,143,208,${0.35 + press * 0.4}), rgba(18,21,58,.7) 70%)`,
      }}>
        <div style={{ display: 'flex', gap: 18 }}>
          <div style={{ width: 20, height: 62, borderRadius: 8, background: C.text }} />
          <div style={{ width: 20, height: 62, borderRadius: 8, background: C.text }} />
        </div>
      </div>
      <Cursor x={cx} y={cy} press={press} o={pillIn * (1 - pillOut)} />
    </AbsoluteFill>
  );
};

// ---------- 3) izoh chaqirig'i ----------
const COMMENT = '15 — 천재 😎';
const Comment: React.FC<{ f: number }> = ({ f }) => {
  const a = T(11.3);
  const leave = io(f, T(13.75), T(13.75) + 8, 0, 1);
  const typed = Math.max(0, Math.min(COMMENT.length, Math.floor((f - T(12.2)) / 2)));
  const sendF = T(13.2);
  const press = f >= sendF && f < sendF + 6 ? Math.sin(((f - sendF) / 6) * Math.PI) : 0;
  const sent = io(f, sendF + 3, sendF + 12, 0, 1);
  const cx = io(f, T(12.6), T(13.15), 700, 902), cy = io(f, T(12.6), T(13.15), 1500, 1110);
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave, transform: `scale(${1 + (f - a) * 0.0008}) translateY(${-leave * 60}px)` }}>
      <div style={{ marginTop: 470, textAlign: 'center' }}>
        <Mask p={io(f, a, a + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 100, color: C.text, letterSpacing: -3, lineHeight: 1.05 }}>Kuningizni</div>
        </Mask>
        <Mask p={io(f, a + 4, a + 14, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 100, letterSpacing: -3, lineHeight: 1.15, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>yozing 👇</div>
        </Mask>
      </div>
      <div style={{
        ...Glass, position: 'absolute', top: 1040, left: 90, right: 90, height: 140, borderRadius: 70, display: 'flex', alignItems: 'center',
        padding: '0 30px 0 50px', opacity: io(f, T(11.9), T(11.9) + 8, 0, 1), transform: `translateY(${(1 - io(f, T(11.9), T(11.9) + 10, 0, 1)) * 60}px)`,
      }}>
        <span style={{ flex: 1, fontFamily: typed ? KR : ON, fontWeight: 700, fontSize: 46, color: typed ? C.text : 'rgba(238,240,255,.45)', whiteSpace: 'nowrap' }}>
          {typed ? COMMENT.slice(0, typed) : 'Izoh qoldiring…'}
          {typed > 0 && typed < COMMENT.length && Math.floor(f / 8) % 2 === 0 ? '|' : ''}
        </span>
        <div style={{ width: 96, height: 96, borderRadius: 48, background: GRAD, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${1 - press * 0.05})` }}>
          <svg width="44" height="44" viewBox="0 0 24 24"><path d="M3 11l18-8-8 18-2-7z" fill="#fff" /></svg>
        </div>
      </div>
      <div style={{
        ...Glass, position: 'absolute', top: 1260, left: 90, borderRadius: 36, padding: '26px 40px', display: 'flex', gap: 22, alignItems: 'center',
        opacity: sent, transform: `translateY(${(1 - sent) * 40}px)`,
      }}>
        <div style={{ width: 70, height: 70, borderRadius: 35, background: GRAD }} />
        <div>
          <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 30, color: C.vio }}>siz · hozir</div>
          <div style={{ fontFamily: KR, fontWeight: 700, fontSize: 42, color: C.text }}>{COMMENT}</div>
        </div>
      </div>
      <Cursor x={cx} y={cy} press={press} o={io(f, T(12.5), T(12.5) + 6, 0, 1)} />
    </AbsoluteFill>
  );
};

// ---------- 4) yakun ----------
const OUTRO = T(13.8);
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
      <Mask p={io(f, T(14.6), T(14.6) + 10, 0, 1)} style={{ marginTop: 18 }}>
        <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 58, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>Koreys tili — o‘yin kabi</div>
      </Mask>
      <div style={{ ...Glass, marginTop: 90, borderRadius: 60, padding: '26px 50px', opacity: io(f, T(15.2), T(15.2) + 10, 0, 1) }}>
        <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.text }}>Bepul — havola profilda</span>
      </div>
    </AbsoluteFill>
  );
};

export const Kun: React.FC = () => {
  const f = useCurrentFrame();
  const [h] = useState(() => delayRender('shriftlar'));
  useEffect(() => {
    Promise.all([
      document.fonts.load('900 100px "Noto Sans KR"', DAYS.map((d) => d[0]).join('')),
      document.fonts.load('700 40px "Noto Sans KR"', '천재 15 —'),
      document.fonts.load('900 100px Unbounded', 'Tug‘ilgan kuningiz TO‘XTATING! Kuningizni yozing Go Topic'),
      document.fonts.load('700 40px Onest', '= koreyscha laqabingiz 1234567890'),
      document.fonts.load('600 22px Onest', "quyosh nuri yo'lbars mo'jiza"),
    ]).then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Background f={f} />
      <FloatingJamo f={f} dim={f >= OUTRO ? 0.4 : 1} />
      {f < T(4.05) + 10 && <Hook f={f} />}
      {f >= T(4.05) && f < T(11.25) + 10 && <Grid f={f} />}
      {f >= T(11.25) && f < T(13.75) + 10 && <Comment f={f} />}
      {f >= OUTRO && <Outro f={f} />}
    </AbsoluteFill>
  );
};
