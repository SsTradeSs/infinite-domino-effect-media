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

// A phone body for scenes that live on a screen
const Phone: React.FC<{ children: React.ReactNode; push?: number; slideOut?: number }> = ({ children, push = 0, slideOut = 0 }) => (
  <div
    style={{
      position: "absolute",
      left: 190,
      top: 150 + slideOut * 2100,
      width: 700,
      height: 1040,
      borderRadius: 74,
      background: "#050507",
      border: "10px solid #26262b",
      boxShadow: "0 40px 120px rgba(0,0,0,0.7)",
      overflow: "hidden",
      transform: `scale(${1 + push * 0.05})`,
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
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", gap: 26, flexDirection: "column", paddingBottom: 520 }}>
      {items.map((it, i) => {
        const p = t >= it.t0 ? spring({ frame: (t - it.t0) * fps, fps, config: { damping: 13, stiffness: 200, mass: 0.7 } }) : 0;
        return (
          <div
            key={i}
            style={{
              width: 800,
              padding: "30px 0",
              textAlign: "center",
              fontFamily: ANTON,
              fontSize: 120,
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
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingBottom: 560 }}>
      <div style={{ width: 860, fontFamily: INTER }}>
        <div style={{ fontFamily: ANTON, fontSize: 70, color: "#fff", opacity: 0.8, marginBottom: 18 }}>LOADING…</div>
        <div style={{ position: "relative", height: 74, marginBottom: 26 }}>
          <div style={{ position: "absolute", fontFamily: ANTON, fontSize: 120, color: "#fff", opacity: 1 - flip, textDecoration: "line-through", textDecorationColor: RED, textDecorationThickness: 10 }}>MONEY</div>
          <div style={{ position: "absolute", fontFamily: ANTON, fontSize: 120, color: ACCENT, opacity: flip, transform: `translateY(${(1 - flip) * 40}px)` }}>PERMISSION</div>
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
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingBottom: 520 }}>
        <div style={{ position: "relative", transform: `scale(${slam}) translateX(${hit ? Math.sin(t * 110) * 12 * k : 0}px)` }}>
          <div style={{ fontFamily: ANTON, fontSize: 158, color: hit ? RED : ACCENT, textAlign: "center", lineHeight: 1 }}>PERMISSION</div>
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

// ---------------------------------------------------------------- S8: calendar -> TONIGHT
const S8: React.FC<{ from: number }> = ({ from }) => {
  const { t, fps } = useT();
  const tTonight = at("tonight");
  const days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"];
  const hot = t >= tTonight - 0.05;
  const p = hot ? spring({ frame: (t - tTonight) * fps, fps, config: { damping: 12, stiffness: 180 } }) : 0;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 240 }}>
      <div style={{ display: "flex", gap: 14 }}>
        {days.map((d, i) => (
          <div key={d} style={{ width: 118, height: 160, borderRadius: 22, background: "#1c1c20", color: "#fff", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: ANTON, fontSize: 46, opacity: 0.35 + (i < 3 ? 0 : 0.2), textDecoration: !hot ? "none" : "line-through", textDecorationColor: RED, textDecorationThickness: 6 }}>
            {d}
          </div>
        ))}
      </div>
      <div style={{ marginTop: 90, fontFamily: ANTON, fontSize: 240, lineHeight: 1, color: INK, background: ACCENT, padding: "10px 60px", borderRadius: 30, transform: `scale(${0.3 + 0.7 * p}) rotate(${-3 * p}deg)`, opacity: hot ? 1 : 0 }}>
        TONIGHT
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- S9: finale
const S9: React.FC<{ from: number }> = ({ from }) => {
  const { t, fps } = useT();
  const tReal = at("reality");
  const tPut = at("put");
  const downP = prog(t, tPut, tPut + 0.6);
  const lid = prog(t, at("open") - 0.1, at("open") + 0.9);
  const rp = t >= tReal ? spring({ frame: (t - tReal) * fps, fps, config: { damping: 16, stiffness: 160 } }) : 0;
  return (
    <>
      <AbsoluteFill style={{ alignItems: "center", paddingTop: 220 }}>
        <div style={{ fontFamily: ANTON, fontSize: 118, color: "#fff", textAlign: "center", lineHeight: 1.05, opacity: rp * (1 - downP), transform: `scale(${0.8 + 0.2 * rp})` }}>
          REALITY IS<br /><span style={{ color: ACCENT }}>YOUR CHOICE.</span>
        </div>
      </AbsoluteFill>
      {t >= tPut ? (
        <>
          <Phone slideOut={downP}>
            <StatusBar time="1:58" battery="2%" low />
          </Phone>
          {/* laptop opening */}
          <div style={{ position: "absolute", left: 130, top: 700, width: 820, height: 500, perspective: 1600 }}>
            <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 36, background: "#3a3a40", borderRadius: "0 0 40px 40px" }} />
            <div style={{ position: "absolute", left: 60, right: 60, bottom: 36, height: 440, background: "#0f0f12", border: "10px solid #3a3a40", borderRadius: 24, transformOrigin: "bottom", transform: `rotateX(${-(1 - lid) * 84}deg)`, display: "flex", alignItems: "center", justifyContent: "center" }}>
              <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 40, color: ACCENT, opacity: lid }}>new_business.txt ▌</div>
            </div>
          </div>
        </>
      ) : null}
    </>
  );
};

// ---------------------------------------------------------------- main
export const RoxText: React.FC = () => {
  const b = {
    s1: [0, 5.3],
    s2: [5.3, 8.7],
    s3: [8.7, 13.5],
    s4: [13.5, 16.6],
    s5: [16.6, 22.3],
    s6: [22.3, 26.3],
    s7: [26.3, 29.6],
    s8: [29.6, 31.2],
    s9: [31.2, 35.2],
  };
  // finale: calendar sits before "reality"; recompute using the words
  const tReal = at("reality");
  b.s8 = [26.3 + 0, tReal - 0.05];
  b.s7 = [at("nobody's") - 0.1, at("start", 2) - 0.1];
  b.s9 = [tReal - 0.05, 35.2];
  b.s8 = [at("start", 2) - 0.1, tReal - 0.05];
  b.s6 = [b.s6[0], b.s7[0]];
  return (
    <AbsoluteFill style={{ background: INK }}>
      <Audio src={staticFile("rox/voice.wav")} endAt={Math.round(35.0 * ROX_FPS)} />
      <Scene from={b.s1[0]} to={b.s1[1]}><S1 /></Scene>
      <Scene from={b.s2[0]} to={b.s2[1]}><S2 from={b.s2[0]} /></Scene>
      <Scene from={b.s3[0]} to={b.s3[1]}><S3 from={b.s3[0]} /></Scene>
      <Scene from={b.s4[0]} to={b.s4[1]}><S4 /></Scene>
      <Scene from={b.s5[0]} to={b.s5[1]}><S5 from={b.s5[0]} /></Scene>
      <Scene from={b.s6[0]} to={b.s6[1]}><S6 /></Scene>
      <Scene from={b.s7[0]} to={b.s7[1]}><S7 from={b.s7[0]} /></Scene>
      <Scene from={b.s8[0]} to={b.s8[1]}><S8 from={b.s8[0]} /></Scene>
      <Scene from={b.s9[0]} to={b.s9[1]}><S9 from={b.s9[0]} /></Scene>
      <Captions />
    </AbsoluteFill>
  );
};
