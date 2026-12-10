import React from "react";
import { Composition } from "remotion";
import { Ep01KnowYourSpecs } from "./compositions/Ep01KnowYourSpecs";
import { FPS, TOTAL_FRAMES } from "./lib/timing";

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="Ep01KnowYourSpecs"
      component={Ep01KnowYourSpecs}
      durationInFrames={TOTAL_FRAMES}
      fps={FPS}
      width={1080}
      height={1920}
    />
  );
};
