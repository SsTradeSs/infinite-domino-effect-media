import React from "react";
import { AbsoluteFill } from "remotion";
import { ACCENT, ANTON, Finale, Frame, GREEN, INK, INTER, RED, Rox, Scene, Stage, mk, pop, prog, useT } from "./lib";
import data from "./b2/b2_04_nobody.json";

const D = mk(data);
export const V04_FRAMES = D.frames;
const THOUGHTS = ["do I look ok?", "am I behind?", "did she see my story?", "they're judging me", "is my hair weird?", "what do they think of me?"];
const SPOTS = [
  { x: 500, y: 930, u: 200 }, { x: 680, y: 930, u: 200 }, { x: 860, y: 930, u: 200 },
  { x: 590, y: 1060, u: 240 }, { x: 770, y: 1060, u: 240 }, { x: 950, y: 1060, u: 240 },
];

export const V04: React.FC = () => {
  const { t } = useT();
  const tThink = D.at("think"), tLook = D.at("look"), tNob = D.at("nobody's"), tLiar = D.at("liar"), tPost = D.at("post"), tPub = D.at("publish"), tReal = D.at("reality");
  const burst = prog(t, tLiar, tLiar + 0.3);
  const posted = prog(t, tPub + 0.3, tPub + 0.7);
  const likes = Math.floor(prog(t, tPub + 0.4, tPub + 2.6) * 4812);
  return (
    <Frame D={D} file="b2_04_nobody" cap="bubble" swears={[D.at("fucking")]}>
      <Stage x={190} />
      <Rox x={190} u={380} t={t} pose={t < tLook ? "slump" : t < tPost ? "point" : "cheer"} />
      {/* Rox's own thought bubble */}
      <Scene from={tThink - 0.4} to={tLiar + 0.5}>
        <AbsoluteFill>
          <div style={{ position: "absolute", left: 50, top: 150, width: 380, padding: "24px 30px", background: "#fff", borderRadius: 80, fontFamily: ANTON, fontSize: 62, color: INK, textAlign: "center", lineHeight: 1.05, opacity: pop(t, tThink - 0.3) * (1 - burst), transform: `scale(${(0.8 + 0.2 * pop(t, tThink - 0.3)) * (1 + burst * 0.5)})`, textTransform: "uppercase" }}>
            what will people think?
          </div>
          <div style={{ position: "absolute", left: 120, top: 540, width: 28, height: 28, borderRadius: 28, background: "#fff", opacity: 1 - burst }} />
          <div style={{ position: "absolute", left: 150, top: 480, width: 44, height: 44, borderRadius: 44, background: "#fff", opacity: 1 - burst }} />
          {t >= tLiar ? <div style={{ position: "absolute", left: 80, top: 200, fontFamily: ANTON, fontSize: 130, color: RED, transform: `rotate(-8deg) scale(${pop(t, tLiar)})` }}>LIAR</div> : null}
        </AbsoluteFill>
      </Scene>
      {/* crowd, all on their phones */}
      <Scene from={tLook - 0.5} to={tReal - 0.05}>
        <AbsoluteFill>
          {SPOTS.map((s, i) => {
            const t0 = tLook + i * 0.35;
            const p = pop(t, t0);
            const out = t > tNob ? 1 : 0;
            return (
              <React.Fragment key={i}>
                <Rox x={s.x} y={s.y} u={s.u} t={t} pose="phone" flip a={0.55 + 0.1 * (i % 3)} />
                <div style={{ position: "absolute", left: s.x - 88, top: s.y - s.u - 140, width: 176, textAlign: "center", fontFamily: INTER, fontWeight: 800, fontSize: 22, color: out ? ACCENT : INK, background: out ? "#1c1c20" : "#fff", padding: "8px 10px", borderRadius: 24, opacity: p, transform: `scale(${p})`, border: out ? `3px solid ${ACCENT}` : "none" }}>
                  {out && t > tNob + 0.4 + i * 0.1 ? "me, me, me" : THOUGHTS[i]}
                </div>
              </React.Fragment>
            );
          })}
        </AbsoluteFill>
      </Scene>
      <Scene from={tPost - 0.2} to={tReal - 0.05}>
        <AbsoluteFill style={{ alignItems: "center", paddingTop: 330 }}>
          <div style={{ fontFamily: ANTON, fontSize: 96, padding: "6px 60px", borderRadius: 24, background: posted > 0.5 ? GREEN : ACCENT, color: INK, transform: `scale(${1 + 0.08 * Math.sin(t * 8) * (1 - posted) - 0.1 * (posted > 0 ? 1 - posted : 0)})`, boxShadow: "0 10px 0 rgba(0,0,0,.4)" }}>{posted > 0.5 ? "POSTED ✓" : "PUBLISH"}</div>
          {posted > 0.5 ? <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 44, color: "#fff", marginTop: 20 }}>♥ {likes.toLocaleString()}</div> : null}
        </AbsoluteFill>
      </Scene>
      <Scene from={tReal - 0.05} to={99}><Finale t0={tReal} /></Scene>
    </Frame>
  );
};
