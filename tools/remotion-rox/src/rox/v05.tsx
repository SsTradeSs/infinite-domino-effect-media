import React from "react";
import { AbsoluteFill } from "remotion";
import { ACCENT, ANTON, DIGI, Finale, Frame, GREEN, GROUND, INK, INTER, RED, Rox, Scene, Stage, mk, pop, prog, useT } from "./lib";
import data from "./b2/b2_05_snooze.json";

const D = mk(data);
export const V05_FRAMES = D.frames;

export const V05: React.FC = () => {
  const { t } = useT();
  const tAgain0 = D.at("again", 0), tAgain1 = D.at("again", 1), tBorrow = D.at("borrowing"), tTom = D.at("tomorrow"), tRich = D.at("rich"), tStands = D.at("stands"), tStand = D.at("stand"), tReal = D.at("reality"), tFeet = D.at("feet");
  // snooze count: one per hit (snooze, again, again) and then climbing through the "tomorrow" lines
  const hits = [D.at("snooze"), tAgain0, tAgain1, tBorrow + 0.6, tTom, D.at("busy"), D.at("queue")].filter((x) => t >= x).length;
  const mins = 360 + hits * 9;
  const clock = `${Math.floor(mins / 60)}:${String(mins % 60).padStart(2, "0")}`;
  const punch = hits > 0 ? Math.max(0, 1 - (t - [D.at("snooze"), tAgain0, tAgain1, tBorrow + 0.6, tTom, D.at("busy"), D.at("queue")].filter((x) => t >= x).slice(-1)[0]) * 5) : 0;
  const dawn = Math.min(1, (mins - 360) / 70);
  const up = prog(t, tStand - 0.2, tStand + 0.5);
  const sceneA = 1 - prog(t, tStands - 0.2, tStands + 0.1);
  const barA = pop(t, tRich), tw = 520;
  return (
    <Frame D={D} file="b2_05_snooze" cap="digital" swears={[D.at("fuck")]} bg="#05060a">
      <Scene from={0} to={tRich - 0.1}>
        <AbsoluteFill>
          <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1130, background: `linear-gradient(180deg, rgb(${10 + dawn * 60},${14 + dawn * 30},${30}) 0%, rgb(${12 + dawn * 150},${14 + dawn * 70},${22}) 100%)` }} />
          <div style={{ position: "absolute", left: 600, top: 140, width: 330, height: 420, background: `linear-gradient(180deg,#15213c,rgb(${60 + dawn * 190},${70 + dawn * 100},${100 - dawn * 20}))`, border: "10px solid #1d2433" }} />
          {/* alarm clock */}
          <div style={{ position: "absolute", left: 120, top: 520, width: 560, height: 260, borderRadius: 30, background: "#0e0505", border: "8px solid #2a1210", boxShadow: "0 0 80px rgba(255,40,30,.25)", transform: `scale(${1 + 0.07 * punch}) rotate(${Math.sin(t * 60) * 3 * punch}deg)` }}>
            <div style={{ fontFamily: DIGI, fontWeight: 900, fontSize: 170, color: "#ff3b30", textShadow: "0 0 30px #ff2b1d", textAlign: "center", lineHeight: "230px" }}>{clock}</div>
          </div>
          <div style={{ position: "absolute", left: 130, top: 430, fontFamily: ANTON, fontSize: 84, color: ACCENT }}>{hits ? `SNOOZE ×${hits}` : "6:00 AM"}</div>
          {t >= tBorrow ? <div style={{ position: "absolute", left: 130, top: 340, width: 440, fontFamily: INTER, fontWeight: 800, fontSize: 30, color: "#fff", opacity: 0.8 }}>borrowing from a future that never pays you back</div> : null}
          {/* bed */}
          <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: sceneA }}>
            <rect x={20} y={1000} width={720} height={60} rx={14} fill="#1a1e2b" />
            <rect x={40} y={950} width={680} height={70} rx={24} fill="#242c42" />
            <circle cx={120} cy={930} r={42} fill="#f4f1ea" />
            <rect x={150} y={940} width={520} height={90} rx={44} fill="#2b3350" />
            <polyline points="170,950 260,880 360,780" stroke="#f4f1ea" strokeWidth={20} strokeLinecap="round" fill="none" transform={`rotate(${-18 * punch} 170 950)`} />
          </svg>
        </AbsoluteFill>
      </Scene>
      <Scene from={tRich - 0.1} to={tReal - 0.05}>
        <AbsoluteFill>
          <div style={{ position: "absolute", left: 340, top: 190, width: 680, fontFamily: ANTON, fontSize: 70, color: "#fff", opacity: barA }}>SAME 24 HOURS.<br />SAME CLOCK.</div>
          {[["THEIR MORNING", GREEN, 420], ["YOUR MORNING", RED, 640]].map(([l, c, y], i) => (
            <div key={i} style={{ position: "absolute", left: 340, top: y as number, width: tw + 140, opacity: barA }}>
              <div style={{ fontFamily: INTER, fontWeight: 800, fontSize: 34, color: "#fff", opacity: 0.7 }}>{l}</div>
              <div style={{ height: 54, borderRadius: 27, background: "#26262b", marginTop: 8, overflow: "hidden" }}><div style={{ height: 54, width: `${prog(t, D.at("24"), D.at("24") + 1.2) * 100}%`, background: c as string }} /></div>
              <div style={{ fontFamily: DIGI, fontWeight: 900, fontSize: 44, color: c as string, marginTop: 6 }}>24:00</div>
            </div>
          ))}
          <div style={{ position: "absolute", left: 420, top: 880, width: 600, fontFamily: ANTON, fontSize: 56, color: ACCENT, opacity: pop(t, tStands) * (t < tStand - 0.1 ? 1 : 0), transform: `scale(${pop(t, tStands)})` }}>ONE OF THEM STANDS UP.</div>
        </AbsoluteFill>
      </Scene>
      <Stage x={250} a={prog(t, tStands - 0.2, tStands + 0.3)} />
      <Rox x={250} t={t} u={380} pose={t < tStand ? "slump" : t < tReal ? "point" : "cheer"} a={prog(t, tStands - 0.2, tStands + 0.3)} y={GROUND + 40 * (1 - up)} />
      <Scene from={tStand - 0.2} to={tReal - 0.05}>
        <AbsoluteFill style={{ alignItems: "flex-end", paddingTop: 640, paddingRight: 40 }}>
          <div style={{ width: 640, textAlign: "center", fontFamily: ANTON, fontSize: 110, color: RED, transform: `scale(${pop(t, tStand)}) rotate(-3deg)` }}>STAND THE F*CK UP</div>
        </AbsoluteFill>
      </Scene>
      <Scene from={tReal - 0.05} to={99}>
        <Finale t0={tReal} />
        <AbsoluteFill style={{ left: 480, top: 560 }}>
          <div style={{ width: 500, fontFamily: ANTON, fontSize: 80, color: INK, background: GREEN, borderRadius: 24, padding: "12px 30px", opacity: pop(t, tFeet), transform: `scale(${pop(t, tFeet)})` }}>✓ FEET ON FLOOR</div>
        </AbsoluteFill>
      </Scene>
    </Frame>
  );
};
