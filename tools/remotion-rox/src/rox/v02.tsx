import React from "react";
import { AbsoluteFill } from "remotion";
import { ACCENT, ANTON, Finale, Frame, GREEN, INK, MONO, PAPER, RED, Rox, Scene, Stage, clamp, mk, pop, prog, useT } from "./lib";
import data from "./b2/b2_02_coffee.json";

const D = mk(data);
export const V02_FRAMES = D.frames;

export const V02: React.FC = () => {
  const { t } = useT();
  const tRec = D.at("receipt"), tReal = D.at("reality");
  const L: { t0: number; txt: string; c?: string; big?: boolean }[] = [
    { t0: tRec + 0.1, txt: "THE DAILY GRIND CAFE" },
    { t0: tRec + 0.5, txt: "--------------------------" },
    { t0: D.at("seven"), txt: "LATTE ........... $7.00" },
    { t0: D.at("twelve"), txt: "APP (OPENED 1X) $12.00" },
    { t0: D.at("every"), txt: "x 365 DAYS" },
    { t0: D.at("grand"), txt: "TOTAL/YEAR  $2,555", c: RED, big: true },
    { t0: D.at("loyalty") - 0.3, txt: "YOU GET: LOYALTY CARD" },
    { t0: D.at("leaking") - 0.2, txt: "BROKE?  NO. LEAKING.", c: RED },
    { t0: D.at("benjamin") - 0.2, txt: "1 BENJAMIN/WK -> FUND", c: "#0a8f4e", big: true },
  ];
  const shown = L.filter((l) => t >= l.t0);
  const off = Math.max(0, shown.length * 64 - 760);
  const cupA = 1 - prog(t, tRec - 0.2, tRec + 0.1);
  const steam = (i: number) => Math.sin(t * 3 + i) * 12;
  const fund = prog(t, D.at("fund") - 0.4, D.at("fund") + 1.2);
  return (
    <Frame D={D} file="b2_02_coffee" cap="receipt" swears={[D.at("fucking"), D.at("muppet")]}>
      <Stage x={230} />
      <Rox x={230} t={t} pose={t < D.at("benjamin") ? "point" : t < tReal ? "stand" : "cheer"} />
      <Scene from={0} to={tRec + 0.3}>
        <AbsoluteFill style={{ opacity: cupA }}>
          <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
            <ellipse cx={680} cy={760} rx={220} ry={70} fill="#1e1e22" />
            <path d="M480 520 L880 520 L830 740 Q680 800 530 740 Z" fill="#f4f1ea" />
            <rect x={480} y={570} width={400} height={70} fill="#8b5a2b" />
            {[0, 1, 2].map((i) => (<path key={i} d={`M${600 + i * 80} 500 q ${steam(i)} -50 0 -100 t 0 -100`} stroke="#fff" strokeWidth={10} fill="none" opacity={0.5} strokeLinecap="round" />))}
          </svg>
          <div style={{ position: "absolute", left: 540, top: 880, fontFamily: ANTON, fontSize: 200, color: ACCENT, opacity: pop(t, 0.9) }}>$7</div>
        </AbsoluteFill>
      </Scene>
      <Scene from={tRec} to={tReal - 0.05}>
        <AbsoluteFill>
          <div style={{ position: "absolute", left: 390, top: 130, width: 640, height: 12, background: "#111", borderRadius: 8, boxShadow: "0 0 0 6px #2a2a2e" }} />
          <div style={{ position: "absolute", left: 410, top: 142, width: 530, height: 800, overflow: "hidden", transformOrigin: "top left", transform: "scale(1.18)" }}>
            <div style={{ background: PAPER, color: INK, fontFamily: MONO, fontWeight: 700, fontSize: 30, padding: "24px 20px", minHeight: 800, transform: `translateY(${-off}px)`, boxShadow: "0 10px 0 rgba(0,0,0,.3)" }}>
              {shown.map((l, i) => {
                const p = prog(t, l.t0, l.t0 + 0.25);
                return (<div key={i} style={{ height: 64, fontSize: l.big ? 34 : 30, color: l.c ?? INK, opacity: p, whiteSpace: "pre" }}>{l.txt}</div>);
              })}
            </div>
          </div>
          {t > D.at("fucking") && t < D.at("fucking") + 2.2 ? (
            <div style={{ position: "absolute", left: 430, top: 1010, fontFamily: ANTON, fontSize: 90, color: RED, border: `10px solid ${RED}`, padding: "0 22px", transform: `rotate(-9deg) scale(${pop(t, D.at("fucking"))})` }}>LATTE &gt; FUTURE</div>
          ) : null}
          {t > D.at("cancel") ? (
            <div style={{ position: "absolute", left: 560, top: 1020, fontFamily: ANTON, fontSize: 100, color: "#fff", background: RED, padding: "0 24px", transform: `rotate(5deg) scale(${pop(t, D.at("cancel"))})` }}>CANCEL</div>
          ) : null}
        </AbsoluteFill>
      </Scene>
      <Scene from={tReal - 0.05} to={99}>
        <Finale t0={tReal} />
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
          <rect x={560} y={660} width={300} height={400} rx={40} fill="none" stroke="#fff" strokeWidth={10} />
          <rect x={572} y={1060 - 380 * fund * 0.5} width={276} height={380 * fund * 0.5} rx={28} fill={GREEN} opacity={0.85} />
          <text x={710} y={640} textAnchor="middle" fontFamily={ANTON} fontSize={70} fill="#fff">THE FUND</text>
          {Array.from({ length: 6 }).map((_, i) => (<circle key={i} cx={620 + i * 40} cy={420 + ((t * 300 + i * 90) % 230)} r={24} fill={ACCENT} opacity={t > D.at("fund") - 0.6 ? 0.9 : 0} />))}
        </svg>
      </Scene>
    </Frame>
  );
};
