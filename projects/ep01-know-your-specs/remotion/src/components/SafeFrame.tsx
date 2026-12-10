import React from "react";
import { AbsoluteFill } from "remotion";

export const SAFE = { top: 160, bottom: 320, left: 64, right: 120 } as const;

export const SafeFrame: React.FC<{ children: React.ReactNode; debug?: boolean }> = ({
  children,
  debug = false,
}) => (
  <AbsoluteFill>
    <div
      style={{
        position: "absolute",
        top: SAFE.top,
        bottom: SAFE.bottom,
        left: SAFE.left,
        right: SAFE.right,
        outline: debug ? "1px solid rgba(0,255,120,0.4)" : undefined,
      }}
    >
      {children}
    </div>
  </AbsoluteFill>
);
