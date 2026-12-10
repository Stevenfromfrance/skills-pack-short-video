import React, { useMemo } from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import lipsyncFrames from "../data/lipsync-frames.json";

type Scene = "lab" | "board";
type Gesture = "idle" | "chin" | "point" | "explain";

type Props = {
  scene?: Scene;
  bodySrc?: string;
  gesture?: Gesture;
  startFrame?: number;
};

/** Rhubarb phonemes → char_mouth_*.png (A–H, X) */
const MOUTH: Record<string, string> = {
  A: "assets/character/char_mouth_A.png",
  B: "assets/character/char_mouth_B.png",
  C: "assets/character/char_mouth_C.png",
  D: "assets/character/char_mouth_D.png",
  E: "assets/character/char_mouth_E.png",
  F: "assets/character/char_mouth_F.png",
  G: "assets/character/char_mouth_G.png",
  H: "assets/character/char_mouth_C.png",
  X: "assets/character/char_mouth_X.png",
};

const ARM_LEFT: Record<Gesture, string> = {
  idle: "assets/character/arm_left_idle.png",
  chin: "assets/character/arm_left_idle.png",
  point: "assets/character/arm_left_point.png",
  explain: "assets/character/arm_left_point.png",
};

const ARM_RIGHT: Record<Gesture, string> = {
  idle: "assets/character/arm_right_gesture.png",
  chin: "assets/character/arm_right_chin.png",
  point: "assets/character/arm_right_gesture.png",
  explain: "assets/character/arm_right_gesture.png",
};

/** Deterministic pseudo-random 0..1 from frame (no Math.random in Remotion) */
const hash01 = (n: number) => {
  const x = Math.sin(n * 12.9898) * 43758.5453;
  return x - Math.floor(x);
};

/**
 * Living character: Rhubarb lip-sync + breath + blink + spring arms + head nod.
 * Layer order inside box: body → arms → mouth → eyes.
 */
export const Character: React.FC<Props> = ({
  scene = "lab",
  bodySrc = "assets/character/body_full.png",
  gesture = "idle",
  startFrame = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = Math.max(0, frame - startFrame);

  const opacity = interpolate(local, [0, 8], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // --- Lip-sync from public/lipsync.json (pre-baked frame map) ---
  const shapes = (lipsyncFrames as { frames: string[] }).frames;
  const mouthKey = shapes[Math.min(frame, shapes.length - 1)] ?? "X";
  const mouthSrc = MOUTH[mouthKey] ?? MOUTH.X;
  const talking = mouthKey !== "A" && mouthKey !== "X";
  const mouthOpen =
    mouthKey === "D" ? 1 : mouthKey === "C" || mouthKey === "E" ? 0.7 : talking ? 0.4 : 0;

  // --- Idle breath (torso/shoulders): sin frame/18 ---
  const breath = Math.sin(frame / 18);
  const breathY = breath * 3.2;
  const breathScale = 1 + breath * 0.012;

  // --- Blink every ~90–120f with deterministic jitter, closed 3–4f ---
  const blinkPeriod = useMemo(() => {
    // rebuild period buckets so blinks aren't metronomic
    const periods: number[] = [];
    let t = 0;
    let i = 0;
    while (t < 4000) {
      const p = 90 + Math.floor(hash01(i + 7) * 31); // 90..120
      periods.push(p);
      t += p;
      i++;
    }
    return periods;
  }, []);
  let blinkAt = 0;
  let eyesClosed = false;
  let closedFrames = 3;
  for (let i = 0; i < blinkPeriod.length; i++) {
    closedFrames = 3 + (hash01(i + 99) > 0.5 ? 1 : 0); // 3 or 4
    const next = blinkAt + blinkPeriod[i];
    if (frame >= blinkAt && frame < blinkAt + closedFrames) {
      eyesClosed = true;
      break;
    }
    if (frame < next) break;
    blinkAt = next;
  }

  // --- Gesture springs (arms / lean) ---
  const targetLean =
    gesture === "point" ? 1 : gesture === "explain" ? 0.55 : gesture === "chin" ? -0.4 : 0;
  const gSpring = spring({
    frame: local,
    fps,
    config: { damping: 16, stiffness: 100 },
  });
  const lean = targetLean * gSpring;

  const armLRot = spring({
    frame: local,
    fps,
    config: { damping: 14, stiffness: 80 },
  }) * (gesture === "point" ? -12 : gesture === "explain" ? -8 : gesture === "chin" ? 4 : 0);

  const armRRot = spring({
    frame: local,
    fps,
    config: { damping: 14, stiffness: 85 },
  }) * (gesture === "chin" ? 10 : gesture === "point" ? -6 : gesture === "explain" ? 8 : 0);

  // --- Head micro-nod synced to VO accents (mouth openness proxy) ---
  const headNod = talking
    ? Math.sin(frame / 6.5) * (1.2 + mouthOpen * 2.2) + mouthOpen * 1.5
    : Math.sin(frame / 40) * 0.5;
  const headTilt = Math.sin(frame / 33) * 0.6 + lean * 1.2;

  const box: React.CSSProperties =
    scene === "board"
      ? {
          position: "absolute",
          left: "-4%",
          bottom: "-12%",
          width: "56%",
          height: "88%",
          transform: `translateY(${breathY}px) rotate(${lean * 2.2}deg) scale(${1.34 * breathScale})`,
          transformOrigin: "50% 90%",
        }
      : {
          position: "absolute",
          left: "1%",
          bottom: "22%",
          width: "46%",
          height: "68%",
          transform: `translateY(${breathY}px) rotate(${lean * 1.1}deg) scale(${breathScale})`,
          transformOrigin: "50% 85%",
        };

  return (
    <AbsoluteFill style={{ opacity, pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: scene === "board" ? "8%" : "10%",
          bottom: scene === "board" ? "2%" : "26%",
          width: scene === "board" ? "38%" : "26%",
          height: "6%",
          background:
            "radial-gradient(ellipse at center, rgba(0,0,0,0.38) 0%, transparent 70%)",
          opacity: 0.55,
        }}
      />

      <div style={box}>
        {/* Body / torso base */}
        <Img
          src={staticFile(bodySrc)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "contain",
            objectPosition: "bottom center",
            imageRendering: "pixelated",
            transform: `rotate(${headTilt * 0.15}deg)`,
            transformOrigin: "50% 35%",
          }}
        />

        {/* Left arm overlay — spring rotation */}
        <Img
          src={staticFile(ARM_LEFT[gesture])}
          style={{
            position: "absolute",
            inset: 0,
            width: "100%",
            height: "100%",
            objectFit: "contain",
            objectPosition: "bottom center",
            imageRendering: "pixelated",
            opacity: 0.92,
            transform: `rotate(${armLRot}deg)`,
            transformOrigin: "42% 38%",
            pointerEvents: "none",
          }}
        />

        {/* Right arm overlay */}
        <Img
          src={staticFile(ARM_RIGHT[gesture])}
          style={{
            position: "absolute",
            inset: 0,
            width: "100%",
            height: "100%",
            objectFit: "contain",
            objectPosition: "bottom center",
            imageRendering: "pixelated",
            opacity: 0.92,
            transform: `rotate(${armRRot}deg)`,
            transformOrigin: "58% 38%",
            pointerEvents: "none",
          }}
        />

        {/* Head nod wrapper for mouth + eyes */}
        <div
          style={{
            position: "absolute",
            inset: 0,
            transform: `translateY(${headNod}px) rotate(${headTilt}deg)`,
            transformOrigin: "50% 28%",
            pointerEvents: "none",
          }}
        >
          {/* Always show mouth for continuous lip-sync (X/A ≈ closed) */}
          <Img
            src={staticFile(mouthSrc)}
            style={{
              position: "absolute",
              left: "48%",
              top: "40%",
              width: talking ? "10%" : "8%",
              height: "auto",
              imageRendering: "pixelated",
              transform: "translateX(-50%)",
              opacity: talking ? 0.95 : 0.35,
            }}
          />

          {eyesClosed ? (
            <Img
              src={staticFile("assets/character/char_eyes_closed.png")}
              style={{
                position: "absolute",
                left: "36%",
                top: "28%",
                width: "28%",
                height: "auto",
                imageRendering: "pixelated",
                opacity: 0.9,
              }}
            />
          ) : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};

/** Back-compat alias */
export const CharacterRig = Character;
