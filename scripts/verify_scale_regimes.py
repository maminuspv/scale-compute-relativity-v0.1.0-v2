"""Reproducible verification script and figure generator for scale-compute regimes."""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.scale_integration import (
    BENCHMARK_REGIMES,
    system_integration_parameter,
    integrated_information_ratio,
    subjective_time_dilation,
)


def main() -> None:
    lam = 1.0
    palette = ["#6baed6", "#2b8cbe", "#31a354", "#e6550d", "#756bb1"]
    markers = ["P", "o", "s", "^", "D"]

    print(f"{'System Scale':<28} | {'R (m)':<10} | {'dt_clock (s)':<12} | {'eta':<10} | {'Phi/Phi_0':<12} | {'gamma_sub'}")
    print("-" * 98)

    etas = []
    phis = []
    names = []

    for reg in BENCHMARK_REGIMES:
        eta_val = system_integration_parameter(reg.radius_m, reg.dt_clock_s)
        phi_val = integrated_information_ratio(eta_val, lam=lam)
        gamma_val = subjective_time_dilation(reg.dt_clock_s)
        etas.append(eta_val)
        phis.append(phi_val)
        names.append(reg.name)
        print(
            f"{reg.name:<28} | {reg.radius_m:<10.3e} | {reg.dt_clock_s:<12.3e} | "
            f"{eta_val:<10.4e} | {phi_val:<12.4e} | {gamma_val:.3e}"
        )

    eta_grid = np.logspace(-5, 3, 700)
    phi_grid_lam1 = integrated_information_ratio(eta_grid, lam=1.0)
    phi_grid_lam05 = integrated_information_ratio(eta_grid, lam=0.5)
    phi_grid_lam2 = integrated_information_ratio(eta_grid, lam=2.0)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.4), dpi=150)

    bars = ax1.bar(names, etas, color=palette, edgecolor="black", linewidth=0.8, width=0.55)
    ax1.axhline(1.0, color="crimson", linestyle="--", linewidth=1.2, label=r"Coherence Horizon ($\eta = 1$)")
    ax1.set_yscale("log")
    ax1.set_ylim(1e-5, 2e3)
    ax1.set_ylabel(r"System Integration Parameter $\eta = R / (c \cdot \Delta t_{\mathrm{clock}})$")
    ax1.set_title("Causal Latency Regime Across Hardware Scales")
    ax1.tick_params(axis="x", rotation=22)
    ax1.grid(True, which="both", linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left")

    for bar, eta_val in zip(bars, etas):
        ax1.text(
            bar.get_x() + bar.get_width() / 2.0,
            eta_val * 1.35,
            f"{eta_val:.3g}",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
        )

    ax2.plot(eta_grid, phi_grid_lam05, linestyle="-.", color="gray", alpha=0.8, label=r"$\lambda = 0.5$")
    ax2.plot(eta_grid, phi_grid_lam1, linestyle="-", color="black", linewidth=2.0, label=r"$\lambda = 1.0$ (baseline)")
    ax2.plot(eta_grid, phi_grid_lam2, linestyle=":", color="gray", alpha=0.8, label=r"$\lambda = 2.0$")
    ax2.axvline(1.0, color="crimson", linestyle="--", linewidth=1.2, label=r"$\eta = 1$ Cutoff")

    for name, eta_val, phi_val, color, marker in zip(names, etas, phis, palette, markers):
        ax2.scatter(
            eta_val,
            phi_val,
            color=color,
            marker=marker,
            s=80,
            zorder=5,
            edgecolors="black",
            label=f"{name} ($\eta={eta_val:.3g}$)",
        )

    ax2.set_xscale("log")
    ax2.set_xlim(1e-5, 1e3)
    ax2.set_ylim(-0.04, 1.08)
    ax2.set_xlabel(r"System Integration Parameter $\eta$ (log scale)")
    ax2.set_ylabel(r"Normalized Integrated Information $\Phi(\eta) / \Phi_0$")
    ax2.set_title(r"Coherence Decay $\Phi(\eta) = \Phi_0 e^{-\lambda \eta}$")
    ax2.grid(True, which="both", linestyle=":", alpha=0.5)
    ax2.legend(loc="lower left", fontsize=7.8)

    os.makedirs("figures", exist_ok=True)
    out_path = os.path.join("figures", "eta_phi_scale_decay.png")
    plt.tight_layout()
    plt.savefig(out_path, dpi=300)
    print(f"\nSaved verified figure to {out_path}")


if __name__ == "__main__":
    main()
