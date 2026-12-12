import numpy as np
from src.scale_integration import (
    C_LIGHT,
    BENCHMARK_REGIMES,
    system_integration_parameter,
    integrated_information_ratio,
    subjective_time_dilation,
)


def test_causal_horizon_boundary():
    """At R = c * dt_clock, eta must equal 1.0 and Phi/Phi_0 must equal 1/e."""
    dt = 1.0e-6
    r_horizon = C_LIGHT * dt
    eta = system_integration_parameter(r_horizon, dt)
    assert np.isclose(eta, 1.0, rtol=1e-12)
    assert np.isclose(integrated_information_ratio(eta, lam=1.0), np.exp(-1.0), rtol=1e-12)


def test_zero_radius_limit():
    """Point-like limit (R -> 0) yields eta = 0 and full coherence Phi/Phi_0 = 1."""
    eta = system_integration_parameter(0.0, 1.0e-9)
    assert eta == 0.0
    assert integrated_information_ratio(eta, lam=1.0) == 1.0


def test_benchmark_ordering():
    """Verify monotonic increase in eta across throttled, biological, silicon, cloud, and planetary scales."""
    etas = [system_integration_parameter(r.radius_m, r.dt_clock_s) for r in BENCHMARK_REGIMES]
    assert etas == sorted(etas)
    assert etas[0] < etas[1] < 1.0 < etas[3]


def test_subjective_time_dilation():
    """Local silicon at 0.2 ns runs 20x faster subjectively than 4.0 ns biological baseline."""
    gamma = subjective_time_dilation(2.0e-10, dt_ref_s=4.0e-9)
    assert np.isclose(gamma, 20.0, rtol=1e-12)
