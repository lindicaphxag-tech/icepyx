# Tracking elevation change on a shrinking lake with ATL06

This example queries ATL06 granules for a lake polygon across two campaigns,
filters by quality flags, and reports per-campaign median elevation with a
bootstrap interval.

```python
import icepyx as ipx
from lake_example import campaign_median

region = ipx.Query("ATL06", [-1.5, 36.0, -0.5, 37.0],
                   ["2020-01-01", "2020-12-31"])
region.order_vars()
region.download_granules("./granules")

print(campaign_median("./granules", quality=0))
```

## What the example shows

| step | call | note |
| :--- | :--- | :--- |
| query | `ipx.Query("ATL06", bbox, dates)` | region and campaign filters |
| quality | `atl06_quality_summary == 0` | plus signal-to-noise threshold |
| aggregate | median per campaign | bootstrap 2000 resamples |
| output | CSV + one figure | no data is committed |

The test runs on a tiny cached fixture so CI needs no download.
