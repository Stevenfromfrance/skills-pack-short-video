import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";
import rmsData from "../lib/vo-rms.json";

type Scene = "lab" | "board";

type Props = {
  src: string;
  scene?: Scene;
  gestures?: string[];
  startFrame?: number;
};

export const CharacterHero: React.FC<Props> = ({
  src,
  scene = "lab",
  gestures,
  startFrame = 0,
}) => {
  const frame = useCurrentFrame();
  const local = Math.max(0, frame - startFrame);
  const opacity = interpolate(local, [0, 8], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const rmsFrames = (rmsData as { frames: number[] }).frames;
  const rms = rmsFrames[Math.min(frame, rmsFrames.length - 1)] ?? 0;
  const talking = rms > 0.22;
  const mouthAmp = talking ? Math.min(1, rms) : 0;

  const breath = Math.sin(frame / 22) * 2.5;
  const nod = talking
    ? Math.sin(frame / 7) * (1 + mouthAmp * 1.6)
    : Math.sin(frame / 40) * 0.4;

  let displaySrc = src;
  if (gestures && gestures.length > 0) {
    const step = talking ? 18 : 42;
    displaySrc = gestures[Math.floor(frame / step) % gestures.length] ?? src;
  }

  const box: React.CSSProperties =
    scene === "board"
      ? {
          position: "absolute",
          left: "-2%",
          bottom: "-8%",
          width: "62%",
          height: "82%",
          transform: `translateY(${breath + nod}px) scale(1.28)`,
          transformOrigin: "bottom center",
        }
      : {
          // Waist sits at desk lip (~68%); boots under FG desk
          position: "absolute",
          left: "0%",
          bottom: "18%",
          width: "52%",
          height: "72%",
          transform: `translateY(${breath + nod}px)`,
          transformOrigin: "bottom center",
        };

  return (
    <AbsoluteFill style={{ opacity, pointerEvents: "none", zIndex: 1 }}>
      <div style={box}>
        <Img
          src={staticFile(displaySrc)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "contain",
            objectPosition: "bottom center",
            imageRendering: "auto",
          }}
        />
        <div
          style={{
            position: "absolute",
            left: "47%",
            bottom: scene === "board" ? "52%" : "54%",
            width: 12 + mouthAmp * 8,
            height: 3 + mouthAmp * 12,
            marginLeft: -8,
            borderRadius: 8,
            backgroundColor: `rgba(30,14,14,${0.15 + mouthAmp * 0.5})`,
            opacity: talking ? 0.9 : 0.15,
          }}
        />
      </div>
    </AbsoluteFill>
  );
};
