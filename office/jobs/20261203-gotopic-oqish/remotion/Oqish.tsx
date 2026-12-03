// Go Topic viktorina reeli: «Koreyscha bilmasangiz ham, buni o'qiy olasiz!» — 4 ta so'z (3-2-1 → javob), 5-chisi izohga.
// Vaqtlar Yusufxon ovozidan (voice.words.json), har javobdan oldin 1.5 s jimlik qo'shilgan (voice_gap.mp3). Ovoz 0.1 s kechikadi.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, continueRender, delayRender, Easing, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { Background, C, FloatingJamo, Glass, GRAD, io, KR, Mask, ON, UB } from './Ism';

export const OQ_DURATION = 780; // 26 s
const CUTS = [4.1, 5.92, 7.58, 9.74, 14.1];
const G = 1.5;
const nt = (t: number) => t + G * CUTS.filter((c) => c <= t + 1e-6).length; // ovoz vaqti → yangi vaqt
const F = (s: number) => Math.round(s * 30) + 3;

const ROUNDS = [
  { ko: '커피', syl: ['keo', 'pi'], uz: 'Kofe', show: 3.17, cut: 4.1, rev: 4.12 },
  { ko: '택시', syl: ['taek', 'si'], uz: 'Taksi', show: 4.96, cut: 5.92, rev: 6.0 },
  { ko: '바나나', syl: ['ba', 'na', 'na'], uz: 'Banana', show: 6.8, cut: 7.58, rev: 7.64 },
  { ko: '컴퓨터', syl: ['keom', 'pyu', 'teo'], uz: 'Kompyuter', show: 8.6, cut: 9.74, rev: 9.8 },
].map((r) => ({ ...r, a: F(nt(r.show)), c: F(r.cut + G * CUTS.indexOf(r.cut)), r: F(nt(r.rev)) }));
const LAST = { a: F(nt(10.8)), c: F(14.1 + G * 4), end: F(nt(14.16)) };
const OUTRO = F(nt(14.16));

const Hook: React.FC<{ f: number }> = ({ f }) => {
  const words = [{ w: 'Koreyscha', t: 0 }, { w: 'bilmasangiz', t: 0.56 }, { w: 'ham', t: 1.32 }];
  const big = io(f, F(1.68) - 2, F(1.68) + 8, 0, 1);
  const leave = io(f, ROUNDS[0].a - 6, ROUNDS[0].a + 2, 0, 1);
  const punch = io(f, 0, 14, 1.3, 1);
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave, transform: `translateY(${-leave * 200}px)` }}>
      <div style={{
        position: 'absolute', top: 260, fontFamily: KR, fontWeight: 900, fontSize: 300, lineHeight: 1, background: GRAD,
        WebkitBackgroundClip: 'text', color: 'transparent', transform: `scale(${punch * (1 + f * 0.0015)})`,
      }}>커피?</div>
      <div style={{ position: 'absolute', top: 700, display: 'flex', gap: 22, flexWrap: 'wrap', justifyContent: 'center', width: 960 }}>
        {words.map((w) => (
          <Mask key={w.w} p={io(f, F(w.t) - 2, F(w.t) + 8, 0, 1)}>
            <div style={{ fontFamily: UB, fontWeight: 800, fontSize: 70, color: C.text }}>{w.w}</div>
          </Mask>
        ))}
      </div>
      <div style={{ position: 'absolute', top: 1000, textAlign: 'center' }}>
        <Mask p={big}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 112, lineHeight: 1.05, color: C.text, letterSpacing: -2 }}>
            buni <span style={{ background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>o‘qiy</span>
          </div>
        </Mask>
        <Mask p={io(f, F(2.4) - 2, F(2.4) + 8, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 112, color: C.text, letterSpacing: -2 }}>olasiz!</div>
        </Mask>
      </div>
    </AbsoluteFill>
  );
};

const Ring: React.FC<{ f: number; a: number; b: number }> = ({ f, a, b }) => {
  const p = interpolate(f, [a, b], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const n = Math.max(1, 3 - Math.floor(p * 3));
  const r = 86, per = 2 * Math.PI * r;
  const on = f >= a && f < b;
  const tick = (f - a) % 15;
  return (
    <div style={{ position: 'relative', width: 220, height: 220, opacity: on ? io(f, a, a + 4, 0, 1) : 0 }}>
      <svg width="220" height="220" style={{ position: 'absolute', transform: 'rotate(-90deg)' }}>
        <circle cx="110" cy="110" r={r} fill="rgba(18,21,58,.7)" stroke="rgba(255,255,255,.12)" strokeWidth="14" />
        <circle cx="110" cy="110" r={r} fill="none" stroke={C.pink} strokeWidth="14" strokeLinecap="round"
          strokeDasharray={per} strokeDashoffset={per * p} />
      </svg>
      <div style={{
        position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: UB,
        fontWeight: 900, fontSize: 104, color: C.text, transform: `scale(${1.15 - io(tick, 0, 8, 0, 0.15)})`,
      }}>{n}</div>
    </div>
  );
};

const Round: React.FC<{ f: number; i: number }> = ({ f, i }) => {
  const { fps } = useVideoConfig();
  const r = ROUNDS[i];
  const next = i < 3 ? ROUNDS[i + 1].a : LAST.a;
  const inn = spring({ frame: f - r.a, fps, config: { damping: 200, stiffness: 170 } });
  const rev = spring({ frame: f - r.r, fps, config: { damping: 200, stiffness: 190 } });
  const leave = io(f, next - 6, next + 1, 0, 1);
  const label = ['Birinchisi', 'Keyingisi', 'Bu-chi?', 'Qiyinroq'][i];
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave, transform: `translateX(${-leave * 300}px)` }}>
      <div style={{ position: 'absolute', top: 250, display: 'flex', gap: 14 }}>
        {[0, 1, 2, 3, 4].map((k) => (
          <div key={k} style={{ width: 96, height: 10, borderRadius: 6, background: k <= i ? GRAD : 'rgba(255,255,255,.14)' }} />
        ))}
      </div>
      <div style={{ position: 'absolute', top: 320 }}>
        <Mask p={io(f, r.a, r.a + 8, 0, 1)}>
          <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 48, color: C.vio }}>{`${i + 1}/5 · ${label}`}</div>
        </Mask>
      </div>
      <div style={{
        ...Glass, position: 'absolute', top: 440, width: 900, height: 560, borderRadius: 48, display: 'flex',
        flexDirection: 'column', alignItems: 'center', justifyContent: 'center', opacity: inn,
        transform: `perspective(1600px) rotateY(${(1 - inn) * -28}deg) scale(${0.8 + inn * 0.2 + (f - r.a) * 0.0006})`,
      }}>
        <div style={{ display: 'flex', gap: 10 }}>
          {[...r.ko].map((ch, k) => (
            <div key={k} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
              <span style={{ fontFamily: KR, fontWeight: 900, fontSize: r.ko.length > 2 ? 220 : 260, lineHeight: 1.1, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>{ch}</span>
              <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 46, color: C.text, opacity: rev, transform: `translateY(${(1 - rev) * 20}px)` }}>{r.syl[k]}</span>
            </div>
          ))}
        </div>
      </div>
      <div style={{ position: 'absolute', top: 1070, height: 240, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        {f < r.r ? <Ring f={f} a={r.c} b={r.r} /> : (
          <div style={{
            fontFamily: UB, fontWeight: 900, fontSize: r.uz.length > 6 ? 116 : 140, color: C.text, letterSpacing: -2,
            transform: `scale(${0.6 + rev * 0.4})`, opacity: rev, textShadow: '0 0 60px rgba(255,143,208,.55)',
          }}>{r.uz}!</div>
        )}
      </div>
    </AbsoluteFill>
  );
};

const Last: React.FC<{ f: number }> = ({ f }) => {
  const { fps } = useVideoConfig();
  const inn = spring({ frame: f - LAST.a, fps, config: { damping: 200, stiffness: 160 } });
  const leave = io(f, OUTRO - 3, OUTRO + 6, 0, 1);
  const pulse = 1 + Math.sin((f - LAST.a) / 5) * 0.03;
  const prompt = io(f, F(nt(12.56)) - 2, F(nt(12.56)) + 9, 0, 1);
  return (
    <AbsoluteFill style={{ alignItems: 'center', opacity: 1 - leave }}>
      <div style={{ position: 'absolute', top: 250, display: 'flex', gap: 14 }}>
        {[0, 1, 2, 3, 4].map((k) => (
          <div key={k} style={{ width: 96, height: 10, borderRadius: 6, background: GRAD }} />
        ))}
      </div>
      <div style={{ position: 'absolute', top: 320, textAlign: 'center' }}>
        <Mask p={io(f, LAST.a, LAST.a + 9, 0, 1)}>
          <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 84, color: C.text }}>5/5 · Siz o‘qing!</div>
        </Mask>
      </div>
      <div style={{
        ...Glass, position: 'absolute', top: 470, width: 960, height: 480, borderRadius: 48, display: 'flex', alignItems: 'center',
        justifyContent: 'center', opacity: inn, transform: `scale(${(0.7 + inn * 0.3) * pulse})`,
        border: '3px solid rgba(255,143,208,.6)', boxShadow: '0 0 90px rgba(224,71,158,.35)',
      }}>
        <span style={{ fontFamily: KR, fontWeight: 900, fontSize: 170, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>아이스크림</span>
      </div>
      <div style={{ position: 'absolute', top: 1040, fontFamily: UB, fontWeight: 900, fontSize: 200, color: C.pink, opacity: inn * (0.6 + 0.4 * Math.abs(Math.sin(f / 7))) }}>?</div>
      <div style={{ position: 'absolute', top: 1320, textAlign: 'center', opacity: prompt, transform: `translateY(${(1 - prompt) * 40}px)` }}>
        <div style={{ ...Glass, borderRadius: 60, padding: '28px 48px', fontFamily: UB, fontWeight: 800, fontSize: 54, color: C.text, whiteSpace: 'nowrap' }}>
          Javobni izohga yozing 👇
        </div>
      </div>
    </AbsoluteFill>
  );
};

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
      <Mask p={io(f, F(nt(15.04)), F(nt(15.04)) + 10, 0, 1)} style={{ marginTop: 18 }}>
        <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 58, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>Bugun boshlang</div>
      </Mask>
      <div style={{ ...Glass, marginTop: 90, borderRadius: 60, padding: '26px 50px', opacity: io(f, F(nt(16.08)), F(nt(16.08)) + 10, 0, 1) }}>
        <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.text }}>Bepul — havola profilda</span>
      </div>
    </AbsoluteFill>
  );
};

export const Oqish: React.FC = () => {
  const f = useCurrentFrame();
  const [h] = useState(() => delayRender('shriftlar'));
  useEffect(() => {
    Promise.all([
      document.fonts.load('900 100px "Noto Sans KR"', '커피택시바나컴퓨터아이스크림?ㅁㅇㅅㄹㅎㄱ'),
      document.fonts.load('900 100px Unbounded', 'Koreyscha olasiz 0123456789'),
      document.fonts.load('800 100px Unbounded', 'Javobni'),
      document.fonts.load('700 40px Onest', 'Birinchisi'),
    ]).then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Background f={f} />
      <FloatingJamo f={f} dim={f >= OUTRO ? 0.4 : 1} />
      {f < ROUNDS[0].a + 3 && <Hook f={f} />}
      {ROUNDS.map((r, i) => {
        const next = i < 3 ? ROUNDS[i + 1].a : LAST.a;
        return f >= r.a && f < next + 2 ? <Round key={i} f={f} i={i} /> : null;
      })}
      {f >= LAST.a && f < OUTRO + 7 && <Last f={f} />}
      {f >= OUTRO && <Outro f={f} />}
    </AbsoluteFill>
  );
};
export const _unused = Easing;
