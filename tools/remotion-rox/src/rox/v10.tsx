import React from "react";
import { AbsoluteFill } from "remotion";
import { ACCENT, ANTON, Finale, Frame, GREEN, GROUND, INK, INTER, MONO, PAPER, RED, Rox, Scene, Stage, mk, pop, prog, useT } from "./lib";
import data from "./b2/b2_10_law25.json";

const D = mk(data);
export const V10_FRAMES = D.frames;

const typed = (s: string, t: number, a: number, b: number) => s.slice(0, Math.floor(prog(t, a, b) * s.length));

export const V10: React.FC = () => {
  const { t } = useT();
  const tNot = D.at("not"), tHab = D.at("habits"), t25 = D.at("25th"), tQuiet = D.at("quiet"), tCos = D.at("costume"), tOff = D.at("off"), tDel = D.at("delete"), tReal = D.at("reality"), tChar = D.at("character"), tNow = D.at("now");
  const old1 = typed("not a business person", t, tNot, tNot + 1.0);
  const sel = prog(t, tDel - 0.2, tDel + 0.2);
  const cleared = t > tDel + 0.5;
  const fresh = typed("BUILDER. STARTS NOW. NO MORE NEXT TIME.", t, tChar, tNow + 1.6);
  const fall = prog(t, tOff - 0.2, tOff + 0.7);
  const showOld = !cleared;
  const pills = [["the quiet one", tQuiet], ["the broke one", D.at("broke")], ["says “next time”", D.at("next")]] as const;
  return (
    <Frame D={D} file="b2_10_law25" cap="type" swears={[D.at("fucking")]}>
      <Stage x={170} />
      <Rox x={170} t={t} u={360} pose={t < tOff ? "slump" : t < tChar ? "stand" : "cheer"} />
      {/* costume */}
      <div style={{ position: "absolute", left: 170 - 78, top: GROUND - 360 * 0.82 - 10 + fall * 520, width: 156, height: 210, background: "#4a4a52", borderRadius: "70px 70px 30px 30px", border: "6px solid #6a6a74", opacity: t > tHab - 0.4 && fall < 1 ? 1 - fall * 0.7 : 0, transform: `rotate(${fall * 38}deg)`, fontFamily: INTER, fontWeight: 800, fontSize: 24, color: "#ccc", textAlign: "center", paddingTop: 70 }}>THE<br />COSTUME</div>
      <Scene from={0} to={tReal - 0.05}>
        <AbsoluteFill>
          <div style={{ position: "absolute", left: 330, top: 130, width: 710, background: "#fff", borderRadius: 30, color: INK, fontFamily: INTER, overflow: "hidden", boxShadow: "0 20px 60px rgba(0,0,0,.5)" }}>
            <div style={{ display: "flex", gap: 24, alignItems: "center", padding: 28 }}>
              <div style={{ width: 110, height: 110, borderRadius: 110, background: "#c9c9cf" }} />
              <div><div style={{ fontWeight: 800, fontSize: 40 }}>you</div><div style={{ opacity: 0.55, fontSize: 28 }}>@reality.is.your.choice</div></div>
            </div>
            <div style={{ padding: "0 28px 28px", minHeight: 520 }}>
              <div style={{ fontWeight: 800, fontSize: 26, opacity: 0.5, marginBottom: 8 }}>BIO</div>
              <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 46, lineHeight: 1.3, background: sel > 0 && !cleared ? `rgba(27,140,255,${0.35 * sel})` : "transparent" }}>
                {showOld ? (<>
                  <div>{old1}{t < tHab ? <span style={{ borderLeft: "5px solid #000" }} /> : null}</div>
                  {pills.map(([l, t0], i) => (<div key={i} style={{ display: "inline-block", marginRight: 12, marginTop: 14, padding: "4px 20px", background: "#e9e9ee", borderRadius: 30, fontSize: 36, opacity: pop(t, t0 as number) > 0 ? 1 : 0, transform: `scale(${pop(t, t0 as number)})`, textDecoration: t > tCos ? "line-through" : "none", textDecorationColor: RED, textDecorationThickness: 5 }}>{l}</div>))}
                </>) : (<div style={{ color: "#0a8f4e" }}>{fresh}<span style={{ borderLeft: "5px solid #0a8f4e" }} /></div>)}
              </div>
            </div>
          </div>
          {t > t25 - 0.1 && t < tDel ? (<div style={{ position: "absolute", left: 340, top: 880, background: ACCENT, color: INK, fontFamily: ANTON, fontSize: 56, padding: "6px 28px", borderRadius: 16, transform: `rotate(-2deg) scale(${pop(t, t25)})` }}>LAW 25 · RE-CREATE YOURSELF</div>) : null}
          {t > tDel && t < tDel + 0.8 ? (<div style={{ position: "absolute", left: 600, top: 1000, background: RED, color: "#fff", fontFamily: ANTON, fontSize: 90, padding: "0 34px", borderRadius: 16, transform: `scale(${pop(t, tDel)})` }}>DELETE</div>) : null}
          {t > tChar ? <div style={{ position: "absolute", left: 340, top: 880, fontFamily: ANTON, fontSize: 56, color: GREEN, opacity: pop(t, tChar) }}>NEW CHARACTER LOADED ✓</div> : null}
        </AbsoluteFill>
      </Scene>
      <Scene from={tReal - 0.05} to={99}><Finale t0={tReal} sub="— Robert Greene, Law 25" /></Scene>
    </Frame>
  );
};
