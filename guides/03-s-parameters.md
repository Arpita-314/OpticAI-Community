# S-parameters to power

**Task:** Turn complex S-parameters from a circuit simulator into a power trace the client can compare, and avoid the port-mapping mistake that gives a believable wrong answer.

`from_sparameters(wavelength_nm, scattering, output_port=..., input_port=...)` takes a dictionary keyed by `(output_port, input_port)`. Each value is a list of complex amplitudes normalised so that |S|² is a power fraction. It returns `(wavelength, |S|²)` samples.

## A worked example with invented data

```python
import cmath
import math
from opticai_client import compare_traces, from_sparameters

wavelength_nm = [round(1549 + k * 0.01, 2) for k in range(201)]

def all_pass(w, center, r=0.97, a=0.98, fsr_nm=20.0):
    """Invented all-pass ring amplitude at the through port (power-normalized)."""
    z = a * cmath.exp(2j * math.pi * (w - center) / fsr_nm)
    return (r - z) / (1 - r * z)

simulation = [(w, abs(all_pass(w, 1550.00)) ** 2) for w in wavelength_nm]

# A deliberately asymmetric, invented two-port table. Real passive devices are
# usually reciprocal, which hides a transposed mapping instead of exposing it.
scattering = {
    ("o2", "o1"): [all_pass(w, 1550.22) for w in wavelength_nm],
    ("o1", "o2"): [all_pass(w, 1550.60) for w in wavelength_nm],
}

right = from_sparameters(wavelength_nm, scattering, output_port="o2", input_port="o1")
wrong = from_sparameters(wavelength_nm, scattering, output_port="o1", input_port="o2")
for label, measurement in [("S[o2,o1]", right), ("S[o1,o2] transposed", wrong)]:
    r = compare_traces(simulation, measurement)
    print(f"{label}: {r['status']}, {r['shift_nm']:+.2f} nm")

i = min(range(len(right)), key=lambda k: right[k][1])
amplitude = abs(scattering[("o2", "o1")][i])
print(f"at the minimum |S| = {amplitude:.3f}, |S|^2 = {amplitude ** 2:.4f}")
print(f"depth as power dB {10 * math.log10(amplitude ** 2):.1f}, "
      f"10*log10|S| mistake {10 * math.log10(amplitude):.1f}")
```

```text
S[o2,o1]: resolved, +0.22 nm
S[o1,o2] transposed: resolved, +0.60 nm
at the minimum |S| = 0.202, |S|^2 = 0.0410
depth as power dB -13.9, 10*log10|S| mistake -6.9
```

## What this shows

**A transposed port mapping can look valid.** Both lines are `resolved`. The client trusts the port names you give it and cannot know which key is right. Check your simulator's index convention, whether the first index is the output or the input. Then test it with an asymmetric example like this one. A reciprocal model returns the same values either way, so it cannot reveal the mistake.

**Squaring matters for depth, not for the shift.** |S| and |S|² have their minimum at the same sample, so the shift does not change. Depth, extinction ratio and any dB conversion do. Power in dB is 10·log₁₀|S|², which equals 20·log₁₀|S|. Writing 10·log₁₀|S| into a `transmission_db` column halves the apparent depth, from −13.9 dB to −6.9 dB here.

**Use named ports.** `from_sparameters` requires explicit `output_port` and `input_port` strings and raises `Missing output/input port pair` when the key is absent. It does not guess.

The amplitudes must already be power-normalised. The client does not renormalise them.

Previous: [Interpret a review result](02-review.md) · [All guides](README.md)
