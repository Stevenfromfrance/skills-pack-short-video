import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

/** Right-side HUD frame for technical props — never over character face */
export const HudPanel: React.FC<{
  src: string;
  startFrame?: number;
  label?: string;
}> = ({ src, startFrame = 0, label }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = Math.max(0, frame - startFrame);
  const enter = spring({
    frame: local,
    fps,
    config: { damping: 16, stiffness: 120 },
  });
  const opacity = interpolate(local, [0, 8], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ pointerEvents: "none", zIndex: 4 }}>
      <div
        style={{
          position: "absolute",
          left: "52%",
          top: "14%",
          width: "44%",
          height: "38%",
          opacity,
          transform: `translateY(${(1 - enter) * 36}px) scale(${0.92 + enter * 0.08})`,
          borderRadius: 14,
          border: "2px solid rgba(244,241,234,0.35)",
          background:
            "linear-gradient(160deg, rgba(26,28,42,0.92), rgba(14,16,24,0.88))",
          boxShadow: "0 18px 40px rgba(0,0,0,0.45)",
          overflow: "hidden",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          padding: 12,
        }}
      >
        <div
          style={{
            position: "absolute",
            top: 8,
            left: 12,
            fontSize: 11,
            letterSpacing: 1.5,
            color: "#2A9D8F",
            fontFamily: "Montserrat, Helvetica, Arial, sans-serif",
            fontWeight: 700,
          }}
        >
          SPEC VIEW
        </div>
        <Img
          src={staticFile(src)}
          style={{
            width: "92%",
            height: "78%",
            objectFit: "contain",
            imageRendering: "auto",
            marginTop: 10,
          }}
        />
        {label ? (
          <div
            style={{
              position: "absolute",
              bottom: 8,
              fontSize: 13,
              color: "#F4F1EA",
              fontFamily: "Montserrat, Helvetica, Arial, sans-serif",
              fontWeight: 600,
              opacity: 0.9,
            }}
          >
            {label}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};
