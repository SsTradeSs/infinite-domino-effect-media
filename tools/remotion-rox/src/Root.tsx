import { Composition } from "remotion";
import { KIT_FPS, ReelCover, ReelKit, reelCoverDefaults, reelKitDefaults, reelKitMetadata } from "./ReelKit";
import { GEN } from "./gen/registry";
import { V01, V01_FRAMES } from "./rox/v01";
import { V02, V02_FRAMES } from "./rox/v02";
import { V03, V03_FRAMES } from "./rox/v03";
import { V04, V04_FRAMES } from "./rox/v04";
import { V05, V05_FRAMES } from "./rox/v05";
import { V06, V06_FRAMES } from "./rox/v06";
import { V07, V07_FRAMES } from "./rox/v07";
import { V08, V08_FRAMES } from "./rox/v08";
import { V09, V09_FRAMES } from "./rox/v09";
import { V10, V10_FRAMES } from "./rox/v10";
import { RoxText, ROX_DURATION, ROX_FPS } from "./rox/RoxText";

// Created by kit.py new. The kit (src/ReelKit.tsx, src/kit/) is updated by kit.py update; this file is yours.
export const RemotionRoot: React.FC = () => {
  return (
    <>
      {/* The template for any brand: the data comes as props (visual_plan.py export --props):
          npx remotion render ReelKit out/<name>.mp4 --props=edit/<id>/reelkit-props.json */}
      <Composition
        id="ReelKit"
        component={ReelKit}
        durationInFrames={90}
        fps={KIT_FPS}
        width={1080}
        height={1920}
        defaultProps={reelKitDefaults}
        calculateMetadata={reelKitMetadata}
      />
      <Composition id="RoxText" component={RoxText} durationInFrames={ROX_DURATION} fps={ROX_FPS} width={1080} height={1920} />
      <Composition id="V01" component={V01} durationInFrames={V01_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="V02" component={V02} durationInFrames={V02_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="V03" component={V03} durationInFrames={V03_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="V04" component={V04} durationInFrames={V04_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="V05" component={V05} durationInFrames={V05_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="V06" component={V06} durationInFrames={V06_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="V07" component={V07} durationInFrames={V07_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="V08" component={V08} durationInFrames={V08_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="V09" component={V09} durationInFrames={V09_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="V10" component={V10} durationInFrames={V10_FRAMES} fps={30} width={1080} height={1920} />
      {/* The cover (a still): a video frame + the hook, same props as ReelKit:
          npx remotion still ReelCover edit/<id>/cover.png --props=edit/<id>/reelkit-props.json */}
      <Composition id="ReelCover" component={ReelCover} durationInFrames={1} fps={KIT_FPS} width={1080} height={1920}
        defaultProps={reelCoverDefaults} />
      {/* Code scenes for B-roll (codescene.py scaffold / render) */}
      {GEN.map((g) => (
        <Composition key={g.id} id={g.id} component={g.component} durationInFrames={g.durationInFrames} fps={30} width={1080} height={1920} />
      ))}
    </>
  );
};
