import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Anton";
import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import { loadFont as loadMono } from "@remotion/google-fonts/CourierPrime";
import { loadFont as loadDigi } from "@remotion/google-fonts/Orbitron";
import { loadFont as loadDot } from "@remotion/google-fonts/DotGothic16";

export const ANTON = loadFont().fontFamily;
export const INTER = loadInter("normal", { weights: ["500", "700", "800"], subsets: ["latin"] }).fontFamily;
export const MONO = loadMono("normal", { weights: ["400", "700"], subsets: ["latin"] }).fontFamily;
export const DIGI = loadDigi("normal", { weights: ["700", "900"], subsets: ["latin"] }).fontFamily;
export const DOT = loadDot("normal", { weights: ["400"], subsets: ["latin"], ignoreTooManyRequestsWarning: true } as any).fontFamily;

export const ACCENT = "#FFD23F";
export const RED = "#FF3B30";
export const INK = "#0B0B0D";
export const PAPER = "#F4F1EA";
export const GREEN = "#3DDC84";
export const GROUND = 1060;
export const FPS = 30;

export type W = { w: string; s: number; e: number };
export type Data = { dur: number; words: W[] };
export const clean = (s: string) => s.toLowerCase().replace(/[^a-z0-9']/g, "");
export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const ease = Easing.out(Easing.cubic);
export const prog = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], { ...clamp, easing: ease });
export const useT = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return { t: f / fps, f, fps };
};

// word-time lookup for one take
export const mk = (d: Data) => {
  const hit = (word: string, n: number) => {
    const hits = d.words.filter((x) => clean(x.w) === word);
    if (!hits.length) throw new Error(`word not found: ${word}`);
    return hits[Math.min(n, hits.length - 1)];
  };
  return {
    d,
    frames: Math.ceil((d.dur + 0.1) * FPS),
    at: (word: string, n = 0) => hit(word, n).s,
    end: (word: string, n = 0) => hit(word, n).e,
  };
};
export type Ctx = ReturnType<typeof mk>;

// ---------------------------------------------------------------- captions (variants)
const SWEAR = new Set(["fucking", "fuck", "wanker", "twat", "pathetic", "embarrassing", "glaring", "muppet", "sloth", "coward", "goblin", "cliche", "cliché", "sod"]);
const MASK: Record<string, string> = { fucking: "F*CKING", fuck: "F*CK", twat: "T*AT", wanker: "WANKER" };
const ACC = new Set(["money", "benjamin", "bucks", "grand", "choice", "start", "now", "never", "tonight", "today", "twenty", "ready"]);

const group = (words: W[]) => {
  const out: W[][] = [];
  let cur: W[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const gap = words[i + 1] ? words[i + 1].s - w.e : 9;
    if (cur.length >= 4 || /[.,!?]$/.test(w.w) || gap > 0.35) {
      out.push(cur);
      cur = [];
    }
  });
  if (cur.length) out.push(cur);
  return out;
};

export type Cap = "pop" | "receipt" | "bubble" | "digital" | "chat" | "ios" | "led" | "marker" | "type" | "tint";

const txt = (w: W) => (MASK[clean(w.w)] ?? w.w).replace(/[.,!?]$/, "");

export const Captions: React.FC<{ D: Ctx; v: Cap; top?: number; tint?: (t: number) => string }> = ({ D, v, top = 1380, tint }) => {
  const { t, fps } = useT();
  const gs = React.useMemo(() => group(D.d.words), [D]);
  const gi = gs.findIndex((g, i) => {
    const next = gs[i + 1] ? gs[i + 1][0].s : 99;
    return t >= g[0].s - 0.02 && t < Math.min(next, g[g.length - 1].e + 0.35);
  });
  if (gi < 0) return null;
  const g = gs[gi];
  const sw = g.some((w) => SWEAR.has(clean(w.w)));
  const wrap: React.CSSProperties = { position: "absolute", top, left: 40, width: 1000, display: "flex", flexWrap: "wrap", justifyContent: "center", gap: "6px 22px" };
  const popOf = (w: W) => (t >= w.s - 0.02 ? spring({ frame: (t - w.s) * fps, fps, config: { damping: 14, stiffness: 220, mass: 0.6 } }) : 0);

  if (v === "pop" || v === "tint") {
    const base = tint ? tint(t) : "#fff";
    return (
      <div style={wrap}>
        {g.map((w, i) => {
          const c = clean(w.w);
          const p = popOf(w);
          const s = SWEAR.has(c);
          return (
            <span key={i} style={{ fontFamily: ANTON, fontSize: s ? 118 : 96, lineHeight: 1.02, color: s ? RED : ACC.has(c) ? ACCENT : base, display: "inline-block", transform: `scale(${0.55 + 0.45 * p}) translateY(${(1 - p) * 30}px)`, opacity: Math.min(1, p * 1.6), textShadow: "0 6px 0 rgba(0,0,0,.55)", textTransform: "uppercase" }}>
              {txt(w)}
            </span>
          );
        })}
      </div>
    );
  }
  if (v === "marker") {
    return (
      <div style={wrap}>
        {g.map((w, i) => {
          const c = clean(w.w);
          const p = popOf(w);
          const hl = ACC.has(c) || SWEAR.has(c);
          const bar = prog(t, w.s, w.s + 0.18);
          return (
            <span key={i} style={{ position: "relative", fontFamily: ANTON, fontSize: 98, lineHeight: 1.1, color: hl ? INK : "#fff", opacity: Math.min(1, p * 2), textTransform: "uppercase", padding: "0 10px", transform: `translateY(${(1 - p) * 20}px)` }}>
              {hl ? <span style={{ position: "absolute", inset: "6px 0 2px 0", background: SWEAR.has(c) ? RED : ACCENT, transformOrigin: "left", transform: `scaleX(${bar})`, zIndex: -1 }} /> : null}
              {txt(w)}
            </span>
          );
        })}
      </div>
    );
  }
  if (v === "receipt") {
    const chars = g.map(txt).join(" ").toUpperCase();
    const shown = Math.floor(interpolate(t, [g[0].s, g[g.length - 1].e], [0, chars.length], clamp));
    return (
      <div style={{ ...wrap, top: top + 10 }}>
        <div style={{ background: PAPER, color: INK, fontFamily: MONO, fontWeight: 700, fontSize: 70, padding: "16px 36px", borderRadius: 6, boxShadow: "0 14px 0 rgba(0,0,0,.4)", transform: `rotate(${-1.2}deg)`, minWidth: 640, textAlign: "center", clipPath: "polygon(0 0,100% 0,100% 92%,96% 100%,92% 92%,88% 100%,84% 92%,80% 100%,76% 92%,72% 100%,68% 92%,64% 100%,60% 92%,56% 100%,52% 92%,48% 100%,44% 92%,40% 100%,36% 92%,32% 100%,28% 92%,24% 100%,20% 92%,16% 100%,12% 92%,8% 100%,4% 92%,0 100%)", paddingBottom: 34 }}>
          <span style={{ color: sw ? RED : INK }}>{chars.slice(0, shown)}</span>
          <span style={{ opacity: 0.25 }}>{chars.slice(shown)}</span>
        </div>
      </div>
    );
  }
  if (v === "bubble") {
    const p = prog(t, g[0].s - 0.02, g[0].s + 0.2);
    return (
      <div style={{ ...wrap, top: top + 10 }}>
        <div style={{ position: "relative", background: "#fff", color: INK, borderRadius: 60, padding: "20px 50px", fontFamily: ANTON, fontSize: 88, textTransform: "uppercase", transform: `scale(${0.7 + 0.3 * p})`, opacity: p }}>
          {g.map((w, i) => (
            <span key={i} style={{ color: SWEAR.has(clean(w.w)) ? RED : INK, opacity: t >= w.s - 0.02 ? 1 : 0.15 }}>{txt(w)} </span>
          ))}
          <div style={{ position: "absolute", left: 80, top: -40, width: 34, height: 34, borderRadius: 34, background: "#fff" }} />
          <div style={{ position: "absolute", left: 50, top: -78, width: 20, height: 20, borderRadius: 20, background: "#fff" }} />
        </div>
      </div>
    );
  }
  if (v === "digital") {
    return (
      <div style={{ ...wrap, top: top + 10 }}>
        <div style={{ fontFamily: DIGI, fontWeight: 900, fontSize: 84, letterSpacing: 4, color: sw ? "#ff8a80" : "#ff4a3d", textShadow: "0 0 24px #ff2b1d, 0 0 60px #ff2b1d", textTransform: "uppercase", textAlign: "center", background: "#120505", padding: "14px 30px", borderRadius: 18, border: "3px solid #3a1210" }}>
          {g.map((w, i) => (<span key={i} style={{ opacity: t >= w.s - 0.02 ? 1 : 0.12 }}>{txt(w)} </span>))}
        </div>
      </div>
    );
  }
  if (v === "chat") {
    const list = gs.slice(Math.max(0, gi - 1), gi + 1);
    return (
      <div style={{ position: "absolute", top: top - 30, left: 70, width: 940, display: "flex", flexDirection: "column", gap: 14 }}>
        {list.map((gg, k) => {
          const isNow = k === list.length - 1;
          const p = isNow ? prog(t, gg[0].s - 0.02, gg[0].s + 0.15) : 1;
          const mine = (gi - (list.length - 1 - k)) % 2 === 0;
          return (
            <div key={gg[0].s} style={{ alignSelf: mine ? "flex-end" : "flex-start", background: mine ? "#1B8CFF" : "#2b2b30", color: "#fff", fontFamily: INTER, fontWeight: 800, fontSize: 60, padding: "16px 34px", borderRadius: 44, opacity: p * (isNow ? 1 : 0.55), transform: `scale(${0.8 + 0.2 * p})`, transformOrigin: mine ? "right bottom" : "left bottom" }}>
              {gg.filter((w) => t >= w.s - 0.02 || !isNow).map(txt).join(" ")}
            </div>
          );
        })}
      </div>
    );
  }
  if (v === "ios") {
    const p = prog(t, g[0].s - 0.02, g[0].s + 0.15);
    return (
      <div style={{ position: "absolute", top: top - 10, left: 60, width: 960, background: "rgba(40,40,46,.96)", borderRadius: 44, padding: "26px 40px", transform: `translateY(${(1 - p) * 60}px)`, opacity: p }}>
        <div style={{ fontFamily: INTER, fontWeight: 700, fontSize: 28, color: "#9a9aa2", marginBottom: 8 }}>SCREEN TIME · now</div>
        <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 66, color: sw ? RED : "#fff", lineHeight: 1.1 }}>
          {g.filter((w) => t >= w.s - 0.02).map(txt).join(" ")}
        </div>
      </div>
    );
  }
  if (v === "led") {
    return (
      <div style={{ ...wrap, top: top + 10 }}>
        <div style={{ fontFamily: DOT, fontSize: 92, color: sw ? "#ff6a4d" : "#ffb020", textShadow: "0 0 18px rgba(255,160,20,.8)", textTransform: "uppercase", textAlign: "center", background: "#0a0a0a", padding: "18px 34px", borderRadius: 16, border: "6px solid #1d1d1d", letterSpacing: 3 }}>
          {g.filter((w) => t >= w.s - 0.02).map(txt).join(" ")}
        </div>
      </div>
    );
  }
  // type: whole phrase, upcoming dim, caret
  return (
    <div style={{ ...wrap, top: top + 10 }}>
      <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 80, color: "#fff", textAlign: "center", lineHeight: 1.15, background: "rgba(0,0,0,.55)", padding: "12px 28px", borderRadius: 10 }}>
        {g.map((w, i) => (
          <span key={i} style={{ opacity: t >= w.s - 0.02 ? 1 : 0.28, color: SWEAR.has(clean(w.w)) && t >= w.s ? RED : "#fff" }}>{txt(w)} </span>
        ))}
        <span style={{ borderLeft: `8px solid ${ACCENT}`, opacity: Math.floor(t * 3) % 2 ? 0 : 1 }} />
      </div>
    </div>
  );
};

// ---------------------------------------------------------------- shared frame (audio, slam zoom + flash on swears)
export const Frame: React.FC<{ D: Ctx; file: string; cap: Cap; swears?: number[]; bg?: string; capTop?: number; tint?: (t: number) => string; children: React.ReactNode }> = ({ D, file, cap, swears = [], bg = INK, capTop, tint, children }) => {
  const { t } = useT();
  let k = 0;
  let flash = 0;
  swears.forEach((s) => {
    if (t >= s) {
      k = Math.max(k, Math.max(0, 1 - (t - s) * 3.2));
      flash = Math.max(flash, Math.max(0, 0.5 * (1 - (t - s) / 0.14)));
    }
  });
  return (
    <AbsoluteFill style={{ background: bg }}>
      <Audio src={staticFile(`rox/b2/${file}.wav`)} />
      <AbsoluteFill style={{ transform: `translateY(110px) scale(${1 + 0.05 * k}) translateX(${Math.sin(t * 110) * 9 * k}px)` }}>{children}</AbsoluteFill>
      <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
      <Captions D={D} v={cap} top={capTop} tint={tint} />
    </AbsoluteFill>
  );
};

export const Scene: React.FC<{ from: number; to: number; children: React.ReactNode }> = ({ from, to, children }) => {
  const { t } = useT();
  if (t < from || t >= to) return null;
  const inP = prog(t, from, from + 0.18);
  const outP = prog(t, to - 0.12, to);
  return <AbsoluteFill style={{ opacity: inP * (1 - outP), transform: `scale(${1 + (1 - inP) * 0.04})` }}>{children}</AbsoluteFill>;
};

export const Stage: React.FC<{ x: number; a?: number }> = ({ x, a = 1 }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: a }}>
    <defs>
      <linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#fff" stopOpacity="0.20" /><stop offset="1" stopColor="#fff" stopOpacity="0.02" /></linearGradient>
    </defs>
    <polygon points={`${x - 50},0 ${x + 50},0 ${x + 300},${GROUND} ${x - 300},${GROUND}`} fill="url(#cone)" />
    <line x1={40} y1={GROUND} x2={1040} y2={GROUND} stroke="#3a3a40" strokeWidth={3} strokeDasharray="14 14" />
  </svg>
);

export type Pose = "stand" | "phone" | "point" | "slump" | "cheer" | "sit" | "walk";
// the Rox figure: head circle + capsule body, optional arm poses
export const Rox: React.FC<{ x: number; u?: number; a?: number; pose?: Pose; shake?: number; tilt?: number; y?: number; flip?: boolean; t?: number }> = ({ x, u = 330, a = 1, pose = "stand", shake = 0, tilt = 0, y = GROUND, flip, t = 0 }) => {
  const seated = pose === "sit";
  const bodyH = seated ? u * 0.42 : u * 0.5;
  const bodyTop = seated ? y - u * 0.62 : y - u * 0.82;
  const headY = bodyTop - u * 0.14 + (pose === "slump" ? u * 0.06 : 0);
  const sx = flip ? -1 : 1;
  const sh = bodyTop + u * 0.1;
  const arm = (x2: number, y2: number, x3: number, y3: number) => <polyline points={`${x + sx * u * 0.08},${sh} ${x + sx * x2},${y2} ${x + sx * x3},${y3}`} stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" />;
  const swing = Math.sin(t * 9) * u * 0.06;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: a, transform: `translateX(${shake}px)` }}>
      <defs>
        <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
      </defs>
      <g filter="url(#glow)" transform={`rotate(${tilt} ${x} ${y})`}>
        {pose === "walk" ? (
          <g>
            <line x1={x - u * 0.04} y1={y - u * 0.32} x2={x - u * 0.12 + swing} y2={y} stroke="#fff" strokeWidth={10} strokeLinecap="round" />
            <line x1={x + u * 0.04} y1={y - u * 0.32} x2={x + u * 0.12 - swing} y2={y} stroke="#fff" strokeWidth={10} strokeLinecap="round" />
          </g>
        ) : null}
        <circle cx={x} cy={headY} r={u * 0.115} fill="#fff" />
        <rect x={x - u * 0.15} y={bodyTop} width={u * 0.3} height={bodyH} rx={u * 0.14} fill="#fff" />
        {pose === "phone" ? (<g>{arm(u * 0.28, bodyTop + u * 0.22, u * 0.3, headY - u * 0.02)}<rect x={x + sx * u * 0.25 - (flip ? u * 0.1 : 0)} y={headY - u * 0.12} width={u * 0.1} height={u * 0.17} rx={7} fill="#9ad1ff" /></g>) : null}
        {pose === "point" ? arm(u * 0.3, sh + u * 0.02, u * 0.52, sh - u * 0.1) : null}
        {pose === "cheer" ? (<g>{arm(u * 0.26, sh - u * 0.12, u * 0.34, headY - u * 0.28)}<polyline points={`${x - sx * u * 0.08},${sh} ${x - sx * u * 0.26},${sh - u * 0.12} ${x - sx * u * 0.34},${headY - u * 0.28}`} stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>) : null}
        {pose === "slump" ? arm(u * 0.14, sh + u * 0.16, u * 0.1, sh + u * 0.34) : null}
        {pose === "stand" || pose === "walk" ? arm(u * 0.16, sh + u * 0.14, u * 0.2, sh + u * 0.32) : null}
      </g>
    </svg>
  );
};

// a phone card used by several scenes
export const Phone: React.FC<{ children: React.ReactNode; left?: number; top?: number; scale?: number }> = ({ children, left = 505, top = 150, scale = 0.62 }) => (
  <div style={{ position: "absolute", left, top, width: 700, height: 1040, borderRadius: 74, background: "#050507", border: "10px solid #26262b", boxShadow: "0 0 80px rgba(255,255,255,0.10)", overflow: "hidden", transformOrigin: "top left", transform: `scale(${scale})` }}>
    {children}
  </div>
);
export const StatusBar: React.FC<{ time: string; battery?: string; low?: boolean }> = ({ time, battery = "78%", low }) => (
  <div style={{ display: "flex", justifyContent: "space-between", padding: "26px 44px 0", fontFamily: INTER, fontWeight: 700, fontSize: 28, color: "#fff" }}>
    <span>{time}</span><span style={{ color: low ? RED : "#fff" }}>{battery}</span>
  </div>
);
export const pop = (t: number, t0: number, fps = 30) => (t >= t0 ? spring({ frame: (t - t0) * fps, fps, config: { damping: 13, stiffness: 200, mass: 0.7 } }) : 0);

export const Finale: React.FC<{ t0: number; sub?: string }> = ({ t0, sub }) => {
  const { t } = useT();
  const p = pop(t, t0);
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 170 }}>
      <div style={{ fontFamily: ANTON, fontSize: 118, color: "#fff", textAlign: "center", lineHeight: 1.05, opacity: p, transform: `scale(${0.8 + 0.2 * p})`, textShadow: "0 8px 0 rgba(0,0,0,.5)" }}>
        REALITY IS<br /><span style={{ color: ACCENT }}>YOUR CHOICE.</span>
      </div>
      {sub ? <div style={{ marginTop: 20, fontFamily: INTER, fontWeight: 800, fontSize: 40, color: "#fff", opacity: prog(t, t0 + 1, t0 + 1.4) * 0.8 }}>{sub}</div> : null}
    </AbsoluteFill>
  );
};
