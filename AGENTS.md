# Xunji Otter contribution guide

This repository packages one Codex pet and a separate set of optional showcase
animations. Keep the two layers independent.

- `packages/codex/xunji-otter/` is the installable Codex package. Its atlas must
  remain a v2, 8-column by 11-row, 1536×2288 WebP with RGBA data.
- `extras/animations.json` is the source of truth for non-Codex animations.
  Extra frames and GIFs must never be appended to the Codex atlas.
- Keep all repository paths relative and portable. Do not commit local home
  paths, credentials, private links, generated prompts, or internal material.
- Do not hand-edit binary art. Regenerate it from an approved source and update
  provenance notes when an asset changes.
- Prefer small, reviewable changes. Do not commit or push on a contributor's
  behalf unless they explicitly request it.

Before handing off a change, run:

```bash
make check
```

If binary assets have not been populated yet, run the checks that do not depend
on them:

```bash
python scripts/public_scan.py
python -m pytest -q tests/test_package.py -k extras
```
