# R-UP v0.1
This is a partial development branch, not a deployed or validated physics engine.

attenuation.py computes narrow-beam derived quantities from a supplied MAC and density. It does not calculate cross sections or simulate photon transport. RPE here is 100*(1-exp(-mu*x)), i.e. removal from the uncollided beam, not absorbed dose or broad-beam shielding efficiency.

Run unit tests from this directory: python -m unittest test_attenuation.py

## Remaining work
- Build and run Geant4 with a pinned version and electromagnetic physics data.
- Validate elemental cross sections against reference data, including absorption edges and energy limits; do not interpolate across discontinuities.
- Implement material composition, transport API, visualization and CSV export.
- Provision a compute host and deploy; configure managed authentication.
- Perform reference comparisons and browser end-to-end tests before release.

Geant4 model validity depends on energy and process. The requested range is 0.001 to 100000 MeV; verify model coverage rather than assuming XCOM equivalence. Monte Carlo transport and narrow-beam attenuation are distinct.
