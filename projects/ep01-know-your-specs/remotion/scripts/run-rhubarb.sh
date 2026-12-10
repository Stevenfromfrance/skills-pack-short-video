#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REPO="$(cd "$ROOT/../../.." && pwd)"
RHUBARB="$REPO/tools/rhubarb/Rhubarb-Lip-Sync-1.14.0-macOS/rhubarb"
cd "$ROOT"
"$RHUBARB" -f json -o src/data/lipsync.json public/vo.wav --extendedShapes GHX
python3 <<'PY'
import json
from pathlib import Path
data = json.loads(Path("src/data/lipsync.json").read_text())
fps, n = 30, 3360
MAP = {"A":"A","B":"B","C":"C","D":"D","E":"E","F":"F","G":"B","H":"C","X":"A"}
frames = ["A"] * n
for cue in data["mouthCues"]:
    shape = MAP.get(cue["value"], "A")
    a = int(cue["start"] * fps)
    b = max(a + 1, int(cue["end"] * fps))
    for i in range(max(0, a), min(n, b)):
        frames[i] = shape
Path("src/data/lipsync-frames.json").write_text(
    json.dumps({"fps": fps, "duration": data["metadata"]["duration"], "frames": frames})
)
print("wrote src/data/lipsync-frames.json", len(frames))
PY
