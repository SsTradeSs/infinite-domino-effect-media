import React from "react";
import { AbsoluteFill } from "remotion";
import { ACCENT, ANTON, Finale, Frame, INK, INTER, RED, Rox, Scene, Stage, mk, pop, prog, useT } from "./lib";
import data from "./b2/b2_06_groupchat.json";

const D = mk(data);
export const V06_FRAMES = D.frames;

type Msg = { t0: number; me?: boolean; who?: string; text: string; sys?: boolean };

export const V06: React.FC = () => {
  const { t } = useT();
  const tReal = D.at("reality"), tFuck = D.at("fuck"), tMute = D.at("mute"), tBuild = D.at("build");
  const msgs: Msg[] = [
    { t0: 0.7, me: true, text: "guys I'm starting a business" },
    { t0: D.at("emoji") + 0.1, who: "Dave", text: "😂😂😂" },
    { t0: D.at("emoji") + 0.9, who: "Tom", text: "bro 💀" },
    { t0: D.at("sitting") + 0.1, who: "Ali", text: "lol ok mate" },
    { t0: D.at("restaurant"), who: "Dave", text: "where we eating?" },
    { t0: D.at("restaurant") + 0.8, who: "Tom", text: "idk" },
    { t0: D.at("restaurant") + 1.4, who: "Dave", text: "idk 🤷" },
    { t0: D.at("investors"), sys: true, text: "Investors in this chat: 0" },
    { t0: D.at("owes") - 0.2, who: "Dave", text: "can u spot me twenty bucks?" },
  ];
  const vis = msgs.filter((m) => t >= m.t0);
  const rowH = 96;
  const off = Math.max(0, vis.length * rowH - 760);
  const mute = prog(t, tFuck, tFuck + 0.25);
  const typed = Math.floor(prog(t, tBuild, tBuild + 1.2) * 18);
  return (
    <Frame D={D} file="b2_06_groupchat" cap="marker" swears={[tFuck]}>
      <Stage x={190} />
      <Rox x={190} t={t} u={340} pose={t < tReal ? "phone" : "cheer"} />
      <Scene from={0} to={tReal - 0.05}>
        <AbsoluteFill>
          <div style={{ position: "absolute", left: 360, top: 130, width: 680, height: 1010, borderRadius: 60, background: "#0b0b0e", border: "10px solid #26262b", overflow: "hidden" }}>
            <div style={{ height: 96, background: "#1a1a1e", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: INTER, fontWeight: 800, fontSize: 34, color: "#fff" }}>THE LADS 🍻 {mute > 0.5 ? "🔕" : ""}</div>
            <div style={{ position: "absolute", top: 110, left: 0, right: 0, bottom: 150, overflow: "hidden" }}>
              <div style={{ transform: `translateY(${-off}px)` }}>
                {vis.map((m, i) => {
                  const p = prog(t, m.t0, m.t0 + 0.2);
                  return (
                    <div key={i} style={{ height: rowH, display: "flex", justifyContent: m.me ? "flex-end" : m.sys ? "center" : "flex-start", padding: "0 24px", alignItems: "center", opacity: p, transform: `scale(${0.85 + 0.15 * p})` }}>
                      {m.sys ? <div style={{ fontFamily: INTER, fontWeight: 700, fontSize: 28, color: "#9a9aa2" }}>{m.text}</div> : (
                        <div style={{ background: m.me ? "#1B8CFF" : "#2b2b30", color: "#fff", fontFamily: INTER, fontWeight: 700, fontSize: 36, padding: "12px 26px", borderRadius: 34, maxWidth: 440 }}>
                          {m.who ? <div style={{ fontSize: 22, opacity: 0.6 }}>{m.who}</div> : null}{m.text}
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            </div>
            {mute > 0 ? <div style={{ position: "absolute", left: 40, right: 40, top: 560, background: RED, color: "#fff", fontFamily: ANTON, fontSize: 70, textAlign: "center", padding: 16, borderRadius: 26, transform: `scale(${mute}) rotate(-3deg)` }}>MUTED 🔕</div> : null}
            <div style={{ position: "absolute", left: 24, right: 24, bottom: 24, height: 90, borderRadius: 45, background: "#1a1a1e", fontFamily: INTER, fontWeight: 700, fontSize: 32, color: "#fff", display: "flex", alignItems: "center", padding: "0 30px" }}>
              {t >= tBuild ? "business_plan.docx".slice(0, typed) : <span style={{ opacity: 0.4 }}>Message</span>}
              {t >= D.at("receipts") ? <span style={{ marginLeft: "auto", color: ACCENT }}>📎 receipts.pdf</span> : null}
            </div>
          </div>
        </AbsoluteFill>
      </Scene>
      <Scene from={tReal - 0.05} to={99}><Finale t0={tReal} /></Scene>
    </Frame>
  );
};
