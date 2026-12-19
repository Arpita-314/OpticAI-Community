# Interpret a review result

**Task:** Understand why the client returned `review`, and decide whether to rescan, re-window or report the shift.

`review` is not an error. It means the sampled data cannot support a resolved shift under the client's rule. The `reasons` list says why. The client never smooths, fits or relaxes the rule to produce a number.

## Four invented cases

This program builds invented Lorentzian dips on a 0.01 nm grid. It needs only the installed client.

```python
import math
from opticai_client import compare_traces

def dip(center, ripple=0.0, start=1549.0, step=0.01, n=201):
    """Invented Lorentzian dip on a 0.01 nm grid, optional periodic ripple."""
    rows = []
    for k in range(n):
        w = start + k * step
        t = 1 - 0.86 / (1 + ((w - center) / 0.05) ** 2)
        rows.append((round(w, 2), t + ripple * math.sin(97 * k)))
    return rows

simulation = dip(1550.00)
cases = {
    "clean, +0.22 nm": dip(1550.22),
    "0.2% ripple": dip(1550.22, ripple=0.002),
    "shift below one grid step": dip(1550.01),
    "dip beyond the window": dip(1551.50),
}
for label, measurement in cases.items():
    r = compare_traces(simulation, measurement)
    shift = "withheld" if r["shift_nm"] is None else f"{r['shift_nm']:+.2f} nm"
    print(f"{label}: {r['status']}, {shift}, {r['reasons']}")
```

```text
clean, +0.22 nm: resolved, +0.22 nm, []
0.2% ripple: review, withheld, ['measurement.nonmonotonic_sides']
shift below one grid step: review, +0.01 nm, ['sampling_overlap']
dip beyond the window: review, withheld, ['measurement.edge_minimum']
```

## Reasons and what to do

| Reason | Shift | Meaning | Reasonable next step |
| --- | --- | --- | --- |
| `sampling_overlap` | Reported | The limits include zero. The grid cannot tell the minima apart | Rescan and resimulate both dips at finer spacing. Repeat to see the noise |
| `*.nonmonotonic_sides` | Withheld | A sample on one side of the minimum goes the wrong way. Usually noise, ripple or a second feature | Narrow the window to one dip, average repeated scans before export, or use a model fit outside this client |
| `*.edge_minimum` | Withheld | The lowest sample is the first or last point | Widen the window so the dip is interior |
| `*.tied_minimum` | Withheld | Two samples share the lowest value | Rescan at finer spacing, or check for clipping at the detector floor |
| `outside_shared_window` | Withheld | A dip lies outside the range both traces cover. Often a unit mistake | Check µm against nm and pick a common window |
| `insufficient_overlap` | Withheld | Fewer than three samples of a trace fall in the shared window | Export a wider common range |

The `*` prefix names the trace, `simulation` or `measurement`.

## Why the rule is strict

A 0.2% ripple is enough to withhold the shift. The client then rejects a trace you might still consider usable, but it never reports a shift whose bracket argument does not hold. If your data is routinely noisy, fit a model to each dip with a method you can defend, and compare the fitted centres separately.

Intensity alone cannot separate propagation loss from coupling in an all-pass ring. A shift in the dip also cannot identify its physical cause. Temperature, calibration, width, thickness and index can all move it.

Previous: [Compare spectra](01-signed-shift.md) · Next: [S-parameters to power](03-s-parameters.md)
