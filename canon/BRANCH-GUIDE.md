# Branching the Parallax

A branch is a storytelling relationship, not a claim to someone else's world or a Git permission. The prime branch is the published baseline for the flagship show. Other branches can diverge, revisit or disagree without losing their own continuity. An idea being present in this repository does not mean it is canon, licensed for reuse or produced.

## Story states

- **seed:** premise with no production commitment
- **outline:** designed episode or arc, no completed screenplay
- **script-draft:** written screenplay for discussion
- **production-approved:** owner-reviewed and scoped for production
- **released:** actual reviewed media has been published, with its release and rights records

Only the owner or designated editorial steward can approve a prime canon promotion. No test or automated process grants approval.

## Propose a branch

1. Pick a reference episode or invent an independent starting point.
2. Name the branch distinctly, and specify its parent and divergence point (or use null for independent origin).
3. State what is shared, altered, unknown and independent. Preserve prior source versions rather than quietly rewriting their record.
4. Propose your script separately. Use a distinct branch ID, then add corresponding episode IDs; keep filenames and links stable.
5. List your original assets and relevant permissions. Ask before using real guests, private research or another contributor's protected characters/visuals. Public repository access is not a blanket license.

Example: a possible alternate branch, not registered canon:

```json
{
  "id": "alt-bellweather-local",
  "parent": "prime",
  "diverges_after": "E001",
  "premise": "Sera declines the trial and instead teaches temporary irrigation methods.",
  "shared": ["Bellweather", "Sera's request"],
  "changed": ["The choice at the control shed"],
  "unknown": ["Long-term station policy"]
}
```

A retelling is different from an alternate branch: E008 is planned as a prime-branch retelling of E001 from Sera's perspective. It should add knowledge about the existing event, not change observed facts. If the retelling requires contradictory events, label it as alternate.

## Reality boundary and evidence

A fictional event record is not a real engineering receipt. Keep real source research, if any is authorized for release, separately labeled and reviewed. Do not use private files, secrets, actual client infrastructure, personal contact information or unapproved guest identities in this public repository.

Each episode registry entry records status, branch, dependencies and source path. A promotion should preserve earlier status history in Git and identify the reviewed contribution. Revisions after release require a labeled version or correction, never erasure by force push.

Run `python3 tools/check_canon.py` before proposing changes. The script checks repository consistency, not artistic merit, rights, factual truth or publication permission.
