#!/usr/bin/env python3
"""
PLASIM Universal Output Analyzer
Header format: [code, level, date, -1, nlon, nlat, 0, 0]
Usage:
    python3 analysis.py puma
    python3 analysis.py plasim
    python3 analysis.py /custom/path
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import glob, os, sys
from datetime import datetime

VAR = {
    129: ('Surface Geopotential',     'm2/s2',  'viridis'),
    130: ('Temperature',              'K',      'RdBu_r'),
    131: ('U-Wind',                   'm/s',    'RdBu_r'),
    132: ('V-Wind',                   'm/s',    'RdBu_r'),
    133: ('Specific Humidity',        'kg/kg',  'Blues'),
    134: ('Surface Pressure',         'Pa',     'RdYlBu_r'),
    138: ('Vorticity',                '1/s',    'RdBu_r'),
    139: ('Soil Temperature',         'K',      'hot_r'),
    142: ('Large-scale Precip',       'm/s',    'Blues'),
    143: ('Convective Precip',        'm/s',    'Blues'),
    144: ('Snowfall',                 'm/s',    'Blues'),
    146: ('Surface Sensible Heat',    'W/m2',   'RdBu_r'),
    147: ('Surface Latent Heat',      'W/m2',   'RdBu_r'),
    151: ('Mean Sea Level Pressure',  'Pa',     'RdYlBu_r'),
    152: ('Log Surface Pressure',     '-',      'RdYlBu_r'),
    155: ('Divergence',               '1/s',    'RdBu_r'),
    160: ('Runoff',                   'm/s',    'Blues'),
    162: ('Cloud Cover',              'fraction','Greys'),
    167: ('2m Temperature',           'K',      'RdBu_r'),
    168: ('2m Dewpoint',              'K',      'Blues'),
    169: ('Surface Temperature',      'K',      'RdBu_r'),
    172: ('Land/Sea Mask',            '-',      'Greens'),
    173: ('Surface Roughness',        'm',      'YlOrBr'),
    174: ('Surface Albedo',           'fraction','Greys'),
    176: ('Surface Net SW Radiation', 'W/m2',   'YlOrRd'),
    177: ('Surface Net LW Radiation', 'W/m2',   'RdBu_r'),
    178: ('TOA Net SW Radiation',     'W/m2',   'YlOrRd'),
    179: ('TOA Net LW Radiation (OLR)','W/m2',  'RdBu_r'),
    180: ('U-Stress',                 'Pa',     'RdBu_r'),
    181: ('V-Stress',                 'Pa',     'RdBu_r'),
    182: ('Evaporation',              'm/s',    'Blues'),
    199: ('Vegetation/Surface field', '-',      'Greens'),
    200: ('Surface field',            '-',      'viridis'),
    210: ('Sea Ice Cover',            'fraction','Blues'),
    212: ('Forest Cover',             'fraction','Greens'),
    228: ('Total Precipitation',      'm/s',    'Blues'),
    229: ('Glacier Mask',             '-',      'Blues'),
    232: ('Soil Moisture',            'm',      'Blues'),
}

def read_sra(filename):
    """Read PLASIM text-format SRA file.
    Header: [code, level, date, -1, nlon, nlat, 0, 0]"""
    records = []
    with open(filename, 'r') as f:
        lines = f.readlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        parts = line.split()
        if len(parts) >= 6:
            try:
                header = [int(x) for x in parts]
                code  = header[0]
                level = header[1]
                date  = header[2]
                nlon  = header[4]
                nlat  = header[5]
                if nlon <= 0 or nlat <= 0 or nlon * nlat > 100000:
                    i += 1
                    continue
                i += 1
                values = []
                while i < len(lines) and len(values) < nlon * nlat:
                    values.extend([float(x) for x in lines[i].strip().split()])
                    i += 1
                if len(values) < nlon * nlat:
                    break
                arr = np.array(values[:nlon*nlat]).reshape(nlat, nlon)
                records.append({
                    'code': code, 'level': level, 'date': date,
                    'data': arr, 'nlon': nlon, 'nlat': nlat,
                })
                continue
            except (ValueError, IndexError):
                pass
        i += 1
    return records

def plot_field(ax, data, lons, lats, title, unit, cmap):
    vmax = max(abs(data.min()), abs(data.max()))
    vmin = -vmax if data.min() < 0 else data.min()
    im = ax.contourf(lons, lats, data, levels=20,
                     cmap=cmap, vmin=vmin, vmax=vmax)
    cbar = plt.colorbar(im, ax=ax, pad=0.02)
    cbar.set_label(unit, fontsize=9)
    ax.set_title(title, fontsize=10)
    ax.set_xlabel('Longitude', fontsize=8)
    ax.set_ylabel('Latitude', fontsize=8)
    ax.grid(True, alpha=0.3)

def analyze(model_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    sra_files = sorted(glob.glob(os.path.join(model_dir, '*.sra')))
    if not sra_files:
        print(f"No .sra files found in {model_dir}")
        return

    print(f"\n{'='*60}")
    print(f"PLASIM Output Analyzer")
    print(f"Input : {model_dir}")
    print(f"Output: {output_dir}")
    print(f"Files : {len(sra_files)} SRA files found")
    print(f"{'='*60}\n")

    by_code = {}
    for f in sra_files:
        records = read_sra(f)
        for r in records:
            if r['data'].max() == 0 and r['data'].min() == 0:
                continue
            code = r['code']
            by_code.setdefault(code, []).append(r)

    if not by_code:
        print("No non-zero data found.")
        return

    print(f"Variables found: {len(by_code)}\n")
    for code, recs in sorted(by_code.items()):
        name, unit, _ = VAR.get(code, (f'Code {code}', '-', 'RdBu_r'))
        vals = np.concatenate([r['data'].flatten() for r in recs])
        print(f"  [{code:4d}] {name:30s} | {len(recs):3d} records | "
              f"range: {vals.min():.3f} to {vals.max():.3f} {unit}")

    lats = np.linspace(87.5, -87.5, 32)
    lons = np.linspace(0, 357.5, 64)

    for code, recs in sorted(by_code.items()):
        name, unit, cmap = VAR.get(code, (f'Code {code}', '-', 'RdBu_r'))
        # use the last (most recent / final state) record for a clean single plot
        r = recs[-1]

        fig, ax = plt.subplots(figsize=(11, 5))
        dmin, dmax = r['data'].min(), r['data'].max()
        title = f"{name} | min={dmin:.2f}  max={dmax:.2f} {unit}"
        plot_field(ax, r['data'], lons, lats, title, unit, cmap)
        fig.suptitle(f'PLASIM Earth — {name} (Code {code})',
                     fontsize=12, fontweight='bold')
        plt.tight_layout()

        safe_name = name.replace(' ', '_').replace('/', '_').replace('(', '').replace(')', '')
        outfile = os.path.join(output_dir, f'{code}_{safe_name}.png')
        plt.savefig(outfile, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"  Saved: {outfile}")

    summary_path = os.path.join(output_dir, 'summary.txt')
    with open(summary_path, 'w') as s:
        s.write(f"PLASIM Analysis Summary\n")
        s.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
        s.write(f"Source: {model_dir}\n\n")
        for code, recs in sorted(by_code.items()):
            name, unit, _ = VAR.get(code, (f'Code {code}', '-', '-'))
            vals = np.concatenate([r['data'].flatten() for r in recs])
            s.write(f"[{code}] {name}\n")
            s.write(f"  Records : {len(recs)}\n")
            s.write(f"  Min     : {vals.min():.4f} {unit}\n")
            s.write(f"  Max     : {vals.max():.4f} {unit}\n")
            s.write(f"  Mean    : {vals.mean():.4f} {unit}\n\n")
    print(f"\n  Summary: {summary_path}")
    print("\nDone!")

if __name__ == '__main__':
    model_map = {
        'puma':   '/home/mollick/PLASIM/puma/run',
        'plasim': '/home/mollick/PLASIM/plasim/run',
        'sam':    '/home/mollick/PLASIM/sam/run',
    }
    if len(sys.argv) < 2:
        print("Usage: python3 analysis.py [puma|plasim|sam|/custom/path]")
        sys.exit(1)
    arg = sys.argv[1]
    model_dir = model_map.get(arg, arg)
    exp_name = os.path.basename(arg)
    output_dir = f'/home/mollick/plasim-experiments/plots_{exp_name}'
    analyze(model_dir, output_dir)
