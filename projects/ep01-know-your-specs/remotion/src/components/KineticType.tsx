import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";

type Props = {
  text: string;
  startFrame?: number;
  color?: string;
  fontSize?: number;
  /** Place under SPEC VIEW (lab) or on right chalkboard (board) */
  zone?: "spec" | "board";
};

/**
 * Titles NEVER over character (left ~0–55%).
 * - spec: under SPEC VIEW panel (right column)
 * - board: right half of chalkboard, high
 */
export const KineticType: React.FC<Props> = ({
  text,
  startFrame = 0,
  color = "#F4F1EA",
  fontSize = 28,
  zone = "spec",
}) => {
  const frame = useCurrentFrame();
  const local = frame - startFrame;
  const words = text.split(" ");

  const box =
    zone === "board"
      ? { left: "58%", width: "38%", top: "22%" }
      : { left: "54%", width: "42%", top: "52%" }; // under SPEC VIEW (~top 14% + h 38%)

  return (
    <AbsoluteFill style={{ zIndex: 4, pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          ...box,
          display: "flex",
          flexWrap: "wrap",
          justifyContent: "flex-start",
          alignContent: "flex-start",
          gap: 5,
        }}
      >
        {words.map((word, i) => {
          const t = interpolate(local, [i * 2, i * 2 + 8], [0, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
            easing: Easing.out(Easing.cubic),
          });
          return (
            <span
              key={`${word}-${i}`}
              style={{
                color,
                fontFamily: "Montserrat, Helvetica, Arial, sans-serif",
                fontSize,
                fontWeight: 800,
                lineHeight: 1.12,
                opacity: t,
                transform: `translateY(${(1 - t) * 10}px)`,
                textShadow:
                  "0 2px 0 #0E1116, 0 0 10px rgba(0,0,0,0.55), -1px -1px 0 #0E1116, 1px 1px 0 #0E1116",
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
