#!/usr/bin/env node
/**
 * Architecture guide Étape 1 — alpha crisp + canonical lab layer names.
 * Usage: node scripts/process-assets.js
 */
const fs = require("fs");
const path = require("path");
const sharp = require("sharp");

const ROOT = path.join(__dirname, "..");
const PUB = path.join(ROOT, "public");
const LAB = path.join(PUB, "library", "environments", "lab");

async function hardenAlpha(input, output, { threshold = 180, erode = false } = {}) {
  const { data, info } = await sharp(input)
    .ensureAlpha()
    .raw()
    .toBuffer({ resolveWithObject: true });

  const px = info.width * info.height;
  const out = Buffer.from(data);

  for (let i = 0; i < px; i++) {
    const a = out[i * 4 + 3];
    const hard = a < threshold ? 0 : 255;
    out[i * 4 + 3] = hard;
    if (hard === 0) {
      out[i * 4] = 0;
      out[i * 4 + 1] = 0;
      out[i * 4 + 2] = 0;
    }
  }

  if (erode) {
    const w = info.width;
    const h = info.height;
    const alpha = Buffer.alloc(px);
    for (let i = 0; i < px; i++) alpha[i] = out[i * 4 + 3];
    const eroded = Buffer.alloc(px);
    for (let y = 0; y < h; y++) {
      for (let x = 0; x < w; x++) {
        const i = y * w + x;
        if (alpha[i] === 0) {
          eroded[i] = 0;
          continue;
        }
        let keep = 1;
        for (let dy = -1; dy <= 1 && keep; dy++) {
          for (let dx = -1; dx <= 1 && keep; dx++) {
            const nx = x + dx;
            const ny = y + dy;
            if (nx < 0 || ny < 0 || nx >= w || ny >= h) continue;
            if (alpha[ny * w + nx] === 0) keep = 0;
          }
        }
        eroded[i] = keep ? 255 : 0;
      }
    }
    for (let i = 0; i < px; i++) {
      out[i * 4 + 3] = eroded[i];
      if (eroded[i] === 0) {
        out[i * 4] = 0;
        out[i * 4 + 1] = 0;
        out[i * 4 + 2] = 0;
      }
    }
  }

  await sharp(out, {
    raw: { width: info.width, height: info.height, channels: 4 },
  })
    .png()
    .toFile(output);
}

function walkPngs(dir, acc = []) {
  if (!fs.existsSync(dir)) return acc;
  for (const name of fs.readdirSync(dir)) {
    const p = path.join(dir, name);
    if (fs.statSync(p).isDirectory()) walkPngs(p, acc);
    else if (/\.png$/i.test(name) && !name.startsWith(".")) acc.push(p);
  }
  return acc;
}

async function ensureLabLayers() {
  const back = path.join(LAB, "env-lab-back.png");
  const desk = path.join(LAB, "env-lab-desk-fg.png");
  if (!fs.existsSync(back) || !fs.existsSync(desk)) {
    throw new Error("Missing lab back/desk layers");
  }
  await hardenAlpha(desk, desk, { threshold: 100, erode: false });
  fs.copyFileSync(back, path.join(LAB, "bg_lab_back.png"));
  fs.copyFileSync(desk, path.join(LAB, "fg_lab_desk.png"));
  console.log("lab → bg_lab_back.png + fg_lab_desk.png");
}

async function main() {
  await ensureLabLayers();

  // Props / HUD: hard alpha + 1px erode (guide §5)
  for (const f of walkPngs(path.join(PUB, "library", "props"))) {
    await hardenAlpha(f, f, { threshold: 180, erode: true });
    console.log("prop", path.relative(PUB, f));
  }
  for (const f of walkPngs(path.join(PUB, "library", "vehicles"))) {
    await hardenAlpha(f, f, { threshold: 180, erode: true });
    console.log("vehicle", path.relative(PUB, f));
  }

  // Hero sprites: crisp threshold only (no erode — preserves hair)
  for (const f of walkPngs(path.join(PUB, "library", "sprites"))) {
    if (!/hero\.png$/i.test(f) && !/\/assets\/character\//.test(f)) continue;
    await hardenAlpha(f, f, { threshold: 160, erode: false });
    console.log("sprite", path.relative(PUB, f));
  }

  console.log("process-assets done");
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
