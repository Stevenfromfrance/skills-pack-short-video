import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";

const BACK = "library/environments/lab/env-lab-back.png";
const DESK = "library/environments/lab/env-lab-desk-fg.png";

/** Lab with character sandwiched between back wall and foreground desk */
export const LabScene: React.FC<{
  dim?: number;
  children: React.ReactNode; // character + hud etc between layers
}> = ({ dim = 0.28, children }) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 320], [1, 1.05], {
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <AbsoluteFill style={{ zIndex: 0 }}>
        <Img
          src={staticFile(BACK)}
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

      <AbsoluteFill style={{ zIndex: 2, pointerEvents: "none" }}>
        <Img
          src={staticFile(DESK)}
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
