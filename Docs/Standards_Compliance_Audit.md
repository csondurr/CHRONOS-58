# Standards & Regulatory Compliance Audit
**Project:** Rev 4 — 5.80 GHz ISM Space-Time Modulated Leaky-Wave Antenna (STM-LWA)  
**Auditor Role:** `ieee-standards-auditor`  
**Audit Verdict:** **BLOCKED** (Regulatory Spurious-Emission Blocker at 6.10 GHz & 6.40 GHz)

---

## 1. IEEE Std 145-2013 Terminology & Measurement Compliance
Because the Rev 4 STM-LWA is a **linear time-variant (LTV), non-reciprocal** radiator ($f_0 = 6.10\text{ GHz}$, $f_m = 300\text{ MHz}$, $f_{-1} = 5.80\text{ GHz}$, $f_{+1} = 6.40\text{ GHz}$), standard passive LTI reciprocity assumptions do not apply:
- **Directivity ($D$, Cl. 2.111)** vs. **Conversion Realized Gain ($G_{r,\text{conv}}$, Cl. 2.319)** at $f_{-1} = 5.80\text{ GHz}$ must be reported separately.
- **Desired-Harmonic Radiation Efficiency ($e_{r,-1}$)** must be separated from total multi-harmonic radiated power.
- **Non-Reciprocal Tx & Rx Patterns (Cl. 2.323, 2.385)** must be defined, simulated, and measured separately.

---

## 2. Regulatory Compliance Audit: FCC Part 15.247 & ETSI EN 300 440
- **BLOCKER-1 ($f_0 = 6.10\text{ GHz}$)** and **BLOCKER-2 ($f_{+1} = 6.40\text{ GHz}$)** fall outside 5.725–5.875 GHz ISM and land directly inside the **5.925–6.425 GHz U-NII-5 / 6 GHz** band.
- **ETSI EN 300 440 V2.2.1 (Cl. 4.2.4, Table 6):** Hard spurious limit **$\le -30\text{ dBm}$ EIRP** (1 MHz RBW) → requires **$\ge 44\text{ dB}$** ($\ge 47\text{ dB}$ design target) EIRP suppression at $6.10\text{ GHz}$ and $6.40\text{ GHz}$.
- **FCC 47 CFR Part 15.247(d):** Requires **$\ge 20\text{ dBc}$** (peak) / **$\ge 30\text{ dBc}$** (RMS) out-of-band suppression in 100 kHz RBW.
- **Required Fix:** Aperture-level 5.725–5.875 GHz bandpass FSS radome ($>30\text{ dB}$ rejection at $6.10/6.40\text{ GHz}$) combined with slow-wave dispersion suppression, OR relocate $f_0$ inside ISM ($f_0 = 5.80\text{ GHz}, f_m \le 25\text{ MHz}$).

---

## 3. Bidirectional Traceability Matrix
- `stm_lwa_rev3.cst`: 3D EM geometry, ZERO PEC, 30.3% patch radiation efficiency.
- `stm_lwa_rev4_passive.s10p`: $\sigma_{\max} = 0.9999$ (raw in-band $0.9953$), reciprocity $0.000000\text{ dB}$.
- `stm_lwa_rev4_hb.ds`: Active $|S_{11}(6.10\text{ GHz})| = -17.24\text{ dB}$, $+19.26\text{ dB}$ @ $5.80\text{ GHz}$, $+19.74\text{ dB}$ ($+23.72\text{ dB}$ port) @ $6.40\text{ GHz}$.
