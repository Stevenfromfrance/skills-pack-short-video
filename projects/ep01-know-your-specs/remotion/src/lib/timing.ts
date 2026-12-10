/** Synced to cleaned user-clone VO */
export const FPS = 30;
export const TOTAL_FRAMES = 3360;

export const shots = {
  hook: { from: 0, duration: 238 },
  why: { from: 238, duration: 260 },
  battery: { from: 498, duration: 588 },
  bms: { from: 1087, duration: 458 },
  cables: { from: 1545, duration: 435 },
  controller: { from: 1980, duration: 710 },
  motor: { from: 2690, duration: 407 },
  payoff: { from: 3098, duration: 260 },
} as const;
