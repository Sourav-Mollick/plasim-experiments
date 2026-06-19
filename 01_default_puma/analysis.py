import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import glob, os

def read_sra_text(filename):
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
                code = header[3]
                nlon = header[4]
                nlat = header[5]
                i += 1
                values = []
                while i < len(lines) and len(values) < nlon * nlat:
                    values.extend([float(x) for x in lines[i].strip().split()])
                    i += 1
                arr = np.array(values[:nlon*nlat]).reshape(nlat, nlon)
                records.append({'code': code, 'data': arr,
                                'nlon': nlon, 'nlat': nlat,
                                'header': header})
                continue
            except (ValueError, IndexError):
                pass
        i += 1
    return records

# Variable names and colormaps
var_info = {
    103: ('Atmospheric Variable', 'RdBu_r'),
}

file_descriptions = {
    '0121': ('Temperature at pressure levels (K)', 'temperature'),
    '0122': ('Wind components (m/s)',               'wind'),
    '0123': ('Zero fields',                         'zero'),
    '0129': ('Geopotential / surface field',        'geo'),
    '0134': ('Surface Pressure (hPa)',              'pressure'),
}

os.makedirs('/home/mollick/PLASIM/plots', exist_ok=True)

sra_files = sorted(glob.glob('/home/mollick/PLASIM/puma/run/*.sra'))

for f in sra_files:
    fname = os.path.basename(f)
    fkey = fname.split('_')[-1].replace('.sra','')
    desc, tag = file_descriptions.get(fkey, ('Unknown', fkey))
    
    records = read_sra_text(f)
    non_zero = [(i,r) for i,r in enumerate(records)
                if not (r['data'].max()==0 and r['data'].min()==0)]
    
    if not non_zero:
        print(f"Skipping {fname} (all zeros)")
        continue

    print(f"\nPlotting {fname} — {desc} ({len(non_zero)} non-zero records)")

    nrows = min(len(non_zero), 4)
    fig, axes = plt.subplots(nrows, 1, figsize=(12, 4*nrows))
    if nrows == 1:
        axes = [axes]

    lats = np.linspace(-87.5, 87.5, 32)
    lons = np.linspace(0, 357.5, 64)

    for ax, (idx, r) in zip(axes, non_zero[:nrows]):
        vmax = max(abs(r['data'].min()), abs(r['data'].max()))
        cmap = 'RdBu_r' if r['data'].min() < 0 else 'hot_r'
        vmin = -vmax if r['data'].min() < 0 else r['data'].min()

        im = ax.contourf(lons, lats, r['data'], levels=20,
                         cmap=cmap, vmin=vmin, vmax=vmax)
        plt.colorbar(im, ax=ax)
        ax.set_title(f'{desc} — Record {idx+1}  '
                     f'(min={r["data"].min():.1f}, max={r["data"].max():.1f})')
        ax.set_xlabel('Longitude')
        ax.set_ylabel('Latitude')

    fig.suptitle(f'PUMA T21 Simulation — {fname}', fontsize=14, fontweight='bold')
    plt.tight_layout()
    outfile = f'/home/mollick/PLASIM/plots/{tag}.png'
    plt.savefig(outfile, dpi=150)
    plt.close()
    print(f"  Saved: {outfile}")

print("\nAll plots saved to ~/PLASIM/plots/")
print("Copy to Windows with: cp -r ~/PLASIM/plots /mnt/c/Users/soura/Desktop/PLASIM_plots")
