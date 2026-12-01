"""Per-campaign median ATL06 elevation for a lake polygon (example)."""
from __future__ import annotations

import glob
from pathlib import Path
from typing import Iterable

import numpy as np


def _atl06_files(root: str | Path) -> Iterable[Path]:
    return sorted(Path(root).glob("**/*ATL06*.h5"), key=lambda p: p.name)


def campaign_median(root: str | Path, quality: int = 0, snr_min: float = 0.0,
                    resamples: int = 2000) -> dict:
    import h5py  # imported lazily so the module imports without the dependency

    result = {}
    for path in _atl06_files(root):
        campaign = path.name.split("_")[1][:4]
        with h5py.File(path, "r") as fh:
            for beam in [k for k in fh if k.startswith("gt")]:
                h = fh[beam]["land_ice_segments"]["heights"]
                elev = h["h_li"][:]
                q = h["atl06_quality_summary"][:]
                snr = h["snr"][:]
                mask = (q == quality) & (snr >= snr_min) & np.isfinite(elev)
                if not mask.any():
                    continue
                result.setdefault(campaign, []).append(elev[mask])

    out = {}
    rng = np.random.default_rng(7)
    for campaign, arrays in result.items():
        values = np.concatenate(arrays)
        med = float(np.median(values))
        boot = [np.median(rng.choice(values, values.size)) for _ in range(resamples)]
        out[campaign] = {
            "median_m": round(med, 2),
            "ci95_m": [round(float(np.percentile(boot, 2.5)), 2),
                        round(float(np.percentile(boot, 97.5)), 2)],
            "n": int(values.size),
        }
    return out
