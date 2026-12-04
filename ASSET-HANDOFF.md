# mental-model-first — Brand asset handoff

Target repository: https://github.com/lhducc/mental-model-first
Target branch: docs/brand-readme-v1

Extract the ZIP at the repository root (assets/ and scripts/ must sit next to README.md).
Do not extract into an extra nested folder. Do not replace README.md, README.vi.md, BRAND.md or SKILL.md.

## Naming and usage

- assets/brand/logo-reference-crop.png: exact approved raster reference used by the animation generator.
- assets/brand/logomark-dark.png: original dark artwork.
- assets/brand/logomark-transparent.png: raster transparent extraction.
- assets/brand/logomark-white.png / logomark-black.png: monochrome alternatives.
- assets/brand/avatar-dark-512.png / avatar-light-512.png: profile avatars.
- assets/brand/avatar-dark-128.png / avatar-light-128.png: smaller avatars.
- assets/brand/icon-dark-32.png / icon-light-32.png: small icon derivatives (legibility not validated).
- assets/brand/avatar-light-master.png: corrected light raster artwork, 1254 × 1254; regenerated from reference, not a pixel-exact vector equivalent.
- assets/brand/lockup-horizontal-dark.png: original horizontal lockup.
- assets/brand/favicon.ico: existing favicon from the previous kit (not regenerated; inspect before public use).
- assets/motion/untangling-v3.gif: approved README animation, 720 × 405.
- assets/motion/untangling-v3.mp4: approved video master, 960 × 540, 60 FPS.
- scripts/untangling-motion-v3.py: original motion generator with input/output paths adapted to this repository layout. Requires Python, numpy, opencv-python, scipy, Pillow, FFmpeg and Lato fonts at the Linux paths in the script. Generates MP4 and sample frames, not GIF. Syntax checked, not re-rendered after path changes.

Old defective light-background mark and light avatar derivatives are intentionally excluded. The fixed light artwork is only a raster avatar variant; a dedicated light logomark and master vector are still pending. Original preview board is excluded because it shows obsolete light assets. Social preview is pending.

## Git workflow (from the repository root)

First ensure working tree is clean or preserve your unrelated changes.

```sh
git fetch origin
git switch docs/brand-readme-v1
git pull --ff-only origin docs/brand-readme-v1
```

If the branch is not available locally, use `git switch --track origin/docs/brand-readme-v1` instead of the switch command. Extract after switching and pulling.

```sh
git add assets/brand assets/motion scripts/untangling-motion-v3.py
git diff --cached --stat
git commit -m "feat(brand): add The Untangling logo and motion assets"
git push origin docs/brand-readme-v1
```

Do not merge main yet. Do not regenerate the animation or alter the approved mark. Confirm the GIF and MP4 are present on the remote branch. README integration is a separate step.

Suggested README hero markup for the next step:

```html
<p align="center">
  <img src="assets/motion/untangling-v3.gif" alt="mental-model-first — From Chaos to Clarity" width="720">
</p>
```

The GIF already includes the product name and tagline; avoid visually duplicating them in a second hero banner. Keep an accessible textual heading and static alternative.
