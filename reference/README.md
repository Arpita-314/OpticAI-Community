# Planar reference cases: check your solver setup first

When a simulation disagrees with a paper, an analytic formula or another solver,
it is hard to tell whether the setup or the physics is wrong. These 14 cases
have exact answers. Run one through the **same** setup you use for your device
(sources, monitors, boundaries, normalization, materials, resolution). If it
matches, the setup is sound. If it does not, fix the setup before trusting the
device result.

Every value was computed by two independent solvers that agree within 1e-9.
The cases cover planar films and substrates only. They check your setup, not
your device.

## Quick start

```bash
python -m pip install opticai-client        # 0.1.0rc3 or later
python -m opticai_client --reference cases/R02.csv my_result.csv
```

`my_result.csv` needs a header of `wavelength_nm` (or `wavelength_um`)
followed by any of `reflectance`, `transmittance` and `absorption`, sampled at
the case's 101 wavelengths (1200–1700 nm in 5 nm steps). Values are power
fractions. The comparator never interpolates. It reports the largest error per
quantity and where it occurs, and flags impossible values (below 0, above 1, or
R + T > 1). Exit code 0 means within tolerance (default 0.01), 1 means review
and 2 means invalid input. Use `--tolerance` to set your own.

```python
from opticai_client import compare_reference
report = compare_reference("cases/R02.csv", "my_result.csv", tolerance=0.01)
print(report["status"], report["quantities"])
```

## Cases

| Case | Structure | What it checks |
| --- | --- | --- |
| R01 | bare glass (n 1.5), normal | normalization and monitor placement (R = 0.04) |
| R02–R04 | 500 nm Si slab in air; normal, 0.5 rad s, 0.5 rad p | Fabry–Perot phase and resolution; angled sources |
| R05 | quarter-wave SiO2 on Si, normal | anti-reflection minimum near 1550 nm |
| R06–R07 | TiO2/SiO2/TiO2 on glass, 0.3 rad s and p | multilayer interference |
| R08–R09 | 200 nm n 2.0 film on glass, 1.0 rad s and p | steep incidence and Bloch-periodic setup |
| R10–R11 | conductive substrate, 0.5 rad s and p | absorbing exit medium |
| R12 | 50 nm absorbing film on glass, 0.5 rad s | loss model inside a thin film |
| R13 | strongly conductive substrate, 0.5 rad p | loss-sign errors (they give R > 1 or T < 0) |
| R14 | 500 nm weakly lossy slab, normal | small, nonzero absorption |

Full parameters, including thicknesses, angles and media, are in
`manifest.json`.

## Conventions

- Ambient is vacuum (n = 1) above the stack. Light is incident from the ambient.
- Time dependence is exp(−iωt). Each medium is a real relative permittivity
  `eps_inf` plus a constant conductivity `sigma` (S/m):
  ε(ω) = eps_inf + i·sigma/(ω·ε0). Positive imaginary part means loss. This is a
  material model FDTD codes represent exactly over the whole band. A constant
  n + ik over a band is not.
- T is the power entering the substrate (a half-space) at the interface, and
  A = 1 − R − T. In a finite cell, place the T monitor just inside the
  substrate, or compare R only.
- Angles are measured from the normal in the ambient. s is TE and p is TM.

## Map the materials, then check them

Map each medium into your solver. Before running, print the solver's
permittivity at 1200, 1450 and 1700 nm and compare it with
`check_eps_re_im_at_nm` in the manifest. It should agree to about 1e-6
relative. This step catches unit and sign mistakes before they cost a run.

- **Meep** (a = 1 µm): `mp.Medium(epsilon=eps_inf, D_conductivity=meep_D_conductivity_a_1um)`.
  Meep's conductivity multiplies the whole permittivity, ε∞(1 + iσ_D/ω), so the
  manifest gives σ_D = sigma·a/(c·ε0·eps_inf) already converted. Check it with
  `medium.epsilon(f)` at f = 1000/λ_nm.
- **Tidy3D and others:** convert `sigma` to your tool's conductivity units and
  definition, then check it with your tool's permittivity function, for example
  `medium.eps_model(freq)`. Trust the check values over any unit assumption.

Sample your monitors at exactly the case wavelengths: f = 1000/λ_nm in Meep
units with a = 1 µm, or the matching frequencies in Hz. Most tools accept an
explicit list of monitor frequencies; if yours only offers uniform frequency
spacing, tell us in an issue.

## Tell us where it broke

If a case disagrees and you cannot find a setup error, or the format does not
fit your tool, please
[open an issue](https://github.com/Arpita-314/OpticAI-Community/issues/new/choose)
with the case ID, your solver and version, and the comparator output. Leave out
private structures or data. Results that do not match are the most useful
feedback.
