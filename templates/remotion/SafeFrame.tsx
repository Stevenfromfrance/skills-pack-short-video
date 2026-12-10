import React from "react";
import { AbsoluteFill } from "remotion";

/** Safe margins approx TikTok / Reels / Shorts UI chrome */
export const SAFE = {
  top: 160,
  bottom: 320,
  left: 64,
  right: 120,
} as const;

type Props = {
  children: React.ReactNode;
  debug?: boolean;
};

export const SafeFrame: React.FC<Props> = ({ children, debug = false }) => {
  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          top: SAFE.top,
          bottom: SAFE.bottom,
          left: SAFE.left,
          right: SAFE.right,
          outline: debug ? "1px solid rgba(0,255,120,0.5)" : undefined,
          boxSizing: "border-box",
        }}
      >
        {children}
      </div>
    </AbsoluteFill>
  );
};
