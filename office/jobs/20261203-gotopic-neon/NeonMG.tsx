// Seul neon reel v2: Lemo-Opuscar «Neon Tubes» fon videosi + Go Topic motion grafikasi (MOTION.md).
// Ovoz 0.5 s kechikib qo'yiladi; barcha vaqtlar ovoz so'z vaqtlaridan (V(s) = ovoz soniyasi -> kadr).
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, OffthreadVideo, continueRender, delayRender, staticFile, useCurrentFrame } from 'remotion';
import { C, Cursor, GRAD, Glass, KR, Mask, ON, UB, io } from './Ism';
import CAPS from './neon_caps.json';

export const NEON_DURATION = 1305; // 43.5 s
const V = (s: number) => Math.round((s + 0.5) * 30);
const GOLD = '#FFD23F';
const GGRAD = `linear-gradient(120deg, ${GOLD} 0%, #FFB547 100%)`;

const WORDS = [
  { n: 1, at: 8.36, ko: '편의점', rom: ['pyo', 'ni', 'jom'], romAt: 9.28, mean: "do'kon · 24 soat", meanAt: 10.36, end: 15.5, icons: ['💧', '🍜', '🔌'], iconsAt: 12.6 },
  { n: 2, at: 15.68, ko: '노래방', rom: ['no', 're', 'bang'], romAt: 16.8, mean: 'karaoke xonasi', meanAt: 17.6, end: 20.95, icons: ['🎤', '🎶', '👯'], iconsAt: 18.76 },
  { n: 3, at: 21.12, ko: '약국', rom: ['yak', 'guk'], romAt: 22.1, mean: 'dorixona', meanAt: 22.92, end: 25.5, icons: ['약 = dori 💊'], iconsAt: 23.79 },
  { n: 4, at: 25.64, ko: '치킨', rom: ['chi', 'kin'], romAt: 26.52, mean: 'qovurilgan tovuq', meanAt: 27.32, end: 30.75, icons: ['🍗', '🌙', '🔥'], iconsAt: 28.6 },
  { n: 5, at: 30.88, ko: '카페', rom: ['ka', 'pe'], romAt: 32.2, mean: 'kafe', meanAt: 32.92, end: 34.1, icons: ['☕'], iconsAt: 33.36 },
];

const Shade: React.FC = () => (
  <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(11,13,36,.78) 0%, rgba(11,13,36,0) 30%, rgba(11,13,36,0) 70%, rgba(11,13,36,.82) 100%)' }} />
);

// ---------- ilmoq ----------
const Hook: React.FC<{ f: number }> = ({ f }) => {
  const leave = io(f, V(8.2), V(8.2) + 8, 0, 1);
  const bat = io(f, V(2.1), V(2.9), 1, 0);
  const q = io(f, V(5.48), V(5.48) + 9, 0, 1);
  return (
    <AbsoluteFill style={{ opacity: 1 - leave, transform: `translateY(${-leave * 80}px)` }}>
      <div style={{ position: 'absolute', top: 150, width: '100%', textAlign: 'center' }}>
        <Mask p={io(f, 0, 9, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 92, color: C.text, letterSpacing: -3, textShadow: '0 8px 30px rgba(0,0,0,.6)' }}>Seulda tunda</div></Mask>
        <Mask p={io(f, 6, 15, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 112, letterSpacing: -4, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>adashdingiz</div></Mask>
      </div>
      {/* telefon quvvati tugaydi */}
      <div style={{ position: 'absolute', top: 470, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: io(f, V(2.0), V(2.0) + 8, 0, 1) * (1 - q) }}>
        <div style={{ ...Glass, borderRadius: 40, padding: '20px 36px', display: 'flex', alignItems: 'center', gap: 22 }}>
          <div style={{ width: 120, height: 56, borderRadius: 12, border: '5px solid #fff', padding: 5, position: 'relative' }}>
            <div style={{ height: '100%', width: `${Math.max(4, bat * 100)}%`, borderRadius: 5, background: bat > 0.25 ? '#5EEAD4' : '#FF5C7A' }} />
            <div style={{ position: 'absolute', right: -16, top: 14, width: 9, height: 18, borderRadius: 3, background: '#fff' }} />
          </div>
          <span style={{ fontFamily: ON, fontWeight: 700, fontSize: 46, color: bat > 0.25 ? C.text : '#FF8FA3' }}>{Math.round(bat * 100)}% · telefon o'chdi</span>
        </div>
      </div>
      {/* asosiy savol */}
      <div style={{ position: 'absolute', bottom: 520, width: '100%', textAlign: 'center', transform: `scale(${io(f, V(5.48), V(5.48) + 8, 1.6, 1)})`, opacity: q }}>
        <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 130, letterSpacing: -5, lineHeight: 1.02, color: C.text, textShadow: '0 10px 40px rgba(0,0,0,.7)' }}>O'qiy</div>
        <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 130, letterSpacing: -5, lineHeight: 1.02, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>olasizmi?</div>
      </div>
      <div style={{ position: 'absolute', bottom: 400, width: '100%', textAlign: 'center', opacity: io(f, V(6.84), V(6.84) + 8, 0, 1) }}>
        <span style={{ ...Glass, borderRadius: 50, padding: '16px 40px', fontFamily: ON, fontWeight: 700, fontSize: 44, color: GOLD }}>5 ta yozuv · tekshiramiz 👇</span>
      </div>
    </AbsoluteFill>
  );
};

// ---------- tepadagi progress (1..5) ----------
const Hud: React.FC<{ f: number }> = ({ f }) => {
  if (f < V(8.2) || f >= V(34.6)) return null;
  const p = io(f, V(8.2), V(8.2) + 10, 0, 1) * (1 - io(f, V(34.2), V(34.2) + 8, 0, 1));
  const act = WORDS.filter(w => f >= V(w.at)).length;
  return (
    <div style={{ position: 'absolute', top: 120, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 18, opacity: p, transform: `translateY(${(1 - p) * -40}px)` }}>
      {WORDS.map((w, i) => {
        const on = i < act, cur = i === act - 1;
        const done = on && f >= V(w.meanAt);
        return (
          <div key={i} style={{ width: cur ? 150 : 84, height: 84, borderRadius: 42, background: on ? (done ? GGRAD : GRAD) : 'rgba(18,21,58,.7)', border: '2px solid rgba(255,255,255,.18)',
            display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: UB, fontWeight: 900, fontSize: 36, color: done ? '#3A2600' : '#fff', boxShadow: cur ? '0 0 34px rgba(255,143,208,.7)' : 'none' }}>
            {done ? '✓' : i + 1}{cur && !done ? '/5' : ''}
          </div>
        );
      })}
    </div>
  );
};

// ---------- har bir so'z kartasi ----------
const WordCard: React.FC<{ f: number; w: typeof WORDS[number] }> = ({ f, w }) => {
  const a = V(w.at), b = V(w.end);
  if (f < a - 2 || f >= b + 8) return null;
  const leave = io(f, b, b + 8, 0, 1);
  const num = io(f, a, a + 10, 0, 1) * (1 - io(f, V(w.romAt) - 4, V(w.romAt) + 4, 0, 1));
  const card = io(f, V(w.romAt) - 3, V(w.romAt) + 9, 0, 1);
  const mean = io(f, V(w.meanAt), V(w.meanAt) + 10, 0, 1);
  const ic = io(f, V(w.iconsAt), V(w.iconsAt) + 10, 0, 1);
  const sylDur = 0.22;
  return (
    <AbsoluteFill style={{ opacity: 1 - leave }}>
      {/* katta raqam: 1-yozuv */}
      <div style={{ position: 'absolute', top: 250, width: '100%', textAlign: 'center', opacity: num, transform: `scale(${io(f, a, a + 10, 1.8, 1)})` }}>
        <span style={{ fontFamily: UB, fontWeight: 900, fontSize: 120, color: C.text, letterSpacing: -4, textShadow: '0 10px 40px rgba(0,0,0,.6)' }}>{w.n}-yozuv</span>
      </div>
      {/* talaffuz kartasi: bo'g'inlar karaoke bo'lib yonadi */}
      <div style={{ position: 'absolute', top: 240, left: 70, right: 70, ...Glass, borderRadius: 44, padding: '26px 30px', textAlign: 'center',
        opacity: card, transform: `perspective(1400px) rotateX(${(1 - card) * 40}deg) translateY(${(1 - card) * -60}px)` }}>
        <div style={{ display: 'flex', justifyContent: 'center', gap: 6 }}>
          {[...w.ko].map((ch, i) => {
            const lit = io(f, V(w.romAt + i * sylDur), V(w.romAt + i * sylDur) + 5, 0, 1);
            return (
              <div key={i} style={{ textAlign: 'center', minWidth: 170 }}>
                <div style={{ fontFamily: KR, fontWeight: 900, fontSize: 140, lineHeight: 1.1, color: lit > 0.5 ? 'transparent' : 'rgba(238,240,255,.35)', background: lit > 0.5 ? GRAD : 'none', WebkitBackgroundClip: 'text',
                  transform: `translateY(${-lit * 8}px)` }}>{ch}</div>
                <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 46, color: lit > 0.5 ? C.text : 'rgba(238,240,255,.35)' }}>{w.rom[i]}</div>
              </div>
            );
          })}
        </div>
      </div>
      {/* ma'nosi: oltin pill */}
      <div style={{ position: 'absolute', bottom: 430, width: '100%', textAlign: 'center', opacity: mean, transform: `translateY(${(1 - mean) * 50}px) scale(${io(f, V(w.meanAt), V(w.meanAt) + 10, 0.8, 1)})` }}>
        <span style={{ display: 'inline-block', padding: '22px 50px', borderRadius: 60, background: GGRAD, fontFamily: UB, fontWeight: 900, fontSize: 64, color: '#2A1B00', letterSpacing: -2,
          boxShadow: '0 18px 50px rgba(224,161,0,.45)' }}>= {w.mean}</span>
      </div>
      {/* qo'shimcha belgilar */}
      <div style={{ position: 'absolute', bottom: 300, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 22 }}>
        {w.icons.map((s, i) => {
          const p = io(f, V(w.iconsAt) + i * 4, V(w.iconsAt) + i * 4 + 9, 0, 1);
          return <span key={i} style={{ ...Glass, borderRadius: 40, padding: s.length > 3 ? '10px 34px' : '10px 24px', fontFamily: s.match(/[가-힣]/) ? KR : ON, fontWeight: 900, fontSize: 52, color: C.text,
            opacity: p * ic, transform: `translateY(${(1 - p) * 40}px)` }}>{s}</span>;
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------- subtitrlar (so'z-so'z) ----------
const Caps: React.FC<{ f: number }> = ({ f }) => {
  const t = f / 30 - 0.5;
  const c = (CAPS as { t: string; a: number; b: number; w: [string, number][] }[]).find(x => t >= x.a - 0.05 && t < x.b + 0.25);
  if (!c || t > 34.1 && t < 36.0) return null;
  return (
    <div style={{ position: 'absolute', bottom: 150, left: 60, right: 60, textAlign: 'center' }}>
      <span style={{ display: 'inline-block', padding: '14px 30px', borderRadius: 28, background: 'rgba(11,13,36,.72)', border: '2px solid rgba(255,255,255,.12)' }}>
        {c.w.map(([w, a], i) => (
          <span key={i} style={{ fontFamily: ON, fontWeight: 700, fontSize: 44, color: t >= a ? '#fff' : 'rgba(238,240,255,.45)', marginRight: 12 }}>{w.replace(/[«»]/g, '')}</span>
        ))}
      </span>
    </div>
  );
};

// ---------- savol: nechtasini o'qidingiz + izoh ----------
const Ask: React.FC<{ f: number }> = ({ f }) => {
  const a = V(34.2), b = V(37.4);
  if (f < a || f >= b + 8) return null;
  const leave = io(f, b, b + 8, 0, 1);
  const typed = '5/5 🔥'.slice(0, Math.max(0, Math.floor((f - V(36.2)) / 3)));
  const sendF = V(37.0), press = f >= sendF && f < sendF + 6 ? Math.sin(((f - sendF) / 6) * Math.PI) : 0;
  return (
    <AbsoluteFill style={{ opacity: 1 - leave }}>
      <div style={{ position: 'absolute', top: 180, width: '100%', textAlign: 'center' }}>
        <Mask p={io(f, a, a + 9, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 100, color: C.text, letterSpacing: -3, textShadow: '0 8px 30px rgba(0,0,0,.6)' }}>Nechtasini</div></Mask>
        <Mask p={io(f, a + 5, a + 14, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 110, letterSpacing: -4, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>o'qidingiz?</div></Mask>
      </div>
      <div style={{ position: 'absolute', bottom: 260, left: 80, right: 80, ...Glass, borderRadius: 40, padding: '26px 30px', display: 'flex', alignItems: 'center', gap: 22,
        opacity: io(f, V(35.9), V(35.9) + 8, 0, 1), transform: `translateY(${io(f, V(35.9), V(35.9) + 10, 80, 0)}px)` }}>
        <div style={{ width: 76, height: 76, borderRadius: 38, background: GRAD }} />
        <div style={{ flex: 1, height: 84, borderRadius: 42, background: 'rgba(255,255,255,.08)', display: 'flex', alignItems: 'center', padding: '0 30px', fontFamily: ON, fontWeight: 700, fontSize: 44, color: C.text }}>
          {typed || <span style={{ color: 'rgba(238,240,255,.45)' }}>Izoh yozing...</span>}
        </div>
        <div style={{ height: 84, padding: '0 30px', borderRadius: 42, background: GRAD, display: 'flex', alignItems: 'center', fontFamily: ON, fontWeight: 700, fontSize: 38, color: '#fff', transform: `scale(${1 - press * 0.06})` }}>Yuborish</div>
      </div>
      <Cursor x={io(f, V(36.0), sendF - 1, 980, 860)} y={io(f, V(36.0), sendF - 1, 1840, 1560)} press={press} o={io(f, V(36.0), V(36.0) + 6, 0, 1)} />
    </AbsoluteFill>
  );
};

// ---------- ilova + logo ----------
const Outro: React.FC<{ f: number }> = ({ f }) => {
  const a = V(37.4);
  if (f < a) return null;
  const dim = io(f, V(39.5), V(39.5) + 14, 0, 0.85);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: C.bg, opacity: dim }} />
      <div style={{ position: 'absolute', top: 200, width: '100%', textAlign: 'center', opacity: 1 - io(f, V(39.5), V(39.5) + 8, 0, 1) }}>
        <Mask p={io(f, a, a + 9, 0, 1)}><div style={{ fontFamily: KR, fontWeight: 900, fontSize: 150, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent' }}>한글</div></Mask>
        <Mask p={io(f, a + 5, a + 14, 0, 1)}><div style={{ fontFamily: UB, fontWeight: 900, fontSize: 84, color: C.text, letterSpacing: -3, textShadow: '0 8px 30px rgba(0,0,0,.6)' }}>Go Topic'da o'rganing</div></Mask>
      </div>
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', opacity: io(f, V(39.6), V(39.6) + 10, 0, 1) }}>
        <div style={{ transform: `scale(${io(f, V(39.6), V(39.6) + 14, 0.6, 1)})` }}><Img src={staticFile('icon.svg')} style={{ width: 280, height: 280 }} /></div>
        <div style={{ fontFamily: UB, fontWeight: 900, fontSize: 130, color: C.text, letterSpacing: -3, marginTop: 50 }}>Go Topic</div>
        <div style={{ fontFamily: ON, fontWeight: 700, fontSize: 56, background: GRAD, WebkitBackgroundClip: 'text', color: 'transparent', marginTop: 10 }}>Koreys tili — o'yin kabi</div>
        <div style={{ ...Glass, marginTop: 70, borderRadius: 60, padding: '24px 50px', fontFamily: ON, fontWeight: 700, fontSize: 46, color: C.text }}>Bepul — havola profilda</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const NeonMG: React.FC = () => {
  const f = useCurrentFrame();
  const [h] = useState(() => delayRender('shriftlar'));
  useEffect(() => {
    Promise.all([
      document.fonts.load('900 100px "Noto Sans KR"', '편의점노래방약국치킨카페한글'),
      document.fonts.load('900 100px Unbounded', "Seulda tunda adashdingiz O'qiy olasizmi? 1-yozuv 2345 = do'kon · 24 soat karaoke xonasi dorixona qovurilgan tovuq kafe Nechtasini o'qidingiz? Go Topic'da o'rganing ✓/"),
      document.fonts.load('700 40px Onest', "telefon o'chdi 5 ta yozuv · tekshiramiz pyonijom norebang yakguk chikin kape = dori Izoh yozing Yuborish Koreys tili — o'yin kabi Bepul havola profilda"),
    ]).then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <OffthreadVideo src={staticFile('neon_bg.mp4')} muted />
      <Shade />
      {f < V(8.2) + 8 && <Hook f={f} />}
      {WORDS.map(w => <WordCard key={w.n} f={f} w={w} />)}
      <Hud f={f} />
      <Ask f={f} />
      <Caps f={f} />
      <Outro f={f} />
    </AbsoluteFill>
  );
};
