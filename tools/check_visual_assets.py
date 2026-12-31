"""Verify candidate asset metadata and identity, not artistic consistency."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
registry = json.loads((root / "assets/development/registry.json").read_text())
shots = json.loads((root / "production/pilot/shots.json").read_text())
beats = {item["beat"] for item in shots["shots"]}
assert registry["status"] == "visual-development"
assert (root / registry["source_anchor"]).is_file()
assert len({item["id"] for item in registry["assets"]}) == len(registry["assets"])
for item in registry["assets"]:
    path = (root / item["path"]).resolve()
    assert path.is_relative_to(root) and path.is_file()
    data = path.read_bytes()
    assert data[:4] == b"RIFF" and data[8:12] == b"WEBP"
    assert hashlib.sha256(data).hexdigest() == item["sha256"]
    assert item["status"] == "candidate"
    assert set(item["beats"]) <= beats
    assert len(item["dimensions"]) == 2 and min(item["dimensions"]) > 0
print(f"PASS: {len(registry['assets'])} candidate images, file digests and beat references checked.")
