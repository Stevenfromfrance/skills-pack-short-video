import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import captions from "../lib/captions.json";

type Cap = { startFrame: number; endFrame: number; text: string; emphasis?: string[] };

const KEYS = [
  "specs",
  "limit",
  "break",
  "Voltage",
  "Amps",
  "Amp-hours",
  "BMS",
  "bodyguard",
  "cables",
  "Anderson",
  "controller",
  "phase",
  "motor",
  "hub",
  "weakest",
  "ceilings",
];

export const CaptionBurn: React.FC = () => {
  const frame = useCurrentFrame();
  const active = (captions as Cap[]).find(
    (c) => frame >= c.startFrame && frame < c.endFrame,
  );
  if (!active) return null;

  const words = active.text.split(" ");
  const emphasis = new Set(
    (active.emphasis ?? KEYS).map((k) => k.toLowerCase()),
  );

  return (
    <AbsoluteFill style={{ zIndex: 4, pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: 36,
          right: 36,
          bottom: 160,
          textAlign: "center",
        }}
      >
        <div
          style={{
            display: "inline-flex",
            flexWrap: "wrap",
            justifyContent: "center",
            gap: 8,
            maxWidth: 980,
          }}
        >
          {words.map((word, i) => {
            const clean = word.replace(/[^\w]/g, "").toLowerCase();
            const hot = [...emphasis].some(
              (k) => clean === k || clean.includes(k) || k.includes(clean),
            );
            return (
              <span
                key={`${word}-${i}`}
                style={{
                  fontFamily: "Montserrat, Helvetica, Arial, sans-serif",
                  fontSize: 34,
                  fontWeight: 800,
                  lineHeight: 1.2,
                  color: hot ? "#E9C46A" : "#FFFFFF",
                  textShadow:
                    "0 0 2px #000, 0 2px 0 #000, 2px 0 0 #000, -2px 0 0 #000, 0 -2px 0 #000, 3px 3px 0 #000",
                }}
              >
                {word}
              </span>
            );
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};
