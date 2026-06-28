#!/usr/bin/env python3
"""
Plot PLASIM 30-year 720ppm CO2 results from NetCDF output (burn7-processed)
"""
import xarray as xr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import os

ds = xr.open_dataset('/home/mollick/plasim-experiments/03_doubled_co2/netcdf_output/output_720ppm_30yr.nc')
outdir = '/home/mollick/plasim-experiments/03_doubled_co2/plots_30yr_720ppm'
os.makedirs(outdir, exist_ok=True)

# 1. 30-year mean 2m temperature map
tas_mean = ds['tas'].mean(dim='time') - 273.15  # K to C
fig, ax = plt.subplots(figsize=(12, 5))
im = ax.contourf(ds.lon, ds.lat, tas_mean, levels=20, cmap='RdBu_r')
plt.colorbar(im, ax=ax, label='Temperature (°C)')
ax.set_title('30-Year Mean 2m Air Temperature — CO2 = 720 ppm')
ax.set_xlabel('Longitude')
ax.set_ylabel('Latitude')
plt.tight_layout()
plt.savefig(f'{outdir}/01_mean_2m_temperature.png', dpi=150)
plt.close()
print(f'Saved: 01_mean_2m_temperature.png')

# 2. Seasonal cycle (global mean by month)
tas_monthly = ds['tas'].groupby('time.month').mean(dim=['time','lat','lon']) - 273.15
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(range(1,13), tas_monthly, marker='o', linewidth=2)
ax.set_xlabel('Month')
ax.set_ylabel('Global Mean 2m Temperature (°C)')
ax.set_title('Seasonal Cycle — CO2 = 720 ppm (30-year average)')
ax.set_xticks(range(1,13))
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(f'{outdir}/02_seasonal_cycle.png', dpi=150)
plt.close()
print(f'Saved: 02_seasonal_cycle.png')

# 3. Time series of global mean temperature (year by year)
tas_yearly = ds['tas'].mean(dim=['lat','lon']).groupby('time.year').mean() - 273.15
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(tas_yearly.year, tas_yearly, marker='o', markersize=3)
ax.set_xlabel('Model Year')
ax.set_ylabel('Global Mean 2m Temperature (°C)')
ax.set_title('30-Year Temperature Evolution — CO2 = 720 ppm')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(f'{outdir}/03_yearly_evolution.png', dpi=150)
plt.close()
print(f'Saved: 03_yearly_evolution.png')

# 4. Precipitation map
pr_mean = ds['pr'].mean(dim='time') * 86400 * 1000  # m/s to mm/day
fig, ax = plt.subplots(figsize=(12, 5))
im = ax.contourf(ds.lon, ds.lat, pr_mean, levels=20, cmap='Blues')
plt.colorbar(im, ax=ax, label='Precipitation (mm/day)')
ax.set_title('30-Year Mean Precipitation — CO2 = 720 ppm')
ax.set_xlabel('Longitude')
ax.set_ylabel('Latitude')
plt.tight_layout()
plt.savefig(f'{outdir}/04_mean_precipitation.png', dpi=150)
plt.close()
print(f'Saved: 04_mean_precipitation.png')

# 5. Sea level pressure map
psl_mean = ds['psl'].mean(dim='time')
fig, ax = plt.subplots(figsize=(12, 5))
im = ax.contourf(ds.lon, ds.lat, psl_mean, levels=20, cmap='RdYlBu_r')
plt.colorbar(im, ax=ax, label='Sea Level Pressure (hPa)')
ax.set_title('30-Year Mean Sea Level Pressure — CO2 = 720 ppm')
ax.set_xlabel('Longitude')
ax.set_ylabel('Latitude')
plt.tight_layout()
plt.savefig(f'{outdir}/05_mean_sea_level_pressure.png', dpi=150)
plt.close()
print(f'Saved: 05_mean_sea_level_pressure.png')

# Summary stats
with open(f'{outdir}/summary.txt', 'w') as f:
    f.write('PLASIM 720 ppm CO2 — 30-Year Simulation Summary\n')
    f.write('='*50 + '\n\n')
    f.write(f"Global mean 2m temperature: {float(ds['tas'].mean())-273.15:.3f} C\n")
    f.write(f"Year 1 mean:  {float(ds['tas'].isel(time=slice(0,12)).mean())-273.15:.3f} C\n")
    f.write(f"Year 30 mean: {float(ds['tas'].isel(time=slice(-12,None)).mean())-273.15:.3f} C\n")
    f.write(f"Global mean precipitation: {float(ds['pr'].mean())*86400*1000:.3f} mm/day\n")
    f.write(f"Global mean sea level pressure: {float(ds['psl'].mean()):.3f} hPa\n")
print('Saved: summary.txt')
print('\nDone! All plots in:', outdir)
