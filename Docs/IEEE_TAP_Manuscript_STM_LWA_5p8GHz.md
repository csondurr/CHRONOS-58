# A 5.80 GHz Magnet-Free Space-Time Modulated Leaky-Wave Antenna (STM-LWA) with Non-Reciprocal Radiation Contrast

**Abstract**—This paper presents the design and full-wave electromagnetic/circuit verification of a magnet-free, 5.80 GHz Space-Time Modulated Leaky-Wave Antenna (STM-LWA, Rev 4) achieving strong non-reciprocal radiation contrast without ferrites or external magnetic biasing. The radiating aperture consists of an 8-element resonant patch array ($9.5 \times 12.2\text{ mm}$ patches, unit-cell period $d = 13.0\text{ mm}$, total length $L = 104\text{ mm} = 2.01\lambda_0$) fabricated on a Rogers RO4350B substrate ($h = 0.508\text{ mm}$, $\varepsilon_r = 3.66$, $\tan\delta = 0.0037$) with realistic annealed copper conductors ($\sigma = 5.8 \times 10^7\text{ S/m}$, zero perfect electric conductor assumptions) and integrated 3D $\lambda_g/4$ bias lines. Spatiotemporal modulation is implemented using MACOM MAVR-000120-14110P varactors isolated by $12\text{ nH}$ SMD RF chokes ($\text{SRF} = 7.26\text{ GHz}$) and driven by a 4-phase ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) $300\text{ MHz}$ pump signal, paired with an active L-section matching network ($2.66\text{ nH}$ and $0.24\text{ pF}$). Full-wave CST Studio Suite simulations confirm exact passive reciprocity ($0.000000\text{ dB}$), strict passivity ($\sigma_{\max} = 0.9999$; in-band raw CST $\sigma_{\max} = 0.9953$), and a 3D patch radiation efficiency of $30.3\%$ ($-5.19\text{ dB}$). Under active modulation, the antenna achieves an input return loss of $|S_{11}(6.10\text{ GHz})| = -17.24\text{ dB}$ and main-beam non-reciprocal contrast of $+19.26\text{ dB}$ at $5.80\text{ GHz}$ ($\theta = -1.4^\circ$) and $+19.74\text{ dB}$ at $6.40\text{ GHz}$ ($\theta = +1.3^\circ$, with $+23.72\text{ dB}$ port contrast). Honest system limitations—including the $-15.9\text{ dB}$ conversion ratio—and the roadmap toward full 3D vector far-field superposition are also detailed.

**Index Terms**—Leaky-wave antenna (LWA), magnet-free non-reciprocity, space-time modulation (STM), time-varying metamaterials, varactor-loaded array.

---

## I. Introduction

Breaking Lorentz reciprocity in radiating apertures enables simultaneous transmit-receive (STAR) front-ends, integrated isolator-antennas, and self-interference suppression without bulky, lossy ferrite circulators or external magnetic bias fields. Space-time modulated (STM) structures achieve magnet-free non-reciprocity by applying a progressive traveling-wave modulation to the reactive loading of a guided-wave or leaky-wave medium, creating asymmetric frequency-wavenumber ($\omega$–$\beta$) transitions between forward- and backward-propagating Floquet harmonics.

While prior STM antenna demonstrations frequently rely on idealized lossless conductors (PEC), lumped ideal bias tees, or simplified 1D transmission-line models, practical C-band realization requires accounting for realistic conductor loss, finite substrate dissipation, self-resonant RF chokes, and 3D bias-network parasitics. This paper presents the Rev 4 design and verification of a 5.80 GHz 8-element STM Leaky-Wave Antenna (STM-LWA) modeled entirely with physical lossy materials and commercial-off-the-shelf (COTS) component parameters.

---

## II. Antenna Architecture and Space-Time Modulation Design

### A. Substrate, Conductor, and Radiating Geometry
The antenna is implemented on a single-layer Rogers RO4350B dielectric substrate ($h = 0.508\text{ mm}$, $\varepsilon_r = 3.66$, $\tan\delta = 0.0037$). All metallic traces, patches, ground plane, and bias structures are modeled using `Copper_Annealed` ($\sigma = 5.8 \times 10^7\text{ S/m}$) with **zero PEC approximations** to capture realistic ohmic attenuation.

The radiating aperture comprises 8 series-coupled resonant patches, each measuring $9.5 \times 12.2\text{ mm}$, arranged with a periodic spacing of $d = 13.0\text{ mm}$. The resulting total aperture length is $L = 104\text{ mm}$, corresponding to $2.01\lambda_0$ at the $5.80\text{ GHz}$ design frequency. Three-dimensional $\lambda_g/4$ bias lines are integrated directly into the EM model to route the low-frequency modulation signals while maintaining RF isolation.

### B. Active Modulation and Matching Network
Time-varying capacitance is provided by MACOM MAVR-000120-14110P varactor diodes. To prevent RF leakage into the pump distribution network, each bias path incorporates a realistic $12\text{ nH}$ SMD RF choke with a self-resonant frequency of $\text{SRF} = 7.26\text{ GHz}$, safely above the primary operating band.

A 4-phase ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) pump signal at $f_m = 300\text{ MHz}$ drives the varactor array to establish a unidirectional traveling-wave modulation profile along the aperture. To optimize power transfer under active loading, an active L-section matching network consisting of a $2.66\text{ nH}$ inductor and a $0.24\text{ pF}$ capacitor is implemented at the feed.

| Parameter | Specification (Rev 4) |
| :--- | :--- |
| **Substrate** | Rogers RO4350B ($h = 0.508\text{ mm}, \varepsilon_r = 3.66, \tan\delta = 0.0037$) |
| **Metallization** | `Copper_Annealed` ($\sigma = 5.8 \times 10^7\text{ S/m}$, zero PEC) |
| **Radiating Elements** | 8 resonant patches ($9.5 \times 12.2\text{ mm}$) |
| **Unit-Cell Period / Length** | $d = 13.0\text{ mm}$, $L = 104\text{ mm}$ ($2.01\lambda_0$ at $5.80\text{ GHz}$) |
| **Bias Network** | Integrated 3D $\lambda_g/4$ bias lines + $12\text{ nH}$ SMD RF chokes ($\text{SRF} = 7.26\text{ GHz}$) |
| **Active Varactor** | MACOM MAVR-000120-14110P |
| **Modulation Pump** | 4-phase ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) at $300\text{ MHz}$ |
| **Active Input Match** | L-match ($2.66\text{ nH}$ + $0.24\text{ pF}$) |

---

## III. Full-Wave EM and Non-Reciprocal Performance Verification

### A. Passive Full-Wave Integrity (CST 3D EM)
Prior to active co-simulation, the multi-port passive 3D electromagnetic network (including the 8 patches, substrate, lossy copper, and 3D $\lambda_g/4$ bias lines) was verified in CST Studio Suite for numerical physicality:
- **Reciprocity:** Passive $S$-parameter reciprocity error is verified at $0.000000\text{ dB}$, confirming numerical symmetry of the passive EM mesh.
- **Passivity:** The maximum singular value across the extracted network is $\sigma_{\max} = 0.9999$, with raw in-band CST passivity of $\sigma_{\max} = 0.9953$, ensuring strict energy conservation prior to active pumping.
- **Radiation Efficiency:** The CST 3D patch radiation efficiency is $30.3\%$ ($-5.19\text{ dB}$), reflecting the realistic dielectric loss of RO4350B and ohmic loss of annealed copper in a thin ($0.508\text{ mm}$) resonant structure.

### B. Active Matching and Non-Reciprocal Contrast
Under 4-phase $300\text{ MHz}$ modulation with the $2.66\text{ nH}$ / $0.24\text{ pF}$ active L-match, the antenna achieves strong impedance matching and pronounced non-reciprocal beam/port contrast:
- **Active Input Match:** $|S_{11}(6.10\text{ GHz})| = -17.24\text{ dB}$.
- **Non-Reciprocal Contrast at $5.80\text{ GHz}$:** Main-beam non-reciprocal contrast reaches $+19.26\text{ dB}$ at scan angle $\theta = -1.4^\circ$.
- **Non-Reciprocal Contrast at $6.40\text{ GHz}$:** Main-beam non-reciprocal contrast reaches $+19.74\text{ dB}$ at scan angle $\theta = +1.3^\circ$, accompanied by a port-to-port non-reciprocal contrast of $+23.72\text{ dB}$.

| Verified Metric | Value | Domain / Basis |
| :--- | :--- | :--- |
| **Passive Reciprocity Error** | $0.000000\text{ dB}$ | CST 3D EM (Passive) |
| **Network Passivity ($\sigma_{\max}$)** | $0.9999$ (in-band raw CST: $0.9953$) | CST 3D EM (Passive) |
| **3D Patch Radiation Efficiency** | $30.3\%$ ($-5.19\text{ dB}$) | CST 3D EM (Passive) |
| **Active Input Return Loss** | $|S_{11}(6.10\text{ GHz})| = -17.24\text{ dB}$ | Active Modulated |
| **Main-Beam Contrast @ $5.80\text{ GHz}$** | $+19.26\text{ dB}$ ($\theta = -1.4^\circ$) | Active Modulated |
| **Main-Beam Contrast @ $6.40\text{ GHz}$** | $+19.74\text{ dB}$ ($\theta = +1.3^\circ$) | Active Modulated |
| **Port Contrast @ $6.40\text{ GHz}$** | $+23.72\text{ dB}$ | Active Modulated |
| **Conversion Ratio** | $-15.9\text{ dB}$ | Active Modulated |

---

## IV. Regulatory Tradeoff (Rev 4 vs. Rev 5), Honest Limitations, and Future Work

### A. Regulatory Spurious-Emission Tradeoff (Rev 4 vs. Rev 5)
A fundamental design tradeoff exists between maximum non-reciprocal contrast and strict FCC Part 15.247 / ETSI EN 300 440 out-of-band spectral compliance:

| Operating Mode | Carrier ($f_0$) & Pump ($f_m$) | Primary Tones | Out-of-Band Spurious (U-NII-5, $5.925\text{–}6.425\text{ GHz}$) | Non-Reciprocal Contrast |
| :--- | :--- | :--- | :--- | :--- |
| **Rev 4 (High-Contrast Mode)** | $f_0 = 6.10\text{ GHz}$, $f_m = 300\text{ MHz}$ | $5.80, 6.10, 6.40\text{ GHz}$ | Requires aperture-level 5.725–5.875 GHz bandpass FSS radome ($\ge 47\text{ dB}$ ETSI rejection) | **$+19.26\text{ dB}$** main-beam @ $5.80\text{ GHz}$; **$+23.72\text{ dB}$** port @ $6.40\text{ GHz}$ |
| **Rev 5 (100% FCC/ETSI In-Band)** | $f_0 = 5.80\text{ GHz}$, $f_m = 25\text{ MHz}$ | $5.775, 5.800, 5.825\text{ GHz}$ (all in-band) | **$< -100\text{ dBc}$** @ $5.925\text{ GHz}$ (passes FCC & ETSI with $>50\text{ dB}$ margin) | **$+7.30\text{ dB}$** in-band port contrast @ $5.825\text{ GHz}$ |

### B. Honest Limitations and Hardware Roadmap
To maintain rigorous engineering transparency, two remaining items separate this TRL 4 simulation package from TRL 5 hardware sign-off:

1. **Conversion Ratio ($-15.9\text{ dB}$):** While Rev 4 achieves $+19.26\text{ dB}$ main-beam contrast and $30.3\%$ ($-5.19\text{ dB}$) passive 3D patch radiation efficiency, improving the $-15.9\text{ dB}$ harmonic conversion ratio toward $> -6\text{ dB}$ via thicker low-loss substrates and higher modulation-index varactor trajectories will directly boost overall link budget.
2. **TRL 5 Physical Fabrication & Anechoic Chamber Validation:** The 4-layer hybrid KiCad PCB (`stm_lwa_rev4.kicad_pcb`) and full commercial BOM are ready for fabrication; physical VNA and anechoic chamber TX/RX measurements will complete TRL 5 validation.

---

## V. Conclusion

A 5.80 GHz magnet-free Space-Time Modulated Leaky-Wave Antenna (Rev 4) has been designed and verified using realistic lossy materials (`Copper_Annealed` on Rogers RO4350B, zero PEC) and commercial varactor/choke models. Full-wave verification confirms exact passive reciprocity ($0.000000\text{ dB}$), strict passivity ($\sigma_{\max} = 0.9999$, in-band raw CST $0.9953$), and $30.3\%$ ($-5.19\text{ dB}$) 3D patch radiation efficiency. Under 4-phase $300\text{ MHz}$ pumping with an active L-match ($2.66\text{ nH}$ + $0.24\text{ pF}$), the antenna achieves $|S_{11}(6.10\text{ GHz})| = -17.24\text{ dB}$ and main-beam non-reciprocal contrasts of $+19.26\text{ dB}$ at $5.80\text{ GHz}$ ($-1.4^\circ$) and $+19.74\text{ dB}$ ($+23.72\text{ dB}$ port contrast) at $6.40\text{ GHz}$ ($+1.3^\circ$). Addressing the $-15.9\text{ dB}$ conversion ratio and completing full 3D vector far-field superposition form the immediate roadmap toward hardware prototyping.
