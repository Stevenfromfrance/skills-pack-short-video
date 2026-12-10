import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile } from "remotion";
import { CaptionBurn } from "../components/CaptionBurn";
import { Character } from "../components/Character";
import { CtaBanner } from "../components/CtaBanner";
import { HudPanel } from "../components/HudPanel";
import { KineticType } from "../components/KineticType";
import { SceneBlackboard } from "../components/SceneBlackboard";
import { SceneLab } from "../components/SceneLab";
import { shots } from "../lib/timing";

const BODY = "assets/character/body_full.png";
const EXPR = "library/sprites/expressions/hero.png";
const MECH = "library/sprites/mechanic/hero.png";
const DANCE = "library/sprites/dance/hero.png";

export const Ep01KnowYourSpecs: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: "#1A1C2A" }}>
      <Audio src={staticFile("vo.wav")} />
      <Audio src={staticFile("bed.wav")} volume={0.05} />

      <Sequence from={shots.hook.from} durationInFrames={shots.hook.duration}>
        <SceneLab dim={0.3}>
          <Character scene="lab" bodySrc={EXPR} gesture="chin" />
        </SceneLab>
        <HudPanel src="library/vehicles/vehicle-escooter-purple.png" label="E-BIKE OVERVIEW" />
        <KineticType text="KNOW YOUR SPECS" startFrame={6} zone="spec" />
      </Sequence>

      <Sequence from={shots.why.from} durationInFrames={shots.why.duration}>
        <SceneBlackboard dim={0.18}>
          <Character scene="board" bodySrc={EXPR} gesture="explain" />
        </SceneBlackboard>
        <KineticType text="EVERY PART HAS A LIMIT" startFrame={4} fontSize={30} zone="board" />
      </Sequence>

      <Sequence from={shots.battery.from} durationInFrames={shots.battery.duration}>
        <SceneLab>
          <Character scene="lab" bodySrc={BODY} gesture="point" />
        </SceneLab>
        <HudPanel src="library/props/connectors/prop-cables-red-black-lugs.png" label="V · A · Ah" />
        <KineticType text="V · A · Ah" startFrame={8} zone="spec" />
      </Sequence>

      <Sequence from={shots.bms.from} durationInFrames={shots.bms.duration}>
        <SceneBlackboard dim={0.14}>
          <Character scene="board" bodySrc={BODY} gesture="point" />
        </SceneBlackboard>
        <KineticType
          text="BMS = BODYGUARD"
          startFrame={6}
          color="#E9C46A"
          fontSize={30}
          zone="board"
        />
      </Sequence>

      <Sequence from={shots.cables.from} durationInFrames={shots.cables.duration}>
        <SceneLab dim={0.3}>
          <Character scene="lab" bodySrc={EXPR} gesture="explain" />
        </SceneLab>
        <Sequence durationInFrames={Math.floor(shots.cables.duration / 2)}>
          <HudPanel src="library/props/connectors/prop-cables-red-black-lugs.png" label="6 AWG" />
        </Sequence>
        <Sequence
          from={Math.floor(shots.cables.duration / 2)}
          durationInFrames={Math.ceil(shots.cables.duration / 2)}
        >
          <HudPanel src="library/props/connectors/prop-anderson-red-kit.png" label="ANDERSON RATING" />
        </Sequence>
        <KineticType text="6 AWG · ANDERSON" startFrame={4} fontSize={28} zone="spec" />
      </Sequence>

      <Sequence from={shots.controller.from} durationInFrames={shots.controller.duration}>
        <SceneLab>
          <Character scene="lab" bodySrc={MECH} gesture="point" />
        </SceneLab>
        <HudPanel src="library/props/power/prop-motor-controller-ecu.png" label="CONTROLLER" />
        <KineticType
          text="IBAT vs IPHASE"
          startFrame={10}
          color="#2A9D8F"
          fontSize={30}
          zone="spec"
        />
      </Sequence>

      <Sequence from={shots.motor.from} durationInFrames={shots.motor.duration}>
        <SceneLab dim={0.28}>
          <Character scene="lab" bodySrc={BODY} gesture="explain" />
        </SceneLab>
        <HudPanel src="library/props/motors/prop-hub-motor.png" label="HUB MOTOR" />
        <KineticType text="MOTOR LIMITS" startFrame={6} zone="spec" />
      </Sequence>

      <Sequence from={shots.payoff.from} durationInFrames={shots.payoff.duration}>
        <SceneLab dim={0.26}>
          <Character scene="lab" bodySrc={DANCE} gesture="idle" />
        </SceneLab>
        <KineticType
          text="WEAKEST LINK WINS"
          startFrame={4}
          color="#C45C26"
          fontSize={30}
          zone="spec"
        />
        <CtaBanner text="EP.02 — Tune under your ceilings" />
      </Sequence>

      <CaptionBurn />
    </AbsoluteFill>
  );
};
