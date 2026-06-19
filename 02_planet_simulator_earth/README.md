# Experiment 02 — PLASIM Planet Simulator (Earth)

## Overview
A 10-year fully-coupled atmospheric GCM simulation of present-day Earth 
climate using PLASIM v17 (Planet Simulator), T21 spectral resolution.

## Model Configuration
| Parameter | Value |
|---|---|
| Model | Planet Simulator — Earth |
| Resolution | T21 (64 × 32 grid) |
| Vertical levels | 10 |
| Simulation length | 10 model years |
| CO2 | 360 ppm |
| Solar constant | 1367.0 W/m² |

## Key Results
- Surface Temperature: 270.7–306.5 K, realistic equator-to-pole gradient
- Land/Sea Mask correctly resolves continents at T21
- Surface Albedo: 0.07 (ocean) to 0.745 (ice/snow)
- Sea ice, forest cover, soil moisture, and vegetation all captured

## Tools Used
PLASIM v17, Python 3, NumPy, Matplotlib, custom SRA parser (`analysis.py`).

## Reproducing
1. `./most.x` → Planet Simulator → Earth
2. T21, 10 levels, 10 years, Write Output enabled
3. `python3 analysis.py plasim`
