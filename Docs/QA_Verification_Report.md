# Independent QA Verification Report & Tolerance/Test Plan
**Project:** 5.80 GHz Space-Time-Modulated Leaky-Wave Antenna (STM-LWA) — Non-Reciprocal Architecture  
**Revision Under Review:** Rev 4  
**Role:** `qa-verification-lead`  
**Overall QA Verdict:** **PENDING INDEPENDENT ARTIFACT AUDIT** *(No file-level raw solver logs/Touchstone files were supplied to this read-only QA session; metrics below reflect claimed Rev 4 targets pending raw-file verification and independent Red Team sign-off.)*

---

## 1. Rev 4 Simulation Gate Verification Matrix

| Gate ID | Verification Requirement | Claimed Rev 4 Value | Acceptance Criterion | QA Status | Required Raw Evidence to Close |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **G1** | Zero PEC / Realistic Conductors | ZERO PEC (finite-$\sigma$ copper + surface roughness) | No PEC boundaries on radiating/feed/choke metal | **PENDING** | EM solver material table & boundary log |
| **G2** | Passive Network Passivity | $\sigma_{\max} \le 0.9999$ | Singular values $\sigma_{\max}(S(f)) < 1.0000$ across full band (unmodulated) | **PENDING** | Unmodulated `.s10p` / passivity check log |
| **G3** | Unmodulated Reciprocity | $|S_{21} - S_{12}| = 0.000000\text{ dB}$ | $\le 0.01\text{ dB}$ numerical floor with pump OFF | **PENDING** | Unmodulated `.s10p` reciprocity diff log |
| **G4** | Active Return Loss ($f_0 = 6.10\text{ GHz}$) | $|S_{11}| = -17.24\text{ dB}$ | $\le -10\text{ dB}$ (target $\le -15\text{ dB}$) under nominal 4-phase pump | **PENDING** | Harmonic-balance / time-domain $S_{11}(f_0)$ log |
| **G5** | 4-Phase Quadrature Pump Network | $0^\circ, 90^\circ, 180^\circ, 270^\circ$ ($90^\circ$ progressive) | Phase error $\le \pm 5^\circ$, amplitude imbalance $\le \pm 0.5\text{ dB}$ at $f_m$ | **PENDING** | Pump driver transient/HB waveform & phase table |
| **G6** | Realistic RF Chokes | Real $12\text{ nH}$ chokes (finite $Q$, SRF modeled) | $|Z_{\text{choke}}(5.8\text{ GHz})| \ge 350\ \Omega$, SRF $> 7.0\text{ GHz}$, zero ideal $L=\infty$ | **PENDING** | Choke S-parameter / SPICE model & part number |

---

## 2. Fabrication & Component Tolerance Plan

| Parameter | Nominal | Worst-Case Tolerance | Sensitivity / Failure Mode | Mitigation |
| :--- | :--- | :--- | :--- | :--- |
| Substrate $\varepsilon_r$ / thickness $h$ | Rogers RO4350B ($0.508\text{ mm}$) | $\pm 2\%$ $\varepsilon_r$, $\pm 5\%$ $h$ | Center frequency shift $\Delta f_0 \approx \mp 60\text{ MHz}$, beam squint | DC varactor bias trim ($V_{\text{bias}}$) |
| Etch width / gap tolerance | Design nominal | $\pm 15\text{–}25\ \mu\text{m}$ | $Z_0$ mismatch, $|S_{11}|$ degradation | Coupon TDR check on panel |
| Varactor $C_j(V)$ & $R_s$ | MACOM MAVR-000120-14110P | $\pm 10\%$ $C_j$, $+25\%$ $R_s$ | Reduced modulation depth $\Delta C/C_0$, higher IL | Bin/match varactors per board |
| $12\text{ nH}$ RF Choke tolerance | $12\text{ nH}$ | $\pm 5\%$ $L$, parasitic pad $C_p$ | SRF drop toward $5.8\text{ GHz}$ causing RF leakage to bias | Measure 2-port fixture before assembly |
| Pump quadrature phase error | $90^\circ$ steps | $\pm 5^\circ$ | Image sideband leakage, reduced isolation | Digital/PLL phase trim on 4-channel generator |

---

## 3. Anechoic Chamber & VNA Hardware Bring-Up Test Plan

### 3.1 Bench Pre-Checks (Pre-Chamber)
1. **DC & Thermal Bring-Up (THS3491 Pump Drivers):** Power rails current-limited; verify $0^\circ/90^\circ/180^\circ/270^\circ$ phases; continuous $\ge 30\text{ min}$ thermal soak ($T_J \le 110^\circ\text{C}$).
2. **Unmodulated 2-Port VNA Baseline (SOLT, $4.5\text{–}7.0\text{ GHz}$):** Pump OFF, verify $|S_{21} - S_{12}| \le 0.05\text{ dB}$.

### 3.2 Active Non-Reciprocal VNA + Spectrum Analyzer Characterization
1. **2-Port VNA + Spectrum Analyzer Sideband Audit ($f_0 \pm n f_m$):** Narrow IFBW $\le 1\text{ kHz}$ on VNA + Spectrum Analyzer spanning $f_0 \pm 5 f_m$.
2. **Live Phase-Reversal Test ($+90^\circ \to -90^\circ$):** Non-reciprocal isolation inverts sign within $\pm 0.5\text{ dB}$.
3. **Power Handling / $P_{1\text{dB}}$ Sweep:** Sweep $-20\text{ dBm}$ to $+15\text{ dBm}$ in $1\text{ dB}$ steps.

### 3.3 Anechoic Chamber Far-Field Radiation Pattern Test
- Calibrated standard-gain horn ($5.80\text{ GHz}$), $R \ge 2D^2/\lambda_0$, co-pol/cross-pol TX & RX patterns for Pump OFF, $+90^\circ$, and $-90^\circ$.

---

## 4. Technology Readiness Level (TRL) Classification & Sign-Off Gates
- **Current Status:** **TRL 3–4** (full-wave CST + ADS HB proof-of-concept).
- **TRL 5 Sign-Off Conditions:** Fabricated Rev 4 PCB, VNA & Spectrum Analyzer pass, THS3491 thermal sign-off ($T_J \le 110^\circ\text{C}$), and Anechoic Chamber TX/RX non-reciprocal pattern verification.
