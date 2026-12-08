# Brand guidelines — mental-model-first

## Identity

- Wordmark and canonical skill identifier: `mental-model-first`
- User-facing plugin display name: **Mental Model First**
- Tagline: **From Chaos to Clarity.**
- Mission: Understand deeply. Think independently.
- Core philosophy: Visualization helps you see. A mental model helps you understand.
- Audience: anyone who wants to understand something, regardless of discipline or professional background.

**The Untangling** represents the transition from complexity to clarity: intersecting, tapered ribbons resolve into a flowing form, with an aqua four-point insight star.

## Logo

Use the [Master Vector v1.0](assets/brand/vector/master-vector.svg) for new artwork. See the [vector kit](assets/brand/vector/README.md) for dark, light and monochrome variants.

Preserve the original proportions, asymmetry, crossings, taper and star position. Choose the appropriate variant for the background, maintain clear space and verify readability at small sizes.

For app and plugin icons, use the canonical mark on a square Chaos Black canvas, with sufficient clear space. Preserve the aqua insight star and silver-white ribbons; omit wordmark and tagline at icon sizes. Do not replace the mark with unrelated symbols or palettes. Review small-size legibility before approval. The approved plugin icon applies a 2.5% leftward optical-centering offset (40 px on its 1600 × 1600 viewBox) to the complete mark; ribbon geometry, crossings, colors and the star's position relative to the ribbons remain unchanged. This is a plugin-icon adaptation only and does not modify the master vector. For the ChatGPT plugin package, `composerIcon` continues to use the approved SVG, while `logo` uses a 128 px PNG export of that same approved square artwork as a listing-icon compatibility trial. The bundled Skill also defines its own ChatGPT presentation in `skills/mental-model-first/agents/openai.yaml`, with the same brand icon for its small and large icon slots. These are distribution-layer metadata and assets; they do not alter the teaching instructions or master vector.

## Color

| Token | Hex | Role |
|---|---|---|
| Chaos Black | `#0B0F14` | Dark canvas, primary ink on light |
| Clarity Aqua | `#00E5D6` | Insight and meaningful emphasis |
| Soft White | `#F7FAF9` | Light canvas, primary text on dark |
| Cool Gray | `#C9CED1` | Secondary text on dark |

The color direction is inspired by [Aqua Splash (PANTONE 14-4812), Pantone Color of the Year 2027](https://www.pantone.com/color-of-the-year/2027). Clarity Aqua is the project's custom digital brand color, not an exact Pantone conversion. Preserve the digital tokens above. On light backgrounds use dark text for readability. Verify contrast and never rely on color alone to communicate meaning.

## Motion and visual language

The [motion identity](assets/motion/untangling-v3.mp4) depicts independent particles converging into ribbons and an insight star. The [README animation](assets/motion/untangling-v3-once.gif) is a lightweight derivative.

Show meaningful relationships rather than decorative complexity. Use readable labels, consistent visual semantics, restrained accents and clear composition.

Educational motion should reveal changes in state or quantity. Provide an accessible text equivalent. The [fraction-division demonstration](assets/visuals/experience-the-difference.gif) is an authored illustration of the method, not a captured benchmark result.

## Voice

Intelligent, not complicated. Confident, not arrogant. Clear, not oversimplified.

Lead with curiosity and relatable questions across disciplines. Distinguish illustrations, hypotheses and evidence. Avoid claims of demonstrated learning gains or platform compatibility without recorded tests.

## Assets

| Directory | Contents |
|---|---|
| [assets/brand/](assets/brand/) | Raster marks, avatars, icons and reference artwork |
| [assets/brand/vector/](assets/brand/vector/) | Master vector and logo variants |
| [assets/motion/](assets/motion/) | GIF and MP4 motion assets |
| [assets/visuals/](assets/visuals/) | Educational illustrations and bilingual diagrams |
| [scripts/](scripts/) | Motion generation source |

The [motion generator](scripts/untangling-motion-v3.py) uses [raster reference artwork](assets/brand/logo-reference-crop.png), Python, NumPy, OpenCV, SciPy, Pillow, FFmpeg and Lato fonts. It generates the MP4 and sample frames, not the GIF; the font paths are Linux-specific.

The raster avatars and vector kit are not pixel-identical. The vector kit preserves consistent geometry across its variants. Small-size legibility has not been validated.

## Attribution

Created by [@lhducc](https://github.com/lhducc). Developed with OpenAI's ChatGPT.

This is an independent project, not an official OpenAI project. See the [README](README.md#license) for license status.
