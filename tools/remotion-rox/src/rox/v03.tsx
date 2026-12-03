import React from "react";
import { AbsoluteFill, interpolate } from "remotion";
import { ACCENT, ANTON, DIGI, Finale, Frame, INK, INTER, Rox, Scene, clamp, mk, pop, prog, useT } from "./lib";
import data from "./b2/b2_03_lockin.json";

const D = mk(data);
export const V03_FRAMES = D.frames;
const CY = "#47d7ff", OR = "#ff8a3d";
const MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"];

export const V03: React.FC = () => {
  const { t } = useT();
  const tFF = D.at("forward"), tReal = D.at("reality"), tBreak = D.at("break"), tRes = D.at("result"), tPhone = D.at("phone"), tTired = D.at("tired");
  const m = Math.floor(interpolate(t, [tFF - 0.2, tFF + 1.6], [0, 11], clamp));
  const split = 1 - prog(t, tReal - 0.15, tReal + 0.35);
  const tint = (tt: number) => (tt > tPhone && tt < tTired - 0.4 ? CY : tt >= tTired - 0.4 && tt < D.at("crime") ? OR : "#fff");
  const digits = "(555) 010-4477";
  const nd = Math.floor(interpolate(t, [tPhone, tPhone + 1.6], [0, digits.length], clamp));
  const tick = (c: string, w: number) => (<div style={{ width: w, height: 14, background: c, borderRadius: 7 }} />);
  return (
    <Frame D={D} file="b2_03_lockin" cap="tint" tint={tint} swears={[D.at("fucking"), D.at("twat")]}>
      <Scene from={0} to={tReal + 0.5}>
        <AbsoluteFill style={{ opacity: split }}>
          <div style={{ position: "absolute", left: 0, top: 120, width: 540, height: 1020, background: "linear-gradient(180deg,#06222b,#0a0a0d)" }} />
          <div style={{ position: "absolute", left: 540, top: 120, width: 540, height: 1020, background: "linear-gradient(180deg,#2b1406,#0a0a0d)" }} />
          <div style={{ position: "absolute", left: 538, top: 120, width: 4, height: 1020, background: "#fff" }} />
          <div style={{ position: "absolute", left: 30, top: 140, fontFamily: ANTON, fontSize: 80, color: CY }}>LOCK-IN</div>
          <div style={{ position: "absolute", right: 30, top: 140, fontFamily: ANTON, fontSize: 80, color: OR }}>SOFT LIFE</div>
          <div style={{ position: "absolute", left: 40, top: 270, width: 1000, display: "flex", gap: 6, justifyContent: "center" }}>
            {MONTHS.map((mm, i) => (<div key={i} style={{ flex: 1, textAlign: "center", fontFamily: INTER, fontWeight: 800, fontSize: 26, color: i <= m ? "#fff" : "#555" }}>{mm}{tick(i <= m ? (i < 6 ? "#fff" : ACCENT) : "#333", 74)}</div>))}
          </div>
          <div style={{ position: "absolute", left: 40, top: 400, width: 460, fontFamily: ANTON, fontSize: 64, color: CY, opacity: pop(t, tRes), transform: `scale(${0.8 + 0.2 * pop(t, tRes)})` }}>“I DESERVE A RESULT.”</div>
          <div style={{ position: "absolute", left: 580, top: 400, width: 460, fontFamily: ANTON, fontSize: 64, color: OR, opacity: pop(t, tBreak), transform: `scale(${0.8 + 0.2 * pop(t, tBreak)})` }}>“I DESERVE A BREAK.”</div>
          {/* figures */}
          <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
            <line x1={40} y1={1060} x2={1040} y2={1060} stroke="#3a3a40" strokeWidth={3} strokeDasharray="14 14" />
            <rect x={190} y={880} width={190} height={14} fill="#fff" /><rect x={230} y={1000} width={12} height={60} fill="#fff" /><rect x={330} y={1000} width={12} height={60} fill="#fff" />
            <rect x={300} y={790} width={100} height={90} rx={8} fill="#0f0f12" stroke={CY} strokeWidth={5} />
            <rect x={620} y={985} width={400} height={50} rx={12} fill="#2b2b30" />
            <rect x={640} y={940} width={120} height={50} rx={22} fill="#3a3a44" />
          </svg>
          <Rox x={200} u={270} pose="sit" y={1000} t={t} />
          <Rox x={790} u={260} pose="stand" y={1000} tilt={86} t={t} />
          <div style={{ position: "absolute", left: 90, top: 1100, fontFamily: DIGI, fontWeight: 900, fontSize: 36, color: CY, opacity: t > tPhone ? 1 : 0 }}>$ {digits.slice(0, nd)}</div>
          <div style={{ position: "absolute", left: 650, top: 1100, fontFamily: DIGI, fontWeight: 900, fontSize: 36, color: OR, opacity: t > tTired ? 1 : 0 }}>$ 12.40</div>
        </AbsoluteFill>
      </Scene>
      <Scene from={tReal - 0.1} to={99}>
        <Finale t0={tReal} />
        <AbsoluteFill style={{ top: 400, alignItems: "center" }}>
          <div style={{ fontFamily: ANTON, fontSize: 120, color: CY, opacity: pop(t, D.at("pick")), transform: `scale(${pop(t, D.at("pick"))})` }}>PICK YOUR DECEMBER</div>
        </AbsoluteFill>
        <Rox x={330} t={t} pose="cheer" />
      </Scene>
    </Frame>
  );
};
