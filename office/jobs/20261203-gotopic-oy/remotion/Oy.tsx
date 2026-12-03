// Go Topic reel: «Tug'ilgan oyingiz — K-dramada sizga aytiladigan gap» — MOTION.md bo'yicha.
// Eng ko'p ko'rilgan ikki reel (K-pop so'zlari 5.8k, tug'ilgan oy 5.8k) g'oyasini birlashtiradi.
// Vaqtlar ElevenLabs (Yusufxon) ovozining so'z vaqtlaridan (voice.words.json), ovoz 0.1 s kechikib qo'yiladi.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, continueRender, delayRender, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { Background, C, Cursor, FloatingJamo, GRAD, Glass, KR, Mask, ON, UB, io } from './Ism';

export const OY_DURATION = 648; // 21.6 s
const D = 3;
const T = (s: number) => Math.round(s * 30) + D;

const MONTHS = [
  { m: 'Yanvar', k: '보고 싶어', u: "sog'indim" },
  { m: 'Fevral', k: '사랑해', u: 'seni sevaman' },
  { m: 'Mart', k: '괜찮아', u: 'hammasi joyida' },
  { m: 'Aprel', k: '고마워', u: 'rahmat' },
  { m: 'May', k: '대박', u: "zo'r!" },
  { m: 'Iyun', k: '화이팅', u: 'sen uddalaysan' },
  { m: 'Iyul', k: '최고야', u: "sen eng zo'rsan" },
  { m: 'Avgust', k: '너무 예뻐', u: 'juda chiroylisan' },
  { m: 'Sentabr', k: '같이 가자', u: 'birga ketaylik' },
  { m: 'Oktabr', k: '진짜?', u: 'rostdanmi?' },
  { m: 'Noyabr', k: '잘 자', u: 'yaxshi uxla' },
  { m: 'Dekabr', k: '행복해', u: 'baxtliman' },
];
// Ovoz shu oylarni aytganda karta yonadi
const CALLS: Record<number, [number, number]> = { 0: [7.36, 9.3], 5: [9.36, 11.5], 11: [11.6, 13.5] };

// ---------- 1) ilmoq: «Tug'ilgan oyingiz» + halqa ----------
const Hook: React.FC<{ f: number }> = ({ f }) => {
  const leave = io(f, T(4.6), T(4.6) + 9, 0, 1);
  const punch = io(f, 0, 12, 1.3, 1);
  const ring = io(f, T(1.9), T(1.9) + 14, 0, 1);
  return (
    <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', opacity: 1 - leave, transform: `scale(${1 + f * 0.0012 + leave * 0.25})` }}>
      {/* halqa: K-drama gaplari sarlavha atrofida aylanadi */}
      {MONTHS.map((x, i) => {
        const a = (i / 12) * Math.PI * 2 + f * 0.012;
        const r = 340 * ring;
        return (
          <span key={i} style={{
            position: 'absolute', left: 540 + Math.cos(a) * r, top: 960 + Math.sin(a) * r * 1.25, transform: 'translate(-50%,-50%)',
            fontFamily: KR, fontWeight: 900, fontSize: 52, color: i % 3 === 0 ? C.pink : C.vio, opacity: ring * (0.55 + 0.45 * Math.sin(a + 1)),
            whiteSpace: 'nowrap',
          }}>{x.k}</span>
        );
      })}
      <div style={{ transform: `scale(${punch})`, textAlign: 'center' }}>
        <Mask p={io(f, 0, 8, 0.3, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 118, color: C.text, letterSpacing: -3, lineHeight: 1.05 }}>Tug‘ilgan</div>
        </Mask>
        <Mask p={io(f, 3, 11, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 118, letterSpacing: -3, lineHeight: 1.1, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>oyingiz</div>
        </Mask>
        <Mask p={io(f, T(1.92), T(1.92) + 10, 0, 1)} style={{ marginTop: 34 }}>
          <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 52, color: C.text }}>= K-dramadagi gapingiz 💌</div>
        </Mask>
      </div>
    </AbsoluteFill>
  );
};

// ---------- 2) «To'xtating» shisha tugma + 12 oylik kartalar ----------
const CARD_W = 316, CARD_H = 236, GAP = 22;
const GRID_X = (1080 - (CARD_W * 3 + GAP * 2)) / 2, GRID_Y = 500;

const Grid: React.FC<{ f: number }> = ({ f }) => {
  const { fps } = useVideoConfig();
  const start = T(4.7);
  const leave = io(f, T(13.5), T(13.5) + 8, 0, 1);
  const push = 1 + Math.max(0, f - start) * 0.0004;
  // shisha «pauza» tugmasi: kursor bosadi
  const pillIn = io(f, T(4.68), T(4.68) + 10, 0, 1);
  const pillOut = io(f, T(6.1), T(6.1) + 8, 0, 1);
  const pressF = T(5.3);
  const press = f >= pressF && f < pressF + 6 ? Math.sin(((f - pressF) / 6) * Math.PI) : 0;
  const cx = io(f, T(4.7), T(5.25), 980, 600), cy = io(f, T(4.7), T(5.25), 1700, 1730);
  return (
    <AbsoluteFill style={{ opacity: 1 - leave, transform: `scale(${push}) translateY(${-leave * 80}px)` }}>
      <div style={{ position: 'absolute', top: 280, width: '100%', textAlign: 'center' }}>
        <Mask p={io(f, start, start + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 84, color: C.text, letterSpacing: -2 }}>Oyingizni toping</div>
        </Mask>
        <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 40, color: C.vio, marginTop: 10, opacity: io(f, start + 6, start + 16, 0, 1) }}>
          Videoni to‘xtating ⏸
        </div>
      </div>
      {MONTHS.map((x, i) => {
        const col = i % 3, row = Math.floor(i / 3);
        const s = spring({ frame: f - start - 4 - i * 2, fps, config: { damping: 200, stiffness: 120 } });
        const call = CALLS[i];
        const on = call ? io(f, T(call[0]), T(call[0]) + 7, 0, 1) * (1 - io(f, T(call[1]), T(call[1]) + 6, 0, 1)) : 0;
        const anyOn = Object.values(CALLS).some(([a, b]) => f >= T(a) && f < T(b));
        const dim = anyOn && on < 0.05 ? 0.42 : 1;
        return (
          <div key={i} style={{
            ...Glass, position: 'absolute', left: GRID_X + col * (CARD_W + GAP), top: GRID_Y + row * (CARD_H + GAP), width: CARD_W, height: CARD_H,
            borderRadius: 32, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 6,
            opacity: s * dim, zIndex: on > 0.01 ? 5 : 1,
            transform: `perspective(1200px) translateY(${(1 - s) * 160}px) rotateX(${(1 - s) * 35}deg) scale(${1 + on * 0.16})`,
            border: on > 0.01 ? `3px solid rgba(255,143,208,${0.4 + on * 0.6})` : Glass.border,
            boxShadow: on > 0.01 ? `0 0 ${60 * on}px rgba(255,143,208,.55), 0 30px 80px rgba(0,0,0,.35)` : Glass.boxShadow,
          }}>
            <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 30, color: on > 0.5 ? C.pink : C.vio }}>{x.m}</div>
            <div style={{ fontFamily: KR, fontWeight: 900, fontSize: x.k.length > 4 ? 52 : 60, color: C.text, whiteSpace: 'nowrap' }}>{x.k}</div>
            <div style={{ fontFamily: ON, fontWeight: 500, fontSize: 28, color: C.text, opacity: 0.85, whiteSpace: 'nowrap' }}>{x.u}</div>
          </div>
        );
      })}
      {/* pauza tugmasi */}
      <div style={{
        ...Glass, position: 'absolute', left: 540, top: 1660, width: 140, height: 140, marginLeft: -70, borderRadius: 70,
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

// ---------- 3) izoh chaqirig'i: kursor izoh yozadi ----------
const COMMENT = 'Iyun — 화이팅! 💪';
const Comment: React.FC<{ f: number }> = ({ f }) => {
  const a = T(13.55);
  const leave = io(f, T(16.5), T(16.5) + 8, 0, 1);
  const typed = Math.max(0, Math.min(COMMENT.length, Math.floor((f - T(15.0)) / 2)));
  const sendF = T(16.1);
  const press = f >= sendF && f < sendF + 6 ? Math.sin(((f - sendF) / 6) * Math.PI) : 0;
  const sent = io(f, sendF + 3, sendF + 12, 0, 1);
  const cx = io(f, T(15.5), T(16.05), 700, 902), cy = io(f, T(15.5), T(16.05), 1500, 1110);
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave, transform: `scale(${1 + (f - a) * 0.0008}) translateY(${-leave * 60}px)` }}>
      <div style={{ marginTop: 470, textAlign: 'center' }}>
        <Mask p={io(f, a, a + 10, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 100, color: C.text, letterSpacing: -3, lineHeight: 1.05 }}>Sizga qaysi</div>
        </Mask>
        <Mask p={io(f, a + 4, a + 14, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 100, letterSpacing: -3, lineHeight: 1.15, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>gap tushdi?</div>
        </Mask>
      </div>
      {/* izoh maydoni */}
      <div style={{
        ...Glass, position: 'absolute', top: 1040, left: 90, right: 90, height: 140, borderRadius: 70, display: 'flex', alignItems: 'center',
        padding: '0 30px 0 50px', opacity: io(f, T(15.04), T(15.04) + 8, 0, 1), transform: `translateY(${(1 - io(f, T(15.04), T(15.04) + 10, 0, 1)) * 60}px)`,
      }}>
        <span style={{ flex: 1, fontFamily: typed ? KR : ON, fontWeight: 700, fontSize: 46, color: typed ? C.text : 'rgba(238,240,255,.45)', whiteSpace: 'nowrap' }}>
          {typed ? COMMENT.slice(0, typed) : 'Izoh qoldiring…'}
          {typed > 0 && typed < COMMENT.length && Math.floor(f / 8) % 2 === 0 ? '|' : ''}
        </span>
        <div style={{ width: 96, height: 96, borderRadius: 48, background: GRAD, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${1 - press * 0.05})` }}>
          <svg width="44" height="44" viewBox="0 0 24 24"><path d="M3 11l18-8-8 18-2-7z" fill="#fff" /></svg>
        </div>
      </div>
      {/* yuborilgan izoh pufagi */}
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
      <Cursor x={cx} y={cy} press={press} o={io(f, T(15.4), T(15.4) + 6, 0, 1)} />
    </AbsoluteFill>
  );
};

// ---------- 4) yakun: logo ----------
const OUTRO = T(16.55);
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
      <Mask p={io(f, T(18.4), T(18.4) + 10, 0, 1)} style={{ marginTop: 18 }}>
        <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 58, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>Koreys tili — o‘yin kabi</div>
      </Mask>
      <div style={{ ...Glass, marginTop: 90, borderRadius: 60, padding: '26px 50px', opacity: io(f, T(19.2), T(19.2) + 10, 0, 1) }}>
        <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.text }}>Bepul — havola profilda</span>
      </div>
    </AbsoluteFill>
  );
};

export const Oy: React.FC = () => {
  const f = useCurrentFrame();
  const [h] = useState(() => delayRender('shriftlar'));
  useEffect(() => {
    Promise.all([
      document.fonts.load('900 100px "Noto Sans KR"', MONTHS.map((m) => m.k).join('') + 'ㅁㅇㅅㄹㅎㄱ'),
      document.fonts.load('700 40px "Noto Sans KR"', '화이팅'),
      document.fonts.load('900 100px Unbounded', "Tug‘ilgan oyingiz toping Sizga qaysi gap tushdi? Go Topic"),
      document.fonts.load('700 40px Onest', 'Yanvar Fevral = K-dramadagi'),
      document.fonts.load('500 40px Onest', "sog'indim"),
    ]).then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Background f={f} />
      <FloatingJamo f={f} dim={f >= OUTRO ? 0.4 : 1} />
      {f < T(4.6) + 10 && <Hook f={f} />}
      {f >= T(4.6) && f < T(13.5) + 10 && <Grid f={f} />}
      {f >= T(13.5) && f < T(16.5) + 10 && <Comment f={f} />}
      {f >= OUTRO && <Outro f={f} />}
    </AbsoluteFill>
  );
};
