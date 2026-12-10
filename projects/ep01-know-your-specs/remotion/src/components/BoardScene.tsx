import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";

const BOARD = "library/environments/board/env-chalkboard-clean.jpg";

export const BoardScene: React.FC<{
  dim?: number;
  children: React.ReactNode;
}> = ({ dim = 0.18, children }) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 280], [1, 1.04], {
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <AbsoluteFill style={{ zIndex: 0 }}>
        <Img
          src={staticFile(BOARD)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            transform: `scale(${scale})`,
          }}
        />
        <AbsoluteFill style={{ backgroundColor: `rgba(0,0,0,${dim})` }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ zIndex: 1 }}>{children}</AbsoluteFill>
    </AbsoluteFill>
  );
};
