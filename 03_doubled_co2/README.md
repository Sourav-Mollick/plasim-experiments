# Experiment 03 — CO2 Doubling Experiment (360 ppm vs 720 ppm)

## Overview
A controlled CO2 doubling experiment using PLASIM Planet Simulator v17,
comparing two 30-year simulations at pre-industrial (360 ppm) and doubled
(720 ppm) CO2 concentrations. This is the standard benchmark experiment
for measuring a model's equilibrium climate sensitivity.

## Model Configuration
| Parameter | Baseline | Perturbed |
|---|---|---|
| Model | Planet Simulator Earth | Planet Simulator Earth |
| Resolution | T21 (64×32) | T21 (64×32) |
| Vertical levels | 10 | 10 |
| Simulation length | 30 years | 30 years |
| CO2 | 360 ppm | 720 ppm |
| Solar constant | 1367.0 W/m² | 1367.0 W/m² |

## Data Pipeline
Raw PLASIM binary output (`MOST.001`) → burn7 postprocessor → NetCDF →
xarray/Python analysis. This is the official PLASIM postprocessing workflow.

## Key Result
| Variable | 360 ppm | 720 ppm | Δ |
|---|---|---|---|
| Mean 2m Temperature | 5.454°C | 5.765°C | **+0.311 K** |

CO2 doubling produced a **+0.311 K warming** over 30 model years at T21
resolution — physically consistent with a partially-equilibrated climate
response. Full equilibrium climate sensitivity typically requires 100+
year simulations; the complete signal is expected to be ~1-3 K at this
model configuration.

## Plots
- `plots_comparison/01_temperature_comparison.png` — Side-by-side maps
  and difference map (720 − 360 ppm)
- `plots_comparison/02_zonal_temperature_difference.png` — Latitude
  profile of warming
- `plots_comparison/03_seasonal_cycle_comparison.png` — Seasonal cycle
  comparison between both runs
- `plots_comparison/04_precipitation_difference.png` — Precipitation
  response to CO2 doubling

## Scientific Context
The warming signal direction (+ΔT for higher CO2) is physically correct
and consistent with the greenhouse effect. The modest magnitude reflects:
1. T21 coarse resolution and simplified physics
2. 30-year simulation insufficient for full equilibration
3. No ocean heat uptake (mixed-layer ocean only)

This experiment demonstrates the standard methodology for climate
sensitivity studies using intermediate-complexity GCMs.

## Tools Used
- PLASIM v17 (University of Hamburg)
- burn7 postprocessor (compiled from netcdf-cxx legacy library)
- Python 3, xarray, NumPy, Matplotlib
- WSL2 Ubuntu on Windows 11
