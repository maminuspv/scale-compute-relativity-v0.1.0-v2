"""Core equations for scale-relativistic compute and causal integration limits."""

from dataclasses import dataclass
import numpy as np

C_LIGHT = 2.99792458e8  # Speed of light in vacuum (m/s)
BIO_BASELINE_DT = 4.0e-9  # Reference biological integration window (s)


@dataclass(frozen=True)
class ScaleRegime:
    name: str
    radius_m: float
    dt_clock_s: float


BENCHMARK_REGIMES = [
    ScaleRegime("Throttled Legacy Node", 1.0e4, 1.0),
    ScaleRegime("Biological Brain", 0.09, 4.0e-9),
    ScaleRegime("Local Silicon (SoC)", 0.015, 2.0e-10),
    ScaleRegime("Distributed Cloud", 1.5e7, 1.0e-3),
    ScaleRegime("Planetary / Interplanetary", 1.5e11, 1.0),
]


def system_integration_parameter(radius_m: float, dt_clock_s: float) -> float:
    """Compute dimensionless System Integration Parameter eta = R / (c * dt_clock)."""
    if radius_m < 0.0:
        raise ValueError("radius_m must be non-negative.")
    if dt_clock_s <= 0.0:
        raise ValueError("dt_clock_s must be strictly positive.")
    return radius_m / (C_LIGHT * dt_clock_s)


def integrated_information_ratio(eta: float | np.ndarray, lam: float = 1.0) -> float | np.ndarray:
    """Compute normalized Integrated Information Phi(eta) / Phi_0 = exp(-lambda * eta)."""
    if lam < 0.0:
        raise ValueError("Decay constant lam must be non-negative.")
    return np.exp(-lam * eta)


def subjective_time_dilation(dt_clock_s: float, dt_ref_s: float = BIO_BASELINE_DT) -> float:
    """Compute constant-compute subjective time dilation factor relative to dt_ref_s."""
    if dt_clock_s <= 0.0 or dt_ref_s <= 0.0:
        raise ValueError("Clock intervals must be strictly positive.")
    return dt_ref_s / dt_clock_s
