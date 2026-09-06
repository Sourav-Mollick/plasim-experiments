# PLASIM Climate Model Experiments

A portfolio of atmospheric and climate modeling experiments using 
PLASIM (Planet Simulator) v17 — University of Hamburg, KlimaCampus.

## Experiments
| # | Name | Model | Description |
|---|------|-------|-------------|
| 01 | Default PUMA | PUMA T21 | Baseline 10-year atmospheric dynamics simulation |
| 02 | Planet Simulator Earth | PLASIM T21 | Full coupled GCM, present-day Earth climate |

## Setup
Platform: WSL2 Ubuntu on Windows 11
Dependencies: Python 3, NumPy, Matplotlib

## Author
Sourav Mollick — BSc Environmental Science and Geography, Islamic University

## Analysis Script
The master copy of the universal SRA reader lives at `/analysis.py` (root).
Each experiment folder contains a synced copy for standalone reproducibility.
Dated snapshots are kept in `/backups/` before any significant script changes.

**Known fix applied:** Latitude array runs North→South (`87.5` to `-87.5`) 
to match PLASIM's native grid storage order — required for correct map 
orientation.

## Raw Data Archive
Large raw model output files (MOST.001, ice_output, ocean_output) are
archived on external storage, not tracked in this repository due to size.
Processed NetCDF outputs (burn7-extracted) are kept in each experiment's
`netcdf_output/` folder and are tracked in the repo.
