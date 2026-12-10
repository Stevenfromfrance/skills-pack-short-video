import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";

type Props = {
  src: string;
  scale?: number;
  y?: number;
  startFrame?: number;
  endFrame?: number;
};

export const PropPlate: React.FC<Props> = ({
  src,
  scale = 0.72,
  y = 80,
  startFrame = 0,
  endFrame = 90,
}) => {
  const frame = useCurrentFrame();
  const zoom = interpolate(frame, [startFrame, endFrame], [scale, scale * 1.06], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const opacity = interpolate(frame, [startFrame, startFrame + 8], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill
      style={{
        justifyContent: "center",
        alignItems: "center",
        opacity,
        transform: `translateY(${y}px)`,
      }}
    >
      <Img
        src={staticFile(src)}
        style={{
          width: `${zoom * 100}%`,
          maxHeight: "55%",
          objectFit: "contain",
          imageRendering: "pixelated",
        }}
      />
    </AbsoluteFill>
  );
};
