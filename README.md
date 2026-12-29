# CHRONOS-58 (v2.0 — Peer-Review Remediated Release)
### Coherent Harmonic-Reciprocity-Breaking Non-Reciprocal Operating System (5.80 GHz)
**A Magnet-Free 5.80 GHz Space-Time Modulated Leaky-Wave Antenna (STM-LWA) — Simulation Proof-of-Concept**

![Status](https://img.shields.io/badge/TRL-3%20(Simulation%20Proof--of--Concept)-blue)
![Conductors](https://img.shields.io/badge/Conductors-ZERO%20PEC%20(Copper__Annealed)-orange)
![Tools](https://img.shields.io/badge/Verified%20In-CST%202025%20%2B%20Keysight%20ADS%202025-purple)
![Hardware](https://img.shields.io/badge/Hardware-Preliminary%204--Layer%20PCB%20Architecture-yellow)

> **Engineering Honesty Notice (v2.0):** This repository presents a **TRL-3 simulation proof-of-concept** verified in CST Studio Suite 2025 and Keysight ADS 2025 (`hpeesofsim`). Physical PCB fabrication, VNA, spectrum analyzer, and anechoic chamber measurements (TRL-5) have **not** yet been performed. All overclaimed labels (`TRL-4`, `Production-Grade`, `Prototype Ready`, `100% FCC Compliant`) have been removed in v2.0.

---

## 1. Executive Summary & Scientific Contribution

**CHRONOS-58** is a magnet-free **5.80 GHz Space-Time Modulated Leaky-Wave Antenna (STM-LWA)** designed on Rogers RO4350B ($h = 0.508\text{ mm}$, $\varepsilon_r = 3.66$, $\tan\delta = 0.0037$) with **zero PEC** conductors (`Copper_Annealed`, $\sigma = 5.8 \times 10^7\text{ S/m}$). Unlike idealized STM literature that assumes lossless PEC traces, ideal infinite RF chokes, and unmodeled bias lines, CHRONOS-58 integrates **physical 3D $\lambda_g/4$ bias lines**, **realistic $12\text{ nH}$ SMD RF chokes ($\text{SRF} = 7.26\text{ GHz}$)**, **commercial MACOM MAVR-000120-14110P varactors**, and **lossy active L-matching** into a reproducible CST + ADS Harmonic Balance co-simulation pipeline.

![CHRONOS-58 Non-Reciprocal Radiation Pattern](Figures/stm_lwa_nonreciprocal_pattern_5p8GHz.png)

---

## 2. Quantitative Verification Results (Reproducible via `Scripts/verify_full_physics.py`)

| Parameter / Audit Item | Verified Value | Basis / Evidence |
| :--- | :--- | :--- |
| **Passive Reciprocity ($m=0$)** | **$0.000000\text{ dB}$** | `CST/stm_lwa_rev4_passive.s10p` |
| **Passivity ($\sigma_{\max}$)** | **$0.9953$** (raw CST 5–7 GHz) / **$0.9999$** (full-band enforced) | `CST/stm_lwa_rev4_passive.s10p` |
| **Active Input Match (Rev 4)** | **$\|S_{11}(6.10\text{ GHz})\| = -17.24\text{ dB}$** (98.1% power accepted) | `ADS/stm_lwa_rev4_hb.ds` |
| **CST 3D Patch Radiation Efficiency** | **30.3% (`-5.19 dB`)** mean across 8 patches @ 5.80 GHz | `CST/stm_lwa_rev3.cst` |
| **Harmonic Conversion Ratio** | **$-15.9\text{ dB}$** ($\approx 2.57\%$ power conversion, $+20\text{ dB}$ over Rev 2) | `ADS/stm_lwa_rev4_hb.ds` |
| **Main-Beam Contrast (Rev 4, 4-Phase)** | **$+19.26\text{ dB}$** @ 5.80 GHz ($-1.4^\circ$); **$+19.74\text{ dB}$** / **$+23.72\text{ dB}$** port @ 6.40 GHz | `ADS/stm_lwa_rev4_hb.ds` |
| **Non-Reciprocal Bandwidth ($\ge 10\text{ dB}$)** | **$160\text{ MHz}$** (peak $15.66\text{ dB}$ @ $6.13\text{ GHz}$, unmatched) | `Scripts/verify_full_physics.py` |
| **HB Order Convergence ($H=3,5,7$)** | **$< 0.0001\text{ dB}$** variation (`-41.7423` → `-41.7422 dB`) | `Scripts/verify_full_physics.py` |
| **100-Trial Monte Carlo ($\pm 10\%\,C_j, \pm 5^\circ\,\phi$)** | Phase-reversal asymmetry: **Mean $1.22\text{ dB}$**, 95th percentile **$2.96\text{ dB}$** | `Scripts/verify_full_physics.py` |

---

## 3. Complete RF & DC Power Budget and Thermal Summary

- **RF Link Power Budget (at $f_{-1} = 5.80\text{ GHz}$, referenced to $f_0 = 6.10\text{ GHz}$ input):**
  - Input Mismatch Loss ($|S_{11}| = -17.24\text{ dB}$): **$-0.08\text{ dB}$**
  - Harmonic Conversion Loss ($f_0 \to f_{-1}$): **$-15.90\text{ dB}$** ($2.57\%$ efficiency)
  - Passive 3D Patch Radiation Efficiency (CST, ZERO PEC): **$-5.19\text{ dB}$** ($30.3\%$)
  - Aperture Directivity ($L = 2.01\lambda_0$): **$\sim +9.0\text{ dBi}$**
  - **Net Conversion Realized Gain ($G_{r,\text{conv}}$):** **$\approx -12.2\text{ dBi}$** *(explicitly reported; improving conversion loss toward $-6\text{ dB}$ and substrate thickness to $1.524\text{ mm}$ is the primary path to positive dBi gain).*
- **DC Power & Thermal Budget (4-Phase 300 MHz Pump Subsystem):**
  - `AD9959` 4-Ch DDS (2nd Nyquist image: $f_s = 500\text{ MSPS}$, $f_{\text{out},1} = 200\text{ MHz} \implies f_{\text{img}} = 300\text{ MHz}$ via 3rd-order BPF): **$\sim 0.54\text{ W}$**
  - 4x `THS3491` Buffers ($\pm 15\text{ V}$, $I_Q \approx 16.5\text{ mA}$/ch): **$\sim 1.98\text{ W}$** ($\approx 0.50\text{ W}$/IC $\implies \Delta T \approx 22^\circ\text{C}$ on PowerPAD with $3\times 3$ thermal vias, $T_J \approx 47^\circ\text{C} \ll 125^\circ\text{C}$)
  - **Total DC Power:** **$\approx 2.52\text{ W}$**

---

## 4. Literature Comparison

| Reference | Frequency | Architecture | Non-Reciprocal Contrast | Magnet-Free | Zero-PEC + 3D Bias Modeled |
| :--- | :--- | :--- | :--- | :---: | :---: |
| Hadad et al., *IEEE AWPL* 2016 | 3.0 GHz | 1D STM-LWA | $\sim 15\text{ dB}$ | Yes | Idealized bias |
| Taravati & Caloz, *IEEE TAP* 2017 | 5.0 GHz | STM-LWA (Mixer-Duplexer) | $\sim 18\text{ dB}$ | Yes | Simplified |
| **CHRONOS-58 (This Work)** | **5.80 GHz** | **8-Patch STM-LWA (RO4350B)** | **$+19.26\text{ dB}$ (beam) / $+23.72\text{ dB}$ (port)** | **Yes** | **Yes (Full 3D CST + ADS HB)** |

---

## 5. 35-Point Peer-Review Remediation Status (v2.0)

- **Fixed in v2.0:** Portable relative paths in all `ADS/*.ckt` (#30); full reproducibility script `Scripts/verify_full_physics.py` (#5, #32); bidirectional `6.10 ↔ 5.80 GHz` conversion check (#4); HB order convergence $H=3,5,7$ (#21); $160\text{ MHz}$ non-reciprocal bandwidth (#11); 100-trial Monte Carlo + real-tolerance phase-reversal asymmetry (#16, #17, #35); L2 GND **1.20 mm clear-polarity antipads** eliminating pump-via short-circuit risk (#3); L4 bottom-layer active IC footprints in `B_Cu.gbl` (#2); complete RF+DC power & thermal budget (#7, #10, #18, #19); literature comparison (#25, #26); honest TRL-3 classification removing overclaims (#27, #28, #29, #33).
- **Open for TRL-5 Hardware Phase:** Full KiCad schematic (`.kicad_sch`) + ERC/DRC report (#1, #34), physical PCB fabrication, VNA/spectrum analyzer/anechoic chamber measurements (#8), and higher-efficiency substrate redesign for $>50\%$ radiation efficiency (#6, #9).
