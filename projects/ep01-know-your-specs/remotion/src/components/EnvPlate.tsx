import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";

export const EnvPlate: React.FC<{ src: string; dim?: number }> = ({
  src,
  dim = 0.28,
}) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 300], [1.0, 1.06], {
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ zIndex: 0, overflow: "hidden" }}>
      <Img
        src={staticFile(src)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale})`,
          imageRendering: "auto",
        }}
      />
      <AbsoluteFill style={{ backgroundColor: `rgba(0,0,0,${dim})` }} />
      {/* Cover any residual top-center glitch / sheet titles */}
      <div
        style={{
          position: "absolute",
          top: 0,
          left: "20%",
          width: "60%",
          height: 70,
          background:
            "linear-gradient(180deg, rgba(26,28,42,0.85), rgba(26,28,42,0))",
        }}
      />
    </AbsoluteFill>
  );
};
