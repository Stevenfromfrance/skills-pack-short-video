import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";

const BACK = "library/environments/lab/bg_lab_back.png";
const DESK = "library/environments/lab/fg_desk.png";

/**
 * 3 plans obligatoires:
 * z1 bg_lab_back → z2 CharacterRig → z3 fg_desk
 */
export const SceneLab: React.FC<{
  dim?: number;
  children: React.ReactNode;
}> = ({ dim = 0.28, children }) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 320], [1, 1.04], {
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#1A1C2A" }}>
      <div style={{ position: "absolute", inset: 0, zIndex: 1 }}>
        <Img
          src={staticFile(BACK)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            transform: `scale(${scale})`,
            imageRendering: "pixelated",
          }}
        />
        <div
          style={{
            position: "absolute",
            inset: 0,
            backgroundColor: `rgba(0,0,0,${dim})`,
          }}
        />
      </div>

      <div style={{ position: "absolute", inset: 0, zIndex: 2 }}>{children}</div>

      <div
        style={{
          position: "absolute",
          inset: 0,
          zIndex: 3,
          pointerEvents: "none",
        }}
      >
        <Img
          src={staticFile(DESK)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            imageRendering: "pixelated",
          }}
        />
      </div>
    </AbsoluteFill>
  );
};
