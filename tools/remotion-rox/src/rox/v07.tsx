import React from "react";
import { AbsoluteFill, interpolate } from "remotion";
import { ACCENT, ANTON, Finale, Frame, GREEN, INK, INTER, RED, Rox, Scene, Stage, clamp, mk, pop, prog, useT } from "./lib";
import data from "./b2/b2_07_screentime.json";

const D = mk(data);
export const V07_FRAMES = D.frames;
const APPS = [["Instagram", 192, "#e1306c"], ["TikTok", 108, "#25f4ee"], ["YouTube", 55, "#ff0033"], ["Other", 45, "#8e8e93"]] as const;
const DAYS = [6.1, 7.2, 6.5, 7.0, 6.9, 6.3, 6.7];

export const V07: React.FC = () => {
  const { t } = useT();
  const tSix = D.at("six"), tDay = D.at("day"), tJob = D.at("job"), t46 = D.at("46"), tTrade = D.at("trade"), tBook = D.at("book"), tThumb = D.at("thumb"), tGlare = D.at("glaring"), tReal = D.at("reality"), tHalf = D.at("half");
  const grow = prog(t, tSix - 0.5, tDay);
  const halve = prog(t, tHalf, tHalf + 1.2);
  const k = 1 - 0.5 * halve;
  const mins = Math.round(400 * grow * k);
  const total = `${Math.floor(mins / 60)}h ${String(mins % 60).padStart(2, "0")}m`;
  const chips = [["A TRADE", tTrade], ["A BUSINESS", D.at("business")], ["A BOOK", tBook]] as const;
  return (
    <Frame D={D} file="b2_07_screentime" cap="ios" swears={[D.at("fucking")]} bg="#000" capTop={1250}>
      <Stage x={170} />
      <Rox x={170} t={t} u={340} pose={t < tHalf ? "slump" : t < tReal ? "point" : "cheer"} />
      <Scene from={0} to={tReal - 0.05}>
        <AbsoluteFill>
          <div style={{ position: "absolute", left: 320, top: 120, width: 720, background: "#1c1c1e", borderRadius: 40, padding: 32, fontFamily: INTER, color: "#fff" }}>
            <div style={{ fontWeight: 700, fontSize: 28, color: "#9a9aa2" }}>SCREEN TIME · DAILY AVERAGE</div>
            <div style={{ fontFamily: ANTON, fontSize: 150, color: t > tGlare ? RED : "#fff", lineHeight: 1.1, margin: "6px 0 14px" }}>{total}</div>
            <div style={{ display: "flex", gap: 10, alignItems: "flex-end", height: 170 }}>
              {DAYS.map((d, i) => (<div key={i} style={{ flex: 1, height: d * 22 * grow * k, background: "#2f7cf6", borderRadius: 8 }} />))}
            </div>
            <div style={{ marginTop: 24 }}>
              {APPS.map(([n, m, c], i) => (
                <div key={i} style={{ marginBottom: 14 }}>
                  <div style={{ display: "flex", justifyContent: "space-between", fontWeight: 700, fontSize: 28 }}><span>{n}</span><span style={{ color: "#9a9aa2" }}>{Math.floor((m * grow * k) / 60)}h {Math.round((m * grow * k) % 60)}m</span></div>
                  <div style={{ height: 22, background: "#2c2c2e", borderRadius: 11, marginTop: 6 }}><div style={{ height: 22, width: `${(m / 192) * 100 * grow * k}%`, background: c, borderRadius: 11 }} /></div>
                </div>
              ))}
            </div>
          </div>
          {t > tJob && t < tHalf - 0.5 ? (
            <div style={{ position: "absolute", left: 330, top: 1030, width: 700, background: PAPER_, color: INK, borderRadius: 18, padding: "18px 28px", fontFamily: INTER, fontWeight: 800, fontSize: 36, transform: `rotate(-1.5deg) scale(${pop(t, tJob)})` }}>
              PART-TIME JOB · {t > t46 ? "46" : "…"} HRS/WEEK<br /><span style={{ color: RED, fontFamily: ANTON, fontSize: 56 }}>PAID: $0.00</span>
            </div>
          ) : null}
          {t > tTrade - 0.2 && t < tHalf - 0.5 ? (
            <div style={{ position: "absolute", left: 330, top: 930, width: 700, display: "flex", gap: 12, flexWrap: "wrap" }}>
              {chips.map(([l, t0], i) => (<div key={i} style={{ fontFamily: ANTON, fontSize: 52, background: ACCENT, color: INK, borderRadius: 16, padding: "4px 22px", opacity: pop(t, t0) > 0 ? 1 : 0, transform: `scale(${pop(t, t0)})` }}>{l}</div>))}
              {t > tThumb ? <div style={{ fontFamily: ANTON, fontSize: 56, background: RED, color: "#fff", borderRadius: 16, padding: "4px 22px", transform: `scale(${pop(t, tThumb)})` }}>MASTERED: THE THUMB</div> : null}
            </div>
          ) : null}
          {t >= tHalf ? <div style={{ position: "absolute", left: 330, top: 940, fontFamily: ANTON, fontSize: 70, color: GREEN, transform: `scale(${pop(t, tHalf)})` }}>CUT IT IN HALF ✓</div> : null}
        </AbsoluteFill>
      </Scene>
      <Scene from={tReal - 0.05} to={99}>
        <Finale t0={tReal} />
        <div style={{ position: "absolute", left: 450, top: 600, fontFamily: ANTON, fontSize: 90, color: GREEN, opacity: pop(t, D.at("job", 1)), transform: `scale(${pop(t, D.at("job", 1))})` }}>GIVE IT A JOB.</div>
      </Scene>
    </Frame>
  );
};
const PAPER_ = "#F4F1EA";
