import React from "react";
import { AbsoluteFill, Sequence } from "remotion";
import { PhotoPlate } from "./PhotoPlate";
import { TextureLayer } from "./TextureLayer";
import { KineticType } from "./KineticType";
import { SafeFrame } from "./SafeFrame";

/**
 * Exemple : hook mix photo + kinetic type + grain.
 * Remplacer les chemins public/ par les assets du projet.
 */
export const ShortExample: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: "#0E1116" }}>
      <Sequence from={0} durationInFrames={90}>
        <PhotoPlate src="assets/a-hook-hero.png" startFrame={0} endFrame={90} />
        <AbsoluteFill style={{ backgroundColor: "rgba(0,0,0,0.35)" }} />
        <SafeFrame>
          <KineticType text="Tu fais cette erreur ?" startFrame={6} />
        </SafeFrame>
        <TextureLayer src="textures/grain-subtle.png" opacity={0.12} />
      </Sequence>
    </AbsoluteFill>
  );
};

// Register in Root.tsx:
// <Composition id="short-example" component={ShortExample}
//   durationInFrames={900} fps={30} width={1080} height={1920} />
