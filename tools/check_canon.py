"""Dependency-free structural checks for PhiTeam369 development documents."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = json.loads((ROOT / "canon/registry.json").read_text(encoding="utf-8"))
STATES = {"seed", "outline", "script-draft", "production-approved", "released"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check():
    require(REGISTRY["schema_version"] == 1, "unsupported schema")
    branches = {b["id"]: b for b in REGISTRY["branches"]}
    episodes = {e["id"]: e for e in REGISTRY["episodes"]}
    require(len(branches) == len(REGISTRY["branches"]), "duplicate branch")
    require(len(episodes) == len(REGISTRY["episodes"]), "duplicate episode")
    require("prime" in branches, "missing prime")
    for key, branch in branches.items():
        seen = {key}
        parent = branch["parent"]
        while parent is not None:
            require(parent in branches and parent not in seen, f"unknown/cyclic parent: {key}")
            seen.add(parent)
            parent = branches[parent]["parent"]
        divergence = branch["diverges_after"]
        if divergence is not None:
            require(divergence in episodes, f"unknown divergence: {key}")
    for key, episode in episodes.items():
        require(re.fullmatch(r"[A-Za-z0-9_-]+", key), f"bad id: {key}")
        require(episode["branch"] in branches, f"unknown branch: {key}")
        require(episode["status"] in STATES, f"unknown status: {key}")
        source = (ROOT / episode["source"]).resolve()
        require(source.is_relative_to(ROOT) and source.is_file(), f"invalid source: {key}")
        if episode["status"] in {"outline", "script-draft"}:
            require(episode["title"].casefold() in source.read_text(encoding="utf-8").casefold(), f"title missing: {key}")
        for dep in episode["depends_on"]:
            require(dep in episodes and dep != key, f"bad dependency: {key} -> {dep}")
        if "retells" in episode:
            require(episode["retells"] in episode["depends_on"], f"retelling is not an explicit dependency: {key}")
        if episode["status"] == "released":
            require(bool(episode.get("release_record")), f"missing release record: {key}")
    active, done = set(), set()

    def visit(key):
        require(key not in active, f"dependency cycle at {key}")
        if key in done:
            return
        active.add(key)
        for dep in episodes[key]["depends_on"]:
            visit(dep)
        active.remove(key)
        done.add(key)

    for key in episodes:
        visit(key)
    for doc in ROOT.rglob("*.md"):
        for href in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if ":" in href or href.startswith("#"):
                continue
            target = (doc.parent / href.split("#", 1)[0]).resolve()
            require(target.is_relative_to(ROOT) and target.exists(), f"broken local link: {doc.name} -> {href}")
    print(f"PASS: {len(episodes)} episode records, {len(branches)} branch, dependencies and local Markdown links checked.")


if __name__ == "__main__":
    check()
