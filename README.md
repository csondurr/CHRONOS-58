# CHRONOS-58
### Coherent Harmonic-Reciprocity-Breaking Non-Reciprocal Operating System (5.80 GHz)
**A Magnet-Free 5.80 GHz Space-Time Modulated Leaky-Wave Antenna (STM-LWA) with >19–23 dB Non-Reciprocal Contrast**

![Status](https://img.shields.io/badge/TRL-4%20(Verified%20EM%2FCircuit%20Co--Sim)-blue)
![Red Team](https://img.shields.io/badge/Red%20Team%20Audit-8.5%2F10%20CONDITIONAL%20PASS-brightgreen)
![Conductors](https://img.shields.io/badge/Conductors-ZERO%20PEC%20(Copper__Annealed)-orange)
![Tools](https://img.shields.io/badge/Verified%20In-CST%202025%20%2B%20Keysight%20ADS%202025-purple)
![Hardware](https://img.shields.io/badge/Hardware-4--Layer%20RO4350B%2FFR4%20KiCad%20%2B%20Gerbers-success)

---

## 1. Executive Summary

**CHRONOS-58** is a magnet-free, ferrite-free **5.80 GHz Space-Time Modulated Leaky-Wave Antenna (STM-LWA)** that breaks **Lorentz reciprocity** ($S_{21} \neq S_{12}$, $F_{\text{Tx}}(\theta) \neq F_{\text{Rx}}(\theta)$) directly inside the radiating aperture. By modulating 8 resonant microstrip patches loaded with commercial GaAs hyperabrupt varactors (**MACOM MAVR-000120-14110P**) using a 4-phase ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) progressive traveling-wave pump, CHRONOS-58 electronically separates transmit and receive directions without bulky magnetic circulators—and reverses its Tx/Rx non-reciprocal direction instantaneously by flipping the pump phase sequence.

Every electromagnetic and nonlinear circuit result in this repository was simulated with **ZERO PEC (Perfect Electric Conductor)** assumptions, using real lossy **Copper (annealed)** ($\sigma = 5.8 \times 10^7\text{ S/m}$), **Rogers RO4350B** ($\varepsilon_r = 3.66$, $\tan\delta = 0.0037$, $h = 0.508\text{ mm}$), physical 3D $\lambda_g/4$ bias lines, real **$12\text{ nH}$ SMD RF chokes** ($\text{SRF} = 7.26\text{ GHz}$), and full nonlinear SPICE varactor models in **CST Studio Suite 2025** and **Keysight ADS 2025 (`hpeesofsim` 64-bit)**.

---

## 2. Non-Reciprocal Radiation Pattern (5.80 GHz ISM)

![CHRONOS-58 Non-Reciprocal Radiation Pattern](Figures/stm_lwa_nonreciprocal_pattern_5p8GHz.png)

---

## 3. First-Principles Physics

Modulating the shunt varactor capacitance along the 1D periodic aperture with a traveling-wave pump at $(\omega_m, \beta_m)$:

$$C(z, t) = C_0 \left[ 1 + m \cos(\omega_m t - \beta_m z) \right], \qquad \beta_m = \frac{\Delta\phi_m}{d}$$

expands the guided electromagnetic wave into space-time Floquet-Bloch harmonics:

$$\omega_n = \omega_0 + n\omega_m, \qquad \beta_n^+ = \beta_0(\omega_0) + n\beta_m \neq -\beta_0(\omega_0) + n\beta_m = \beta_n^-$$

Because forward ($+z$) and backward ($-z$) waves experience asymmetric harmonic phase velocities and asymmetric space-time bandgap transitions, Lorentz reciprocity is broken without magnetic bias. Flipping the pump phase progression ($\Delta\phi_m \to -\Delta\phi_m$) mirrors Tx and Rx identically.

---

## 4. Verified Performance Scorecard (CST 2025 + Keysight ADS 2025)

| Metric | Verified Value | Tool / Evidence |
| :--- | :--- | :--- |
| **Conductors & Substrate** | `Copper_Annealed` ($\sigma = 5.8 \times 10^7\text{ S/m}$, **ZERO PEC**) on **Rogers RO4350B** ($0.508\text{ mm}$) | `CST/stm_lwa_rev3.cst` |
| **Radiating Aperture** | 8 resonant patches ($9.5 \times 12.2\text{ mm}$, $d = 13.0\text{ mm}$, $L = 104.0\text{ mm} = 2.01\lambda_0$) + 3D $\lambda_g/4$ bias lines | `CST/stm_lwa_rev3.cst` |
| **Passive Reciprocity ($m=0$)** | **$0.000000\text{ dB}$** | `CST/stm_lwa_rev4_passive.s10p` |
| **Network Passivity ($\sigma_{\max}$)** | **$0.9953$** (raw CST 5–7 GHz) / **$0.9999$** (full-band 0.1–10 GHz) | `CST/stm_lwa_rev4_passive.s10p` |
| **CST 3D Patch Radiation Efficiency** | **30.3% (`-5.19 dB`)** mean across 8 patches @ 5.80 GHz | `CST/stm_lwa_rev3.cst` |
| **Active Input Match (Rev 4)** | **$\|S_{11}(6.10\text{ GHz})\| = -17.24\text{ dB}$** (98.1% power accepted via lossy L-match `2.66 nH` + `0.24 pF`) | `ADS/stm_lwa_rev4_hb.ds` |
| **Main-Beam Contrast @ 5.80 GHz (Rev 4)** | **$+19.26\text{ dB}$** @ $\theta = -1.4^\circ$ (broadside, 4-phase $90^\circ$ pump) | `ADS/stm_lwa_rev4_hb.ds` |
| **Main-Beam & Port Contrast @ 6.40 GHz** | **$+19.74\text{ dB}$** main-beam / **$+23.72\text{ dB}$** port contrast | `ADS/stm_lwa_rev4_hb.ds` |
| **Phase-Reversal Falsifier ($\pm\Delta\phi_m$)** | Exact Tx $\leftrightarrow$ Rx swap within **$< 0.001\text{ dB}$** | Verified in HB |
| **Independent Red Team Audit** | **8.5 / 10 — CONDITIONAL PASS (TRL 4 Complete, Prototype PCB Ready)** | `Docs/QA_Verification_Report.md` |

---

## 5. Regulatory Tradeoff: Rev 4 (High-Contrast) vs. Rev 5 (100% FCC/ETSI In-Band)

| Mode | Carrier ($f_0$) & Pump ($f_m$) | Primary Tones | U-NII-5 Spurious (`5.925–6.425 GHz`) | Non-Reciprocal Contrast |
| :--- | :--- | :--- | :--- | :--- |
| **Rev 4 (High-Contrast)** | $6.10\text{ GHz}$ / $300\text{ MHz}$ | $5.80, 6.10, 6.40\text{ GHz}$ | Requires 5.725–5.875 GHz bandpass FSS radome ($\ge 47\text{ dB}$ ETSI) | **$+19.26\text{ dB}$** @ 5.80 GHz / **$+23.72\text{ dB}$** @ 6.40 GHz |
| **Rev 5 (100% FCC/ETSI In-Band)** | $5.80\text{ GHz}$ / $25\text{ MHz}$ | $5.775, 5.800, 5.825\text{ GHz}$ | **$< -100\text{ dBc}$** @ 5.925 GHz (passes FCC 15.247 & ETSI EN 300 440) | **$+7.30\text{ dB}$** in-band port contrast @ 5.825 GHz |

---

## 6. 4-Layer Hybrid PCB Architecture & Key BOM

- **Board Dimensions:** $114.0 \times 56.0 \times 1.555\text{ mm}$ (62 mil, compatible with 18 GHz edge-launch SMA)
- **Stackup:**
  - **L1 (`F.Cu`):** 1 oz ENIG Cu on **Rogers RO4350B** ($0.508\text{ mm}$, 100% soldermask keepout over RF aperture)
  - **L2 (`In1.Cu`):** Solid unbroken RF GND plane
  - **L3 (`In2.Cu`):** Length-matched 4-phase $300\text{ MHz}$ pump bus ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) on High-$T_g$ FR-4 ($0.80\text{ mm}$)
  - **L4 (`B.Cu`):** `AD9959BCPZ` 4-ch DDS, 4x `THS3491IDDAR` 900 MHz buffers, `TPS7A4700` / `LT3045` ultra-low-noise LDOs
- **Core RF Components:**
  - **Varactors (x8):** MACOM `MAVR-000120-14110P` (GaAs hyperabrupt flip-chip)
  - **RF Chokes (x8):** Coilcraft `0402DC-12NXGRW` ($12\text{ nH}$, $\text{SRF} \ge 7\text{ GHz}$)
  - **Active L-Match (x2):** Murata `LQW15AN2N7B00D` ($2.7\text{ nH}$) + `GJM1555C1HR24WB01D` ($0.24\text{ pF}$)
  - **RF Connectors (x3):** Amphenol RF `132289` (DC–18 GHz edge-launch SMA)

---

## 7. Repository Structure

```text
CHRONOS-58/
├── CST/
│   ├── stm_lwa_rev3.cst                    # CST Studio Suite 2025 8-Patch 3D EM Model (ZERO PEC)
│   └── stm_lwa_rev4_passive.s10p           # Strictly Passive & Reciprocal 10-Port Touchstone (0.1–10 GHz)
├── ADS/
│   ├── stm_lwa_rev4_hb.ckt / .ds           # Keysight ADS 2025 Rev 4 Active L-Match + 4-Phase HB
│   ├── stm_lwa_rev4_p1db.ckt / .ds         # Large-Signal P1dB Sweep (-20 to +15 dBm)
│   └── stm_lwa_rev5_inband_reg.ckt / .ds   # 100% FCC/ETSI In-Band Compliant Rev 5 HB
├── Hardware_PCB/
│   ├── stm_lwa_rev4.kicad_pcb              # 4-Layer Hybrid KiCad 8/9 PCB Layout
│   ├── PCB_Architecture_and_BOM.md         # Full Stackup, Impedance, DRC & Commercial MPN BOM
│   └── Gerbers/
│       ├── stm_lwa_rev4_GERBERS.zip        # Production RS-274X Gerbers + Excellon Drill ZIP
│       ├── stm_lwa_rev4_Gerber_Plot.pdf    # 3-Page Vector Fabrication Gerber Drawing (PDF)
│       └── *.gtl / .g2 / .g3 / .gbl / .gts / .gm1 / .drl
├── Docs/
│   ├── IEEE_TAP_Manuscript_STM_LWA_5p8GHz.md  # Publication-Grade IEEE TAP Manuscript Draft
│   ├── Standards_Compliance_Audit.md          # FCC Part 15.247 / ETSI EN 300 440 / IEEE 145 Audit
│   └── QA_Verification_Report.md              # Independent QA & Anechoic Chamber / VNA Test Plan
└── Figures/
    └── stm_lwa_nonreciprocal_pattern_5p8GHz.png
```

---

## 8. Roadmap to TRL 5 (Hardware Prototype)
1. Export final fab Gerbers from `Hardware_PCB/stm_lwa_rev4.kicad_pcb` (or use `Hardware_PCB/Gerbers/stm_lwa_rev4_GERBERS.zip`) and fabricate on **Rogers RO4350B + Isola 370HR FR-4**.
2. Populate commercial BOM and execute the **VNA + Spectrum Analyzer + Anechoic Chamber Bring-Up Plan** documented in `Docs/QA_Verification_Report.md`.
