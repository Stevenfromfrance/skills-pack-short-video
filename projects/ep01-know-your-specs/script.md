# EP.01 — Know your specs
Slug: ep01-know-your-specs
Durée cible: ~110s (1:45–1:55) | Langue: EN | Voix: female (Jenny)
Plateformes: tiktok, youtube_shorts, reels, youtube

## Hook (0–8s)
VO: Before you tweak anything on your e-bike, there’s one thing to do first: know the specs of your parts. Battery, B.M.S., cables, hub motor, controller.
ON: KNOW YOUR SPECS
VISUEL: lab-vertical + emotion_surprise + escooter-purple

## Why (8–20s)
VO: Why? Because every part has a limit. And if you ask for more than it can give… you break it. Knowing your numbers means knowing how far you can push without frying your hardware.
ON: EVERY PART HAS A LIMIT
VISUEL: chalkboard + emotion_fail → present

## Battery (20–42s)
VO: We start with the battery. Three numbers to remember: voltage — in volts — current — in amps — and capacity — in amp-hours. Voltage is like electrical “pressure.” Often seventy-two volts nominal… and about eighty-four volts when it’s full. Amps are the “force” it can deliver: continuous, and peak for a short burst. Amp-hours are the “tank”: how long it lasts — not how hard it can punch in one hit.
ON: V · A · Ah
VISUEL: lab + present + cables-red-black (battery stand-in)

## BMS (42–57s)
VO: Right after that: the B.M.S. — your battery’s bodyguard. It cuts power if you pull too hard, or if things get too hot. Note its max discharge amps — for example one hundred fifty amps. And honestly? That’s often the most important limit on the whole build. Bigger than the big number on your controller.
ON: BMS = BODYGUARD
VISUEL: chalkboard + emotion_eureka + kinetic 150A

## Cables + Anderson (57–71s)
VO: And look at your cables too. Their thickness matters a lot — for example six AWG. Same with Anderson connectors: there are several ratings — one hundred twenty amps, one hundred seventy-five, three hundred fifty… An Anderson that’s too small can melt before the B.M.S. even has time to cut.
ON: 6 AWG · ANDERSON RATING
VISUEL: PROP_insert cables + anderson-red-kit + emotion_fail sting

## Controller (71–93s)
VO: Then the controller — the box that drives the motor. Note its voltage class, for example seventy-two volts. And especially two currents: battery current — what it pulls from the pack — and phase current — what it sends to the motor through the three big wires. Example: a Far Driver four-fifty — about two hundred amps on the battery side, four hundred fifty on the phases. That’s the box’s ceiling… not what you set on day one. Your B.M.S., your cables, and your motor often fail before it does.
ON: IBAT vs IPHASE
VISUEL: lab + repair_idle + motor-controller-ecu

## Motor / Wheel (93–107s)
VO: And the wheel — your motor. Note the manufacturer power rating, the intended voltage, the intended RPM — revolutions per minute — the max temperature, the temperature sensor type, and the number of pole pairs — often sixteen. Those numbers tell you what the motor can take without cooking.
ON: MOTOR LIMITS
VISUEL: PROP hub-motor + bldc-motor-orange + present

## Payoff / CTA (107–115s)
VO: In the end, the weakest link always decides — often the B.M.S. or the cables. Not the biggest marketing number. Next time: we tune calmly… under your ceilings.
ON: WEAKEST LINK WINS · EP.02
VISUEL: lab + talk_gesture → dance_viral soft

## Notes pédagogiques
- Concept: read specs before tune; weakest link rules
- Erreur: chasing controller marketing amps
- Next: EP.02 calm tuning under ceilings
