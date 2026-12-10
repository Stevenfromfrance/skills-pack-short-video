import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";

type Props = {
  src: string;
  opacity?: number;
  blendMode?: React.CSSProperties["mixBlendMode"];
};

export const TextureLayer: React.FC<Props> = ({
  src,
  opacity = 0.12,
  blendMode = "overlay",
}) => {
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <Img
        src={staticFile(src)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          opacity,
          mixBlendMode: blendMode,
        }}
      />
    </AbsoluteFill>
  );
};
