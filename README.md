# Scale-Relativistic Compute & System Integration Parameter Framework

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
https://doi.org/10.5281/zenodo.25109326

Quantitative framework, REVTeX 4-2 technical note, numerical verification suite, and interactive open calculator modeling causal integration limits, exponential coherence decay, and cross-scale subjective time dilation across bounded physical architectures.

## Core Formalism

1. **System Integration Parameter ($\eta$):**
   $$\eta = \frac{R}{c \cdot \Delta t_{\text{clock}}}$$
   where $R$ is the characteristic physical radius (m), $c = 2.99792458 \times 10^8\text{ m/s}$ is the speed of light, and $\Delta t_{\text{clock}}$ is the local state-update interval (s).

2. **Integrated Information Decay ($\Phi(\eta)$):**
   $$\Phi(\eta) = \Phi_0 e^{-\lambda \eta}$$
   quantifying the exponential loss of synchronous global state integration across causal horizons ($\eta > 1$).

3. **Constant-Compute Subjective Time Dilation:**
   Holding computational work per cognitive cycle constant relative to a biological baseline ($\Delta t_{\text{bio}} = 4.0 \times 10^{-9}\text{ s}$), the subjective clock dilation factor scales as:
   $$\gamma_{\text{sub}} = \frac{\Delta t_{\text{bio}}}{\Delta t_{\text{clock}}}$$

## Empirical Regime Benchmarks ($\lambda = 1.0$)

| Architecture Scale | Radius $R$ (m) | Clock Interval $\Delta t_{\text{clock}}$ (s) | $\eta$ | $\Phi(\eta)/\Phi_0$ | Coherence Regime |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Throttled Legacy Node** | $1.0 \times 10^{4}$ | $1.0$ | $3.34 \times 10^{-5}$ | $1.0000$ | Deep Sub-Horizon ($\eta \ll 1$) |
| **Biological Brain** | $9.0 \times 10^{-2}$ | $4.0 \times 10^{-9}$ | $0.0751$ | $0.9277$ | Sub-Horizon ($\eta < 1$) |
| **Local Silicon (SoC)** | $1.5 \times 10^{-2}$ | $2.0 \times 10^{-10}$ | $0.2502$ | $0.7787$ | Sub-Horizon ($\eta < 1$) |
| **Distributed Cloud** | $1.5 \times 10^{7}$ | $1.0 \times 10^{-3}$ | $50.0346$ | $1.86 \times 10^{-22}$ | Super-Horizon ($\eta \gg 1$) |
| **Planetary / Orbital** | $1.5 \times 10^{11}$ | $1.0$ | $500.3461$ | $5.04 \times 10^{-218}$ | Fragmented ($\eta \gg 1$) |

## Quickstart & Verification

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run unit tests and generate benchmark tables/plots
pytest -v
python scripts/verify_scale_regimes.py
```

* `docs/scale_compute_note.tex`: Concise REVTeX 4-2 technical summary with XMP provenance metadata.
* `interactive/scale_compute_calculator.html`: Standalone HTML5/KaTeX interactive open calculator.
