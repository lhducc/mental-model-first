# Plugin icon optical-centering study

Status: experimental only. These files do not replace `assets/brand/plugin-icon.svg` and are not approved for distribution.

The current square plugin icon uses a horizontally asymmetric mark. The master artwork is intentionally preserved; this study tests only a horizontal translation of the complete mark to compensate for perceived right-heavy visual weight at small square sizes.

| Variant | Transform | Change |
|---|---|---|
| Conservative | `translate(32.5 507.5)` | 40 px left (2.5% of 1600 px canvas) |
| Stronger | `translate(8.5 507.5)` | 64 px left (4% of 1600 px canvas) |

No ribbon paths, intersections, gradients, star geometry, colors, or master-vector files are changed. The original plugin icon remains untouched.

Review both variants at 32 px, 128 px, and 512 px on light and dark UI surfaces before selecting one. If neither reads better, discard both and retain the current icon. This is an optical-centering experiment, not a redesign or approval of new master geometry.
