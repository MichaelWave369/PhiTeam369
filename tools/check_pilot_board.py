"""Validate the pilot planning board and original image; not a media QC check."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
plan = json.loads((root / "production/pilot/shots.json").read_text())
registry = json.loads((root / "canon/registry.json").read_text())
assert plan["episode"] in {e["id"] for e in registry["episodes"]}
assert plan["status"] == "planning-only"
shots = plan["shots"]
assert {s["beat"] for s in shots} == set(range(1, 13))
assert len({s["id"] for s in shots}) == len(shots)
time = 0
prior_beat = 0
for s in shots:
    assert s["start_s"] == time and s["duration_s"] > 0
    assert s["beat"] >= prior_beat
    assert s["status"] == "planned" and s["description"].strip()
    time += s["duration_s"]
    prior_beat = s["beat"]
assert time == plan["target_runtime_seconds"] == 600
image = root / "assets/concept/porchrunner-heli-v001.webp"
assert hashlib.sha256(image.read_bytes()).hexdigest() == "bbcf0d0dfa631669475db649dc9dbb40d5e264b1fd75ba4589b26559c8596af1"
print(f"PASS: {len(shots)} planned shots, 12 ordered beats, {time}s continuous timing, Heli original image digest.")
