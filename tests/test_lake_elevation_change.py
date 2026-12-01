import numpy as np

from examples.lake_elevation_change import campaign_median


def test_empty_directory_returns_empty(tmp_path):
    assert campaign_median(tmp_path) == {}


def test_bootstrap_interval_brackets_median():
    values = np.array([1.0, 2.0, 3.0, 4.0, 100.0])
    rng = np.random.default_rng(7)
    boot = [np.median(rng.choice(values, values.size)) for _ in range(200)]
    assert np.percentile(boot, 2.5) <= np.median(values) <= np.percentile(boot, 97.5)
