import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";

const BOARD = "library/environments/board/env-chalkboard-clean.jpg";

/** Blackboard plan: bg → CharacterRig (scale ~1.3) → UI outside */
export const SceneBlackboard: React.FC<{
  dim?: number;
  children: React.ReactNode;
}> = ({ dim = 0.16, children }) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 280], [1, 1.03], {
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#1A1C2A" }}>
      <AbsoluteFill style={{ zIndex: 1 }}>
        <Img
          src={staticFile(BOARD)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            transform: `scale(${scale})`,
            imageRendering: "pixelated",
          }}
        />
        <AbsoluteFill style={{ backgroundColor: `rgba(0,0,0,${dim})` }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ zIndex: 2 }}>{children}</AbsoluteFill>
    </AbsoluteFill>
  );
};
