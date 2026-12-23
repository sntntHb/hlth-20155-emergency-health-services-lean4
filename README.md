# HLTH-20155: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20155: Specialty Grand Challenge in Emergency Health Services

[![Verify Lean 4](https://github.com/sntntHb/hlth-20155-emergency-health-services-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20155-emergency-health-services-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25521662.svg)](https://doi.org/10.5281/zenodo.25521662)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20155** (Theodore C. Chan, *"Specialty grand challenge: emergency health services"*, *Frontiers in Disaster and Emergency Medicine*, 2023, `doi:10.3389/femer.2023.1310474`).

## Verification
```bash
lean -o EmergencyHealthServicesResolution.olean EmergencyHealthServicesResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25521662`](https://doi.org/10.5281/zenodo.25521662)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25521661`](https://doi.org/10.5281/zenodo.25521661)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
