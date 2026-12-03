import React from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { loadFont } from "@remotion/google-fonts/Anton";
import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import wordsData from "./words.json";

const { fontFamily: ANTON } = loadFont();
const { fontFamily: INTER } = loadInter("normal", { weights: ["500", "700", "800"], subsets: ["latin"] });

type W = { w: string; s: number; e: number };
const WORDS = wordsData.words as W[];

const ACCENT = "#FFD23F";
const RED = "#FF3B30";
const INK = "#0B0B0D";
const PAPER = "#F4F1EA";

export const ROX_FPS = 30;
export const ROX_DURATION = Math.round(35.2 * ROX_FPS);

const clean = (s: string) => s.toLowerCase().replace(/[^a-z']/g, "");
const SWEAR = new Set(["fucking", "wanker", "pathetic"]);
const ACCENT_WORDS = new Set(["money", "quid", "laptop", "idea", "permission", "tonight", "ugly", "small", "choice"]);
const MASK: Record<string, string> = { fucking: "F*CKING" };

// Find the n-th occurrence of a word and return its start (seconds)
const at = (word: string, n = 0): number => {
  const hits = WORDS.filter((x) => clean(x.w) === word);
  return (hits[n] ?? hits[hits.length - 1]).s;
};
const endOf = (word: string, n = 0): number => {
  const hits = WORDS.filter((x) => clean(x.w) === word);
  return (hits[n] ?? hits[hits.length - 1]).e;
};

const useT = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return { t: f / fps, f, fps };
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.out(Easing.cubic);
const prog = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], { ...clamp, easing: ease });

// ---------------------------------------------------------------- captions
// Groups: up to 4 words, broken at punctuation.
const groups: W[][] = (() => {
  const out: W[][] = [];
  let cur: W[] = [];
  WORDS.forEach((w, i) => {
    cur.push(w);
    const endsPhrase = /[.,!?]$/.test(w.w);
    const gap = WORDS[i + 1] ? WORDS[i + 1].s - w.e : 9;
    if (cur.length >= 4 || endsPhrase || gap > 0.35) {
      out.push(cur);
      cur = [];
    }
  });
  if (cur.length) out.push(cur);
  return out;
})();

const Captions: React.FC = () => {
  const { t, fps } = useT();
  const gi = groups.findIndex((g, i) => {
    const start = g[0].s;
    const next = groups[i + 1] ? groups[i + 1][0].s : 99;
    const stop = Math.min(next, g[g.length - 1].e + 0.35);
    return t >= start - 0.02 && t < stop;
  });
  if (gi < 0) return null;
  const g = groups[gi];
  const hasSwear = g.some((w) => SWEAR.has(clean(w.w)));
  const shake = hasSwear ? Math.sin(t * 90) * 5 * Math.max(0, 1 - (t - g[0].s) * 2) : 0;
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start", alignItems: "center" }}>
      <div
        style={{
          position: "absolute",
          top: 1290,
          width: 1000,
          display: "flex",
          flexWrap: "wrap",
          justifyContent: "center",
          gap: "6px 22px",
          transform: `translateX(${shake}px)`,
        }}
      >
        {g.map((w, i) => {
          const c = clean(w.w);
          if (t < w.s - 0.02) return <span key={i} style={{ fontSize: 96, opacity: 0, fontFamily: ANTON }}>{w.w}</span>;
          const p = spring({ frame: (t - w.s) * fps, fps, config: { damping: 14, stiffness: 220, mass: 0.6 } });
          const sw = SWEAR.has(c);
          const color = sw ? RED : ACCENT_WORDS.has(c) ? ACCENT : "#FFFFFF";
          const text = (MASK[c] ? MASK[c] : w.w).toUpperCase().replace(/[.,]$/, "");
          return (
            <span
              key={i}
              style={{
                fontFamily: ANTON,
                fontSize: sw ? 118 : 96,
                lineHeight: 1.02,
                color,
                display: "inline-block",
                transform: `scale(${0.55 + 0.45 * p}) translateY(${(1 - p) * 30}px)`,
                opacity: Math.min(1, p * 1.6),
                WebkitTextStroke: "0px",
                textShadow: "0 6px 0 rgba(0,0,0,0.55)",
                letterSpacing: 1,
              }}
            >
              {text}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- scene frame
const Scene: React.FC<{ from: number; to: number; children: React.ReactNode }> = ({ from, to, children }) => {
  const { t } = useT();
  if (t < from || t >= to) return null;
  const inP = prog(t, from, from + 0.18);
  const outP = prog(t, to - 0.12, to);
  return (
    <AbsoluteFill style={{ opacity: inP * (1 - outP), transform: `scale(${1 + (1 - inP) * 0.04})` }}>{children}</AbsoluteFill>
  );
};

// A phone body for scenes that live on a screen (scaled card to the right of Rox)
const GROUND = 1060;
const Phone: React.FC<{ children: React.ReactNode; push?: number }> = ({ children, push = 0 }) => (
  <div
    style={{
      position: "absolute",
      left: 505,
      top: 150,
      width: 700,
      height: 1040,
      borderRadius: 74,
      background: "#050507",
      border: "10px solid #26262b",
      boxShadow: "0 0 80px rgba(255,255,255,0.10)",
      overflow: "hidden",
      transformOrigin: "top left",
      transform: `scale(${0.62 * (1 + push * 0.04)})`,
    }}
  >
    {children}
  </div>
);

const StatusBar: React.FC<{ time: string; battery?: string; low?: boolean }> = ({ time, battery = "78%", low }) => (
  <div style={{ display: "flex", justifyContent: "space-between", padding: "26px 44px 0", fontFamily: INTER, fontWeight: 700, fontSize: 28, color: "#fff" }}>
    <span>{time}</span>
    <span style={{ color: low ? RED : "#fff" }}>{battery}</span>
  </div>
);

// ---------------------------------------------------------------- S1: 1am scroll
const REELS = [
  { h: "HOW I BUILT A\n$10K/MONTH\nBUSINESS", u: "@somebloke", c: "#1d3a5f" },
  { h: "QUIT MY JOB\nAT 22.\nNO MONEY.", u: "@hustle.daily", c: "#5a1f2b" },
  { h: "3 STEPS TO\nFREEDOM", u: "@mindset.guy", c: "#1f4a3a" },
];
const S1: React.FC = () => {
  const { t } = useT();
  const idx = Math.min(REELS.length - 1, Math.floor(t / 1.7));
  const local = (t % 1.7) / 1.7;
  const swipe = idx > 0 && local < 0.14 ? 1 - local / 0.14 : 0;
  const r = REELS[idx];
  return (
    <Phone push={t / 5}>
      <StatusBar time="1:00" battery="4%" low />
      <div style={{ position: "absolute", inset: 0, top: 80, background: r.c, transform: `translateY(${swipe * 900}px)` }}>
        <div style={{ position: "absolute", left: 50, top: 300, fontFamily: ANTON, fontSize: 110, lineHeight: 1.05, color: "#fff", whiteSpace: "pre-line" }}>{r.h}</div>
        <div style={{ position: "absolute", left: 50, bottom: 150, fontFamily: INTER, fontWeight: 800, fontSize: 34, color: "#fff" }}>{r.u}</div>
        <div style={{ position: "absolute", right: 36, bottom: 200, display: "flex", flexDirection: "column", gap: 40, alignItems: "center", fontFamily: INTER, fontWeight: 700, fontSize: 26, color: "#fff" }}>
          <div>♥<br />48K</div>
          <div>💬<br />1.2K</div>
          <div>➤<br />9K</div>
        </div>
      </div>
    </Phone>
  );
};

// ---------------------------------------------------------------- S2: Notes
const S2: React.FC<{ from: number }> = ({ from }) => {
  const { t } = useT();
  const lines = ["when I've got the money,", "I'll start."];
  const t0 = at("when") ?? from;
  const tEnd = endOf("start", 0);
  const total = lines.join("").length;
  const shown = Math.floor(interpolate(t, [t0, tEnd], [0, total], clamp));
  let remain = shown;
  const rendered = lines.map((l) => {
    const take = Math.max(0, Math.min(l.length, remain));
    remain -= l.length;
    return l.slice(0, take);
  });
  const caret = Math.floor(t * 2) % 2 === 0;
  return (
    <Phone push={(t - from) / 3.5}>
      <div style={{ background: PAPER, position: "absolute", inset: 0 }}>
        <StatusBar time="1:03" battery="4%" low />
        <div style={{ padding: "50px 54px", fontFamily: INTER, color: INK }}>
          <div style={{ fontSize: 30, fontWeight: 700, color: "#B8860B", marginBottom: 34 }}>‹ Notes</div>
          <div style={{ fontSize: 56, fontWeight: 800, marginBottom: 38 }}>Plan (for later)</div>
          {rendered.map((l, i) => (
            <div key={i} style={{ fontSize: 50, fontWeight: 500, lineHeight: 1.45, minHeight: 72 }}>
              {l}
              {i === rendered.findIndex((x, k) => x.length < lines[k].length || k === lines.length - 1) && caret ? <span style={{ borderLeft: "5px solid #B8860B", marginLeft: 3 }} /> : null}
            </div>
          ))}
        </div>
      </div>
    </Phone>
  );
};

// ---------------------------------------------------------------- S3: balance
const S3: React.FC<{ from: number }> = ({ from }) => {
  const { t } = useT();
  const tUp = at("start", 1); // "They start with what they've got"
  const up = interpolate(t, [tUp + 0.6, tUp + 1.4], [0, 100], { ...clamp, easing: ease });
  const shake = t > at("nobody") && t < at("nobody") + 0.5 ? Math.sin(t * 80) * 7 : 0;
  const zero = up < 0.5;
  return (
    <Phone push={(t - from) / 5}>
      <StatusBar time="1:07" battery="4%" low />
      <div style={{ padding: "90px 60px", fontFamily: INTER, color: "#fff", transform: `translateX(${shake}px)` }}>
        <div style={{ fontSize: 30, fontWeight: 700, opacity: 0.6 }}>AVAILABLE BALANCE</div>
        <div style={{ fontFamily: ANTON, fontSize: 210, lineHeight: 1.1, marginTop: 40, color: zero ? RED : "#3DDC84" }}>
          £{up.toFixed(2)}
        </div>
        <div style={{ marginTop: 60, fontSize: 34, fontWeight: 700, opacity: 0.7 }}>
          {zero ? "Waiting until I have enough…" : "Enough to start."}
        </div>
        <div style={{ marginTop: 40, height: 18, borderRadius: 9, background: "#26262b" }}>
          <div style={{ width: `${Math.min(100, up)}%`, height: 18, borderRadius: 9, background: "#3DDC84" }} />
        </div>
      </div>
    </Phone>
  );
};

// ---------------------------------------------------------------- S4: three cards
const S4: React.FC = () => {
  const { t, fps } = useT();
  const items = [
    { txt: "£100", t0: at("hundred") },
    { txt: "A LAPTOP", t0: at("laptop") },
    { txt: "ONE IDEA", t0: at("one", 1) ?? at("idea") },
  ];
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", gap: 14, flexDirection: "column", paddingBottom: 1000 }}>
      {items.map((it, i) => {
        const p = t >= it.t0 ? spring({ frame: (t - it.t0) * fps, fps, config: { damping: 13, stiffness: 200, mass: 0.7 } }) : 0;
        return (
          <div
            key={i}
            style={{
              width: 620,
              padding: "14px 0",
              textAlign: "center",
              fontFamily: ANTON,
              fontSize: 92,
              color: INK,
              background: i === 2 ? ACCENT : PAPER,
              borderRadius: 28,
              transform: `translateX(${(1 - p) * (i % 2 ? 900 : -900)}px) rotate(${(i - 1) * 1.6 * p}deg)`,
              opacity: p > 0 ? 1 : 0,
            }}
          >
            {it.txt}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- S5: loading bar
const S5: React.FC<{ from: number }> = ({ from }) => {
  const { t } = useT();
  const tPerm = at("permission");
  const pct = interpolate(t, [from, from + 2.2], [0, 99], { ...clamp, easing: ease });
  const flip = prog(t, tPerm - 0.05, tPerm + 0.2);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingBottom: 1000, paddingLeft: 300 }}>
      <div style={{ width: 640, fontFamily: INTER }}>
        <div style={{ fontFamily: ANTON, fontSize: 70, color: "#fff", opacity: 0.8, marginBottom: 18 }}>LOADING…</div>
        <div style={{ position: "relative", height: 74, marginBottom: 26 }}>
          <div style={{ position: "absolute", fontFamily: ANTON, fontSize: 100, color: "#fff", opacity: 1 - flip, textDecoration: "line-through", textDecorationColor: RED, textDecorationThickness: 10 }}>MONEY</div>
          <div style={{ position: "absolute", fontFamily: ANTON, fontSize: 100, color: ACCENT, opacity: flip, transform: `translateY(${(1 - flip) * 40}px)` }}>PERMISSION</div>
        </div>
        <div style={{ marginTop: 120, height: 44, borderRadius: 22, background: "#26262b", overflow: "hidden" }}>
          <div style={{ width: `${pct}%`, height: 44, background: flip > 0.5 ? RED : "#fff" }} />
        </div>
        <div style={{ marginTop: 20, fontWeight: 800, fontSize: 44, color: "#fff", opacity: 0.7 }}>{Math.round(pct)}%</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- S6: the spike
const S6: React.FC = () => {
  const { t } = useT();
  const tSwear = at("fucking");
  const hit = t >= tSwear;
  const k = Math.max(0, 1 - (t - tSwear) * 3.4);
  const flashA = hit ? Math.max(0, 0.55 * (1 - (t - tSwear) / 0.16)) : 0;
  const slam = hit ? 1 + 0.16 * k : 1;
  return (
    <>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingBottom: 1000, paddingLeft: 200 }}>
        <div style={{ position: "relative", transform: `scale(${slam}) translateX(${hit ? Math.sin(t * 110) * 12 * k : 0}px)` }}>
          <div style={{ fontFamily: ANTON, fontSize: 140, color: hit ? RED : ACCENT, textAlign: "center", lineHeight: 1 }}>PERMISSION</div>
          {hit ? <div style={{ position: "absolute", left: -30, right: -30, top: "50%", height: 22, background: "#fff", transform: "rotate(-4deg)" }} /> : null}
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "#fff", opacity: flashA }} />
    </>
  );
};

// ---------------------------------------------------------------- S7: notifications
const S7: React.FC<{ from: number }> = ({ from }) => {
  const { t } = useT();
  const waits = ["Instagram · @somebloke posted", "Reminder: start Monday", "Reminder: start Monday", "0 messages from anyone coming to help"];
  return (
    <Phone push={(t - from) / 3}>
      <StatusBar time="1:41" battery="3%" low />
      <div style={{ padding: "60px 40px", fontFamily: INTER }}>
        <div style={{ color: "#fff", fontWeight: 800, fontSize: 40, marginBottom: 30, opacity: 0.8 }}>Notifications</div>
        {waits.map((w, i) => {
          const p = prog(t, from + 0.2 + i * 0.35, from + 0.5 + i * 0.35);
          const last = i === waits.length - 1;
          return (
            <div key={i} style={{ background: last ? RED : "#1c1c20", color: "#fff", borderRadius: 26, padding: "28px 32px", marginBottom: 20, fontSize: 34, fontWeight: 700, opacity: p, transform: `translateY(${(1 - p) * 50}px)` }}>
              {w}
            </div>
          );
        })}
      </div>
    </Phone>
  );
};

// ---------------------------------------------------------------- S9: finale
const S9: React.FC = () => {
  const { t, fps } = useT();
  const tReal = at("reality");
  const tPut = at("put");
  const rp = t >= tReal ? spring({ frame: (t - tReal) * fps, fps, config: { damping: 16, stiffness: 160 } }) : 0;
  const deskA = prog(t, tPut + 0.1, tPut + 0.6);
  const lid = prog(t, at("open") - 0.1, at("open") + 0.9);
  return (
    <>
      <AbsoluteFill style={{ alignItems: "center", paddingTop: 190 }}>
        <div style={{ fontFamily: ANTON, fontSize: 118, color: "#fff", textAlign: "center", lineHeight: 1.05, opacity: rp, transform: `scale(${0.8 + 0.2 * rp})` }}>
          REALITY IS<br /><span style={{ color: ACCENT }}>YOUR CHOICE.</span>
        </div>
      </AbsoluteFill>
      <div style={{ opacity: deskA }}><Desk lid={lid} /></div>
    </>
  );
};

// ---------------------------------------------------------------- noir stage + Rox figure
const Stage: React.FC<{ x: number }> = ({ x }) => (
  <AbsoluteFill>
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <linearGradient id="cone" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#fff" stopOpacity="0.20" />
          <stop offset="1" stopColor="#fff" stopOpacity="0.02" />
        </linearGradient>
      </defs>
      <polygon points={`${x - 50},0 ${x + 50},0 ${x + 300},${GROUND} ${x - 300},${GROUND}`} fill="url(#cone)" />
      <line x1={40} y1={GROUND} x2={1040} y2={GROUND} stroke="#3a3a40" strokeWidth={3} strokeDasharray="14 14" />
    </svg>
  </AbsoluteFill>
);

const Rox: React.FC<{ x: number; u?: number; a?: number; phone?: boolean; seated?: boolean; shake?: number; tilt?: number }> = ({ x, u = 330, a = 1, phone, seated, shake = 0, tilt = 0 }) => {
  const y = GROUND;
  const bodyH = seated ? u * 0.42 : u * 0.5;
  const bodyTop = seated ? y - u * 0.62 : y - u * 0.82;
  const headY = bodyTop - u * 0.14;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: a, transform: `translateX(${shake}px)` }}>
      <defs>
        <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="9" result="b" />
          <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
        </filter>
      </defs>
      <g filter="url(#glow)" transform={`rotate(${tilt} ${x} ${y})`}>
        <circle cx={x} cy={headY} r={u * 0.115} fill="#fff" />
        <rect x={x - u * 0.15} y={bodyTop} width={u * 0.3} height={bodyH} rx={u * 0.14} fill="#fff" />
        {phone ? (
          <g>
            <polyline points={`${x + u * 0.08},${bodyTop + u * 0.1} ${x + u * 0.28},${bodyTop + u * 0.22} ${x + u * 0.3},${headY - u * 0.02}`} stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" />
            <rect x={x + u * 0.25} y={headY - u * 0.12} width={u * 0.1} height={u * 0.17} rx={7} fill="#9ad1ff" />
          </g>
        ) : null}
      </g>
    </svg>
  );
};

const Checklist: React.FC = () => {
  const { t, fps } = useT();
  const items = [
    { label: "START SMALL", t0: at("small") },
    { label: "START UGLY", t0: at("ugly") },
    { label: "START TONIGHT", t0: at("tonight") },
  ];
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "flex-end", paddingBottom: 1000, paddingRight: 70, gap: 16, flexDirection: "column" }}>
      {items.map((it, i) => {
        const p = t >= it.t0 - 0.15 ? spring({ frame: (t - it.t0 + 0.15) * fps, fps, config: { damping: 14, stiffness: 190, mass: 0.7 } }) : 0;
        const last = i === 2;
        return (
          <div key={i} style={{ display: "flex", alignItems: "center", gap: 22, width: 640, padding: "16px 26px", borderRadius: 22, background: last ? ACCENT : "#1c1c20", color: last ? INK : "#fff", fontFamily: ANTON, fontSize: 64, opacity: p > 0 ? 1 : 0, transform: `translateX(${(1 - p) * 500}px)` }}>
            <div style={{ width: 54, height: 54, borderRadius: 14, border: `6px solid ${last ? INK : "#fff"}`, display: "flex", alignItems: "center", justifyContent: "center", fontSize: 44 }}>{p > 0.6 ? "✓" : ""}</div>
            {it.label}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- bedroom opener (moonlight through the curtains)
export const BedScene: React.FC = () => {
  const { t } = useT();
  const breathe = Math.sin(t * 2.1) * 3;
  const glow = 0.85 + 0.15 * Math.sin(t * 7) * Math.sin(t * 1.3);
  const flick = 0.9 + 0.1 * Math.sin(t * 0.9);
  const push = 1 + t * 0.012;
  return (
    <AbsoluteFill style={{ transform: `scale(${push})`, transformOrigin: "30% 70%" }}>
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <linearGradient id="room" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#0d1220" /><stop offset="1" stopColor="#07080c" /></linearGradient>
          <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#15213c" /><stop offset="1" stopColor="#2c4673" /></linearGradient>
          <linearGradient id="beam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#a9c4ff" stopOpacity="0.34" /><stop offset="1" stopColor="#a9c4ff" stopOpacity="0.04" /></linearGradient>
          <radialGradient id="moonhalo"><stop offset="0" stopColor="#dfe8ff" stopOpacity="0.9" /><stop offset="1" stopColor="#dfe8ff" stopOpacity="0" /></radialGradient>
          <radialGradient id="phoneglow"><stop offset="0" stopColor="#9ad1ff" stopOpacity="0.55" /><stop offset="1" stopColor="#9ad1ff" stopOpacity="0" /></radialGradient>
          <filter id="soft"><feGaussianBlur stdDeviation="14" /></filter>
          <filter id="soft2"><feGaussianBlur stdDeviation="5" /></filter>
        </defs>
        <rect x={0} y={0} width={1080} height={GROUND + 40} fill="url(#room)" />
        {/* window */}
        <rect x={80} y={170} width={290} height={400} fill="url(#sky)" stroke="#1d2433" strokeWidth={10} />
        <circle cx={250} cy={290} r={110} fill="url(#moonhalo)" opacity={flick} />
        <circle cx={250} cy={290} r={34} fill="#eef3ff" />
        <line x1={225} y1={170} x2={225} y2={570} stroke="#1d2433" strokeWidth={8} />
        <line x1={80} y1={380} x2={370} y2={380} stroke="#1d2433" strokeWidth={8} />
        {/* curtains with a gap that lets the light through */}
        <rect x={40} y={150} width={120} height={470} fill="#161a27" />
        <rect x={300} y={150} width={110} height={470} fill="#161a27" />
        {[70, 100, 130, 330, 365, 395].map((x) => (<line key={x} x1={x} y1={150} x2={x} y2={620} stroke="#0e111b" strokeWidth={7} />))}
        <line x1={20} y1={150} x2={430} y2={150} stroke="#2a3042" strokeWidth={8} />
        {/* moonlight falling across the bed */}
        <g filter="url(#soft)" opacity={flick}>
          <polygon points="150,570 330,570 780,1050 330,1050" fill="url(#beam)" />
          <polygon points="205,570 235,570 470,1050 380,1050" fill="#cfe0ff" opacity={0.10} />
        </g>
        {/* bed */}
        <rect x={20} y={960} width={600} height={40} rx={10} fill="#10131c" />
        <rect x={20} y={900} width={620} height={90} rx={26} fill="#1a1e2b" />
        <rect x={30} y={820} width={40} height={180} rx={10} fill="#10131c" />
        <rect x={80} y={846} width={190} height={74} rx={34} fill="#2b3142" />
        <rect x={20} y={1000} width={14} height={60} fill="#10131c" /><rect x={606} y={1000} width={14} height={60} fill="#10131c" />
        {/* Rox lying on her side under the blanket */}
        <g transform={`translate(0 ${breathe * 0.6})`}>
          <circle cx={165} cy={838} r={42} fill="#f4f1ea" />
          <ellipse cx={175} cy={800} rx={26} ry={14} fill="#f4f1ea" opacity={0.0} />
        </g>
        <g transform={`translate(0 ${breathe})`}>
          <rect x={200} y={862} width={410} height={124} rx={56} fill="#242c42" />
          <path d="M 230 880 Q 330 850 430 884 T 600 890" stroke="#37405c" strokeWidth={5} fill="none" opacity={0.7} />
          <path d="M 250 940 Q 360 915 470 945 T 600 950" stroke="#37405c" strokeWidth={4} fill="none" opacity={0.6} />
        </g>
        {/* raised arm holding the phone */}
        <polyline points="215,885 262,812 300,758" stroke="#f4f1ea" strokeWidth={22} strokeLinecap="round" fill="none" />
        <circle cx={300} cy={736} r={150} fill="url(#phoneglow)" opacity={glow} />
        <g transform="rotate(14 300 736)">
          <rect x={268} y={680} width={66} height={112} rx={12} fill="#cfe7ff" opacity={glow} />
          <rect x={274} y={688} width={54} height={96} rx={8} fill="#7fb8ff" opacity={0.7 * glow} />
        </g>
        {/* face lit by the phone */}
        <circle cx={185} cy={832} r={150} fill="url(#phoneglow)" opacity={0.18 * glow} filter="url(#soft2)" />
      </svg>
    </AbsoluteFill>
  );
};

export const Desk: React.FC<{ lid: number }> = ({ lid }) => {
  const x = 330, y = GROUND;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <filter id="glow2" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="8" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
        </filter>
      </defs>
      <g filter="url(#glow2)" stroke="#fff" strokeLinecap="round" fill="none">
        {/* chair */}
        <polyline points={`${x - 80},${y - 230} ${x - 80},${y - 120} ${x + 10},${y - 120}`} strokeWidth={5} opacity={0.8} />
        <line x1={x - 60} y1={y - 120} x2={x - 60} y2={y} strokeWidth={5} opacity={0.8} />
        {/* desk */}
        <line x1={x + 40} y1={y - 165} x2={x + 560} y2={y - 165} strokeWidth={6} />
        <line x1={x + 70} y1={y - 165} x2={x + 70} y2={y} strokeWidth={5} opacity={0.8} />
        <line x1={x + 530} y1={y - 165} x2={x + 530} y2={y} strokeWidth={5} opacity={0.8} />
        {/* laptop: base + lid hinged */}
        <line x1={x + 190} y1={y - 169} x2={x + 450} y2={y - 169} strokeWidth={8} />
        <g transform={`translate(${x + 190},${y - 169}) scale(1,${Math.max(0.02, lid)})`}>
          <rect x={0} y={-230} width={260} height={230} rx={14} fill="#0f0f12" strokeWidth={6} />
        </g>
      </g>
      <text x={x + 320} y={y - 169 - 120 * lid} textAnchor="middle" fontFamily={INTER} fontWeight={800} fontSize={26} fill={ACCENT} opacity={lid}>new_business.txt ▌</text>
      {/* seated Rox */}
      <circle cx={x - 25} cy={y - 340} r={40} fill="#fff" />
      <rect x={x - 70} y={y - 290} width={95} height={150} rx={34} fill="#fff" />
      <polyline points={`${x},${y - 235} ${x + 100},${y - 195} ${x + 195},${y - 185}`} stroke="#fff" strokeWidth={13} fill="none" strokeLinecap="round" />
    </svg>
  );
};

// ---------------------------------------------------------------- main
export const RoxText: React.FC = () => {
  const { t } = useT();
  const tReal = at("reality");
  const tPut = at("put");
  const b = {
    s1: [0, 5.3],
    s2: [5.3, 8.7],
    s3: [8.7, 13.5],
    s4: [13.5, 16.6],
    s5: [16.6, 22.3],
    s6: [22.3, at("nobody's") - 0.1],
    s7: [at("nobody's") - 0.1, at("start", 2) - 0.1],
    s8: [at("start", 2) - 0.1, tReal - 0.05],
    s9: [tReal - 0.05, 35.2],
  };
  const tSwear = at("fucking");
  const hit = t >= tSwear && t < tSwear + 0.6;
  const k = hit ? Math.max(0, 1 - (t - tSwear) * 3) : 0;
  const standing = 1 - prog(t, tPut, tPut + 0.4);
  const dim = t >= b.s7[0] && t < b.s7[1] ? 0.45 : 1;
  const withPhone = t < b.s4[0];
  return (
    <AbsoluteFill style={{ background: INK }}>
      <Audio src={staticFile("rox/voice.wav")} endAt={Math.round(35.0 * ROX_FPS)} />
      {t >= b.s1[1] - 0.2 ? <Stage x={t < tPut ? 260 : 330} /> : null}
      <Rox x={260} a={standing * dim * prog(t, b.s1[1] - 0.1, b.s1[1] + 0.3)} phone={withPhone} shake={hit ? Math.sin(t * 100) * 10 * k : 0} tilt={hit ? -5 * k : 0} />
      <Scene from={b.s1[0]} to={b.s1[1]}><BedScene /><S1 /></Scene>
      <Scene from={b.s2[0]} to={b.s2[1]}><S2 from={b.s2[0]} /></Scene>
      <Scene from={b.s3[0]} to={b.s3[1]}><S3 from={b.s3[0]} /></Scene>
      <Scene from={b.s4[0]} to={b.s4[1]}><S4 /></Scene>
      <Scene from={b.s5[0]} to={b.s5[1]}><S5 from={b.s5[0]} /></Scene>
      <Scene from={b.s6[0]} to={b.s6[1]}><S6 /></Scene>
      <Scene from={b.s7[0]} to={b.s7[1]}><S7 from={b.s7[0]} /></Scene>
      <Scene from={b.s8[0]} to={b.s8[1]}><Checklist /></Scene>
      <Scene from={b.s9[0]} to={b.s9[1]}><S9 /></Scene>
      <Captions />
    </AbsoluteFill>
  );
};
