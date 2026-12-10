import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, Easing } from "remotion";

type Props = {
  text: string;
  startFrame?: number;
  color?: string;
  fontFamily?: string;
  fontSize?: number;
};

export const KineticType: React.FC<Props> = ({
  text,
  startFrame = 0,
  color = "#F5F2EA",
  fontFamily = "Georgia, serif",
  fontSize = 64,
}) => {
  const frame = useCurrentFrame();
  const local = frame - startFrame;
  const words = text.split(" ");

  return (
    <AbsoluteFill
      style={{
        justifyContent: "center",
        alignItems: "center",
        padding: "0 80px",
        textAlign: "center",
      }}
    >
      <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: 12 }}>
        {words.map((word, i) => {
          const t = interpolate(local, [i * 3, i * 3 + 10], [0, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
            easing: Easing.out(Easing.cubic),
          });
          return (
            <span
              key={`${word}-${i}`}
              style={{
                color,
                fontFamily,
                fontSize,
                fontWeight: 700,
                opacity: t,
                transform: `translateY(${(1 - t) * 24}px)`,
              }}
            >
              {word}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
