import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";

type Props = {
  src: string; // path under public/
  startFrame?: number;
  endFrame?: number;
  scaleFrom?: number;
  scaleTo?: number;
};

export const PhotoPlate: React.FC<Props> = ({
  src,
  startFrame = 0,
  endFrame = 90,
  scaleFrom = 1,
  scaleTo = 1.08,
}) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [startFrame, endFrame], [scaleFrom, scaleTo], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <Img
        src={staticFile(src)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale})`,
        }}
      />
    </AbsoluteFill>
  );
};
