# HLTH-20155: Pure Lean 4 Formal Resolution of HLTH-20155: Specialty Grand Challenge in Emergency Health Services

[![Verify Lean 4](https://github.com/sntntHb/hlth-20155-emergency-health-services-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20155-emergency-health-services-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25521662.svg)](https://doi.org/10.5281/zenodo.25521662)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20155** (Theodore C. Chan, *"Specialty grand challenge: emergency health services"*, *Frontiers in Disaster and Emergency Medicine*, 2023, `doi:10.3389/femer.2023.1310474`).

## Verification
```bash
lean -o EmergencyHealthServicesResolution.olean EmergencyHealthServicesResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25521662`](https://doi.org/10.5281/zenodo.25521662)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25521661`](https://doi.org/10.5281/zenodo.25521661)
