import React from "react";
import { AbsoluteFill } from "remotion";
import { ACCENT, ANTON, DIGI, Finale, Frame, GREEN, INK, INTER, PAPER, RED, Rox, Scene, Stage, mk, pop, prog, useT } from "./lib";
import data from "./b2/b2_09_headstart.json";

const D = mk(data);
export const V09_FRAMES = D.frames;

const Car: React.FC = () => (
  <svg viewBox="0 0 400 160" width={520} height={208}>
    <path d="M20 110 Q30 70 110 62 L190 40 Q250 38 290 62 L360 72 Q390 80 385 110 Z" fill="#ffd23f" />
    <path d="M130 66 L195 46 Q240 46 272 66 Z" fill="#18222e" />
    <circle cx={105} cy={115} r={30} fill="#111" /><circle cx={105} cy={115} r={14} fill="#888" />
    <circle cx={305} cy={115} r={30} fill="#111" /><circle cx={305} cy={115} r={14} fill="#888" />
  </svg>
);

export const V09: React.FC = () => {
  const { t } = useT();
  const tNoth = D.at("nothing"), tReal = D.at("reality"), tCar = D.at("car"), tStop = D.at("stop"), t24 = D.at("24"), tFuck = D.at("fucking");
  const ledger = [
    { l: "YEARS OF NOTHING", v: 5, t0: D.at("five") },
    { l: "FAILED IDEAS", v: 10, t0: D.at("ten") },
    { l: "NIGHTS GRINDING", v: 200, t0: D.at("two") },
    { l: "PAID FOR IT", v: 50, t0: D.at("50"), money: true },
  ];
  const hide = prog(t, D.at("see", 0) + 0.2, D.at("see", 0) + 0.8) * (1 - prog(t, tCar, tCar + 0.2)) ;
  const dim = prog(t, D.at("see", 0), D.at("see", 0) + 0.6) * (1 - prog(t, tCar + 0.1, tCar + 0.5)) + prog(t, D.at("see", 1) - 0.2, D.at("see", 1) + 0.4);
  return (
    <Frame D={D} file="b2_09_headstart" cap="marker" swears={[tFuck]}>
      <Stage x={170} />
      <Rox x={170} t={t} u={340} pose={t < tNoth ? "slump" : t < tStop ? "point" : t < tReal ? "stand" : "cheer"} />
      <Scene from={0} to={tStop - 0.1}>
        <AbsoluteFill>
          {/* the flex post */}
          <div style={{ position: "absolute", left: 340, top: 130, width: 700, background: "#fff", borderRadius: 24, overflow: "hidden", fontFamily: INTER, color: INK, boxShadow: "0 20px 60px rgba(0,0,0,.5)", transform: `scale(${1 - 0.05 * dim})`, transformOrigin: "top left" }}>
            <div style={{ display: "flex", gap: 14, alignItems: "center", padding: 18 }}><div style={{ width: 54, height: 54, borderRadius: 54, background: "#bbb" }} /><b style={{ fontSize: 30 }}>some_bloke</b></div>
            <div style={{ height: 380, background: "linear-gradient(180deg,#9ad1ff,#e9f4ff)", display: "flex", alignItems: "center", justifyContent: "center", transform: `translateX(${(1 - pop(t, 0.2)) * 400}px)` }}><Car /></div>
            <div style={{ padding: 20, fontWeight: 800, fontSize: 30 }}>♥ 48,213 · Blessed. #grind</div>
          </div>
          {/* the ledger you don't see */}
          <div style={{ position: "absolute", left: 340, top: 700, width: 700, background: "#16161a", borderRadius: 24, border: "4px solid #2a2a30", padding: "22px 28px", opacity: hide + (t > D.at("see", 1) - 0.2 ? 1 - prog(t, tStop - 0.3, tStop - 0.1) : 0) }}>
            <div style={{ fontFamily: ANTON, fontSize: 52, color: ACCENT, marginBottom: 8 }}>WHAT YOU DON'T SEE</div>
            {ledger.map((r, i) => {
              const val = Math.round(prog(t, r.t0, r.t0 + 1.0) * r.v);
              return (<div key={i} style={{ display: "flex", justifyContent: "space-between", fontFamily: INTER, fontWeight: 800, fontSize: 36, color: t >= r.t0 ? "#fff" : "#444", marginBottom: 6 }}><span>{r.l}</span><span style={{ color: r.money ? RED : "#fff", fontFamily: ANTON, fontSize: 48 }}>{r.money ? "$" : ""}{t >= r.t0 ? val : 0}</span></div>);
            })}
          </div>
        </AbsoluteFill>
      </Scene>
      <Scene from={tStop - 0.1} to={tReal - 0.05}>
        <AbsoluteFill>
          <div style={{ position: "absolute", left: 360, top: 180, display: "flex", gap: 40, alignItems: "flex-end" }}>
            <div style={{ opacity: pop(t, D.at("chapter", 0)), transform: `scale(${pop(t, D.at("chapter", 0))})` }}>
              <div style={{ width: 230, height: 120, background: PAPER, borderRadius: 10, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: ANTON, fontSize: 52, color: INK }}>CH. 1</div>
              <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 30, color: "#fff", textAlign: "center", marginTop: 8 }}>YOURS</div>
            </div>
            <div style={{ fontFamily: ANTON, fontSize: 80, color: RED, opacity: pop(t, D.at("chapter", 1)) }}>≠</div>
            <div style={{ opacity: pop(t, D.at("chapter", 1)), transform: `scale(${pop(t, D.at("chapter", 1))})` }}>
              {[0, 1, 2, 3, 4, 5].map((i) => (<div key={i} style={{ width: 230 + (i % 2) * 14, height: 64, background: i % 2 ? "#ffd23f" : PAPER, borderRadius: 8, marginTop: 6, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: ANTON, fontSize: 36, color: INK }}>{i === 0 ? "CH. 20" : ""}</div>))}
              <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 30, color: "#fff", textAlign: "center", marginTop: 8 }}>HIS</div>
            </div>
          </div>
          {t > t24 - 0.2 ? (
            <div style={{ position: "absolute", left: 360, top: 740, width: 640, background: "#0e0505", border: "8px solid #2a1210", borderRadius: 24, padding: "10px 28px", transform: `scale(${pop(t, t24 - 0.2)})` }}>
              <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 32, color: "#fff", opacity: 0.7 }}>SAME HOURS HE STARTED WITH</div>
              <div style={{ fontFamily: DIGI, fontWeight: 900, fontSize: 120, color: GREEN, textShadow: "0 0 24px #1fbd6a" }}>24:00</div>
            </div>
          ) : null}
        </AbsoluteFill>
      </Scene>
      <Scene from={tReal - 0.05} to={99}>
        <Finale t0={tReal} />
        <div style={{ position: "absolute", left: 360, top: 560, width: 640 }}>
          <div style={{ fontFamily: ANTON, fontSize: 80, color: GREEN, opacity: pop(t, D.at("start", 1)) }}>YEAR 1 / 5 ▶</div>
          <div style={{ display: "flex", gap: 10, marginTop: 14 }}>{[0, 1, 2, 3, 4].map((i) => (<div key={i} style={{ flex: 1, height: 40, borderRadius: 10, background: i === 0 ? GREEN : "#2a2a30", opacity: pop(t, D.at("five", 1) + i * 0.12) }} />))}</div>
        </div>
      </Scene>
    </Frame>
  );
};
