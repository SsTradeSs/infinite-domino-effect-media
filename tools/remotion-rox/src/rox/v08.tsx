import React from "react";
import { AbsoluteFill } from "remotion";
import { ACCENT, ANTON, DOT, Finale, Frame, GREEN, GROUND, INK, INTER, RED, Rox, Scene, Stage, mk, pop, prog, useT } from "./lib";
import data from "./b2/b2_08_serving.json";

const D = mk(data);
export const V08_FRAMES = D.frames;

export const V08: React.FC = () => {
  const { t } = useT();
  const tTicket = D.at("ticket"), tNever = D.at("never"), tYears = D.at("years"), tOld = D.at("old"), tMag = D.at("magazines"), tFuck = D.at("fuck"), tDoor = D.at("door"), tReal = D.at("reality"), tRip = D.at("rip");
  const never = t >= tNever;
  const yrs = Math.floor(prog(t, tYears, tYears + 1.6) * 3);
  const walk = prog(t, tFuck + 0.2, tRip + 0.6);
  const rx = 200 + walk * 600;
  const ripT = prog(t, tRip, tRip + 0.8);
  const door = prog(t, tFuck, tFuck + 0.6);
  const flood = prog(t, tRip + 0.6, tRip + 1.5);
  const sit = t < tFuck;
  return (
    <Frame D={D} file="b2_08_serving" cap="led" swears={[tFuck]}>
      <Scene from={0} to={tReal - 0.05}>
        <AbsoluteFill>
          {/* LED board */}
          <div style={{ position: "absolute", left: 120, top: 130, width: 840, background: "#0a0a0a", border: "10px solid #1d1d1d", borderRadius: 20, padding: "20px 30px", textAlign: "center", boxShadow: "0 0 60px rgba(255,160,20,.2)" }}>
            <div style={{ fontFamily: DOT, fontSize: 52, color: "#ffb020", letterSpacing: 6 }}>NOW SERVING</div>
            <div style={{ fontFamily: DOT, fontSize: 190, color: never ? RED : "#ffb020", textShadow: `0 0 30px ${never ? RED : "#ffb020"}`, lineHeight: 1.05, transform: never ? `scale(${1 + 0.1 * Math.max(0, 1 - (t - tNever) * 3)})` : "none" }}>{never ? "NEVER" : t > D.at("serving") ? "000" : "- - -"}</div>
          </div>
          {/* ticket */}
          {t >= tTicket - 0.3 ? (
            <div style={{ position: "absolute", left: 560 + (ripT > 0 ? ripT * 90 : 0), top: 560 - ripT * 140, width: 330, height: 180, background: "#f4f1ea", color: INK, borderRadius: 12, fontFamily: ANTON, fontSize: 70, textAlign: "center", paddingTop: 10, transform: `rotate(${-8 + ripT * 40}deg) scale(${pop(t, tTicket - 0.3)})`, opacity: 1 - Math.max(0, ripT - 0.7) * 3, clipPath: ripT > 0 ? "polygon(0 0,52% 0,48% 100%,0 100%)" : "none" }}>
              <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 26 }}>YOUR NUMBER</div>NO. 000
            </div>
          ) : null}
          {ripT > 0 ? <div style={{ position: "absolute", left: 700 + ripT * 120, top: 600 + ripT * 220, width: 160, height: 180, background: "#f4f1ea", borderRadius: 12, transform: `rotate(${30 + ripT * 120}deg)`, opacity: 1 - ripT }} /> : null}
          {/* years counter + cobwebs + magazines */}
          {t > tYears ? <div style={{ position: "absolute", left: 90, top: 450, fontFamily: ANTON, fontSize: 72, color: "#fff", opacity: pop(t, tYears) }}>WAITING: <span style={{ color: RED }}>{yrs + 1} YR{yrs ? "S" : ""}</span></div> : null}
          {t > tMag - 0.3 && t < tFuck ? <div style={{ position: "absolute", left: 360, top: 700, width: 300, background: "#1d1d22", border: "4px solid #333", borderRadius: 10, padding: 20, fontFamily: ANTON, fontSize: 52, color: ACCENT, transform: `rotate(3deg) scale(${pop(t, tMag - 0.3)})` }}>OTHER PEOPLE'S LIVES</div> : null}
          <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
            {/* chairs */}
            {[130, 330, 530, 730].map((x, i) => (<g key={i} stroke="#555" strokeWidth={8} fill="none" opacity={0.9}><polyline points={`${x},${GROUND - 170} ${x},${GROUND - 90} ${x + 110},${GROUND - 90}`} /><line x1={x + 10} y1={GROUND - 90} x2={x + 10} y2={GROUND} /><line x1={x + 100} y1={GROUND - 90} x2={x + 100} y2={GROUND} /></g>))}
            {t > tOld ? <g stroke="#bbb" strokeWidth={2} opacity={Math.min(1, (t - tOld) * 2) * 0.6}>{[0, 1, 2, 3, 4].map((i) => (<path key={i} d={`M40 ${130} Q ${90 + i * 18} ${190 + i * 12} ${30 + i * 40} ${280}`} fill="none" />))}</g> : null}
            {/* door */}
            <rect x={900} y={GROUND - 330} width={140} height={330} fill={door > 0 ? `rgba(255,210,63,${0.3 + 0.7 * door})` : "#1a1a1e"} stroke="#fff" strokeWidth={6} />
            {door > 0.2 ? <text x={970} y={GROUND - 350} textAnchor="middle" fontFamily={ANTON} fontSize={46} fill={ACCENT}>START</text> : null}
          </svg>
          <Stage x={200} a={0.6} />
          <Rox x={sit ? 180 : rx} t={t} u={sit ? 300 : 340} y={sit ? GROUND : GROUND} pose={sit ? "sit" : walk < 1 ? "walk" : "cheer"} />
          <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: flood }} />
        </AbsoluteFill>
      </Scene>
      <Scene from={tReal - 0.05} to={99}>
        <Finale t0={tReal} />
        <Rox x={330} t={t} pose="cheer" />
        <div style={{ position: "absolute", left: 480, top: 560, fontFamily: ANTON, fontSize: 90, color: GREEN, opacity: pop(t, tRip), transform: `scale(${pop(t, tRip)})` }}>TICKET: RIPPED ✓</div>
      </Scene>
    </Frame>
  );
};
