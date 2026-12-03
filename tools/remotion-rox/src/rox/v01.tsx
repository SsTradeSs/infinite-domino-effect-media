import React from "react";
import { AbsoluteFill, interpolate } from "remotion";
import { ACCENT, ANTON, Frame, GREEN, INK, INTER, PAPER, Phone, RED, Rox, Scene, Stage, StatusBar, clamp, mk, pop, prog, useT } from "./lib";
import { BedScene, Desk } from "./RoxText";
import data from "./b2/b2_01_year.json";

const D = mk(data);
export const V01_FRAMES = D.frames;

const WRAPPED = [
  { n: "SARAH", s: "ran her first marathon", c: "#1d3a5f" },
  { n: "TOM", s: "launched his app", c: "#5a1f2b" },
  { n: "ALI", s: "bought a house", c: "#1f4a3a" },
  { n: "YOU", s: "…scrolled", c: "#2a2a30" },
];

export const V01: React.FC = () => {
  const { t } = useT();
  const tEvery = D.at("every"), t51 = D.at("51"), tBen = D.at("benjamin"), tPath = D.at("pathetic"), tTue = D.at("tuesday"), tReal = D.at("reality"), tLap = D.at("laptop"), tMid = D.at("midnight");
  const b1 = tEvery - 0.4, b2 = D.at("enough") - 0.3, b3 = D.at("january") - 0.2;
  const idx = Math.min(WRAPPED.length - 1, Math.floor(t / 1.25));
  const loc = (t % 1.25) / 1.25;
  const swipe = idx > 0 && loc < 0.15 ? 1 - loc / 0.15 : 0;
  const ticks = Math.floor(interpolate(t, [tEvery, t51], [0, 51], clamp));
  const flip = prog(t, t51 + 0.1, t51 + 0.4);
  const day = Math.floor(interpolate(t, [b2, tBen], [1, 31], clamp));
  const lid = prog(t, tLap - 0.1, tLap + 0.9);
  const standing = t < tReal - 0.1 ? 1 : 1 - prog(t, tReal + 0.2, tReal + 0.6);
  return (
    <Frame D={D} file="b2_01_year" cap="pop" swears={[D.at("fucking"), tPath, D.at("fucking", 1)]}>
      <Scene from={0} to={b1}><BedScene />
        <Phone>
          <StatusBar time="11:48" battery="9%" low />
          <div style={{ position: "absolute", inset: 0, top: 80, background: WRAPPED[idx].c, transform: `translateY(${swipe * 900}px)` }}>
            <div style={{ position: "absolute", left: 50, top: 120, fontFamily: INTER, fontWeight: 800, fontSize: 34, color: "#fff", opacity: 0.7 }}>YEAR IN REVIEW · 2026</div>
            <div style={{ position: "absolute", left: 50, top: 300, fontFamily: ANTON, fontSize: 130, color: "#fff", lineHeight: 1.05 }}>{WRAPPED[idx].n}</div>
            <div style={{ position: "absolute", left: 50, top: 470, fontFamily: ANTON, fontSize: 80, color: ACCENT, lineHeight: 1.1, width: 560 }}>{WRAPPED[idx].s.toUpperCase()}</div>
          </div>
        </Phone>
      </Scene>
      <Stage x={260} a={prog(t, b1, b1 + 0.4)} />
      <Rox x={260} t={t} pose={t < D.at("benjamin") ? "slump" : t < tReal ? "stand" : "cheer"} a={prog(t, b1, b1 + 0.4) * standing} />
      <Scene from={b1} to={b2}>
        <AbsoluteFill style={{ left: 440, top: 170 }}>
          <div style={{ width: 560, background: PAPER, borderRadius: 30, padding: 34, color: INK, fontFamily: INTER }}>
            <div style={{ fontWeight: 800, fontSize: 38, opacity: 0.6 }}>EVERY MONDAY</div>
            <div style={{ fontFamily: ANTON, fontSize: 70, margin: "6px 0 20px" }}>“I'LL START NEXT WEEK”</div>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 7, height: 330 }}>
              {Array.from({ length: 51 }).map((_, i) => (<div key={i} style={{ width: 34, height: 34, borderRadius: 8, background: i < ticks ? INK : "#d8d4c8", opacity: i < ticks ? 1 : 0.5 }} />))}
            </div>
            <div style={{ fontFamily: ANTON, fontSize: 160, lineHeight: 1, color: flip > 0.5 ? RED : INK, marginTop: 20 }}>{ticks}<span style={{ fontSize: 56 }}> NEXT WEEKS</span></div>
            <div style={{ fontFamily: ANTON, fontSize: 52, color: RED, opacity: flip, marginTop: 6 }}>0 SHOWED UP</div>
          </div>
        </AbsoluteFill>
      </Scene>
      <Scene from={b2} to={b3}>
        <AbsoluteFill style={{ left: 420, top: 170 }}>
          <div style={{ width: 600, background: "#16161a", borderRadius: 30, padding: 30, border: "4px solid #2a2a30" }}>
            <div style={{ fontFamily: ANTON, fontSize: 60, color: "#fff" }}>DECEMBER <span style={{ color: RED }}>{Math.max(0, 31 - day)} DAYS LEFT</span></div>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 10, marginTop: 24 }}>
              {Array.from({ length: 31 }).map((_, i) => (<div key={i} style={{ width: 70, height: 70, borderRadius: 14, background: i < day ? "#2a2a30" : i < 20 ? "#2a2a30" : "#fff", color: i < day ? "#555" : INK, fontFamily: INTER, fontWeight: 800, fontSize: 28, display: "flex", alignItems: "center", justifyContent: "center", textDecoration: i < day ? "line-through" : "none" }}>{i + 1}</div>))}
            </div>
            <div style={{ display: "flex", gap: 14, marginTop: 30, flexWrap: "wrap" }}>
              {[["START", D.at("start")], ["SHIP", D.at("ship")], ["FIRST BENJAMIN", tBen]].map(([l, t0], i) => (
                <div key={i} style={{ fontFamily: ANTON, fontSize: 52, padding: "6px 22px", borderRadius: 16, background: i === 2 ? ACCENT : "#fff", color: INK, opacity: pop(t, t0 as number) > 0 ? 1 : 0, transform: `scale(${pop(t, t0 as number)})` }}>{l}</div>
              ))}
            </div>
          </div>
        </AbsoluteFill>
      </Scene>
      <Scene from={b3} to={tReal - 0.05}>
        <AbsoluteFill style={{ left: 420, top: 220 }}>
          <div style={{ width: 600, background: PAPER, borderRadius: 24, color: INK, fontFamily: INTER, overflow: "hidden", transform: `rotate(${t > tPath ? -2 : 0}deg)` }}>
            <div style={{ background: RED, color: "#fff", fontFamily: ANTON, fontSize: 60, padding: "10px 30px" }}>JANUARY</div>
            <div style={{ padding: 30, textAlign: "center" }}>
              <div style={{ fontFamily: ANTON, fontSize: 340, lineHeight: 1 }}>1</div>
              <div style={{ fontFamily: ANTON, fontSize: 60, opacity: pop(t, D.at("magic")) > 0 ? 1 : 0 }}>✨ MAGIC ✨</div>
              <div style={{ fontFamily: ANTON, fontSize: 70, color: RED, opacity: pop(t, tTue) > 0 ? 1 : 0, marginTop: 14, transform: `scale(${pop(t, tTue)})` }}>JUST A TUESDAY</div>
              <div style={{ fontWeight: 800, fontSize: 36, opacity: pop(t, tTue + 0.5) * 0.7 }}>+ gym advert</div>
            </div>
          </div>
        </AbsoluteFill>
      </Scene>
      <Scene from={tReal - 0.05} to={99}>
        <AbsoluteFill style={{ alignItems: "center", paddingTop: 190 }}>
          <div style={{ fontFamily: ANTON, fontSize: 118, color: "#fff", textAlign: "center", lineHeight: 1.05, transform: `scale(${0.8 + 0.2 * pop(t, tReal)})`, opacity: pop(t, tReal) }}>REALITY IS<br /><span style={{ color: ACCENT }}>YOUR CHOICE.</span></div>
        </AbsoluteFill>
        <div style={{ opacity: prog(t, tReal + 1.2, tReal + 1.8) }}><Desk lid={lid} /></div>
        <div style={{ position: "absolute", top: 560, left: 560, fontFamily: DIGI_, fontWeight: 900, fontSize: 70, color: GREEN, opacity: lid }}>{t < tMid ? "11:59 PM" : "12:00 AM"}</div>
      </Scene>
    </Frame>
  );
};
const DIGI_ = "Orbitron, sans-serif";
