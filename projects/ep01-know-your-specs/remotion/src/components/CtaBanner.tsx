import React from "react";
import { AbsoluteFill } from "remotion";

/** EP.02 CTA — clean banner above captions, not mid-screen clutter */
export const CtaBanner: React.FC<{ text: string }> = ({ text }) => (
  <AbsoluteFill style={{ zIndex: 5, pointerEvents: "none" }}>
    <div
      style={{
        position: "absolute",
        left: "8%",
        right: "8%",
        bottom: 250,
        textAlign: "center",
        background: "rgba(14,17,22,0.72)",
        border: "1px solid rgba(244,241,234,0.25)",
        borderRadius: 10,
        padding: "10px 14px",
        color: "#F4F1EA",
        fontFamily: "Montserrat, Helvetica, Arial, sans-serif",
        fontSize: 24,
        fontWeight: 700,
        letterSpacing: 0.3,
      }}
    >
      {text}
    </div>
  </AbsoluteFill>
);
