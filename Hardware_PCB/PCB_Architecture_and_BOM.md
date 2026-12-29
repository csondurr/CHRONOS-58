# 5.80 GHz Space-Time Modulated (STM-LWA) Non-Reciprocal Antenna — Rev 4
## 4-Layer Hybrid PCB Architecture, Schematic Netlist Plan, and Full Production BOM

**Project:** `STM_NonReciprocal_Antenna_5p8GHz`  
**Revision:** Rev 4 (Production-Grade Hardware Architecture)  
**Target Frequency:** $f_0 = 5.80\text{ GHz}$ (RF Radiating Band) | $f_m = 300\text{ MHz}$ (4-Phase Space-Time Pump)  
**Finished Board Thickness:** $1.56\text{ mm} \pm 0.10\text{ mm}$ (Nominal 62 mil, matched to edge-launch SMA)

---

## 1. 4-Layer Hybrid PCB Stackup & Impedance Plan

| Layer | Function | Material / Finish | Thickness (mm) | $\varepsilon_r$ / $\tan\delta$ | Notes |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Top Soldermask** | RF Keepout / Mask | LPI Green (Keepout over RF) | $0.015$ | — | **100% Soldermask Keepout** over all 8 patches, feedlines, L-match, and $\lambda_g/4$ bias lines |
| **L1 (Top)** | **RF Aperture & Matching** | 1 oz Cu + ENIG ($2\text{–}5\,\mu\text{in}$ Au) | $0.035$ | — | 8x patches, $50\,\Omega$ feeds, active L-match, `MAVR-000120-14110P`, $\lambda_g/4$ bias lines |
| **Dielectric 1** | **RF Substrate** | **Rogers RO4350B** | **$0.508$** | $3.66$ / $0.0037$ (@10 GHz) | Design $\varepsilon_r = 3.66$ |
| **L2 (Inner 1)** | **Solid RF GND Plane** | 1 oz Cu | $0.035$ | — | Unbroken RF ground plane beneath entire aperture |
| **Prepreg** | Hybrid Bondply | Rogers RO4450F (1 ply) | $0.102$ | $3.52$ / $0.004$ | Compatible with RO4350B + FR-4 hybrid lamination |
| **L3 (Inner 2)** | **4-Phase 300 MHz Pump Bus** | 1 oz Cu | $0.035$ | — | Length-matched $50\,\Omega$ bus ($0^\circ, 90^\circ, 180^\circ, 270^\circ$, $\Delta L \le \pm 0.25\text{ mm}$) |
| **Dielectric 2** | **Core** | **High-Tg FR-4 (Isola 370HR)** | **$0.800$** | $4.20$ / $0.020$ | High-$T_g$ ($\ge 170^\circ\text{C}$) |
| **L4 (Bottom)** | **Drivers, DDS, Power & SMA** | 1 oz Cu + ENIG | $0.035$ | — | `AD9959`, 4x `THS3491`, LDOs, SPI header, SMA ground tabs |
| **Total** | — | — | **$1.555\text{ mm}$** | — | Standard 1.6 mm edge-launch SMA compatible |

---

## 2. Full Production Bill of Materials (BOM)

> **Critical SRF Catch:** `0402CS-12NXJLU` (min SRF 3.6 GHz) and `LQW15AN12NG00D` (min SRF 5.5 GHz) are below 5.80 GHz. Primary BOM specifies **Coilcraft `0402DC-12NXGRW`** (12 nH, $\text{SRF} \ge 7\text{ GHz}$).

| Designator | Qty | Description | Value / Rating | Package | Manufacturer | Exact Commercial MPN |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **D1–D8** | 8 | GaAs Hyperabrupt Varactor Diode ($V_{BR} \ge 20\text{ V}$) | $0.20\text{–}0.35\text{ pF}$ | Flip-Chip (1411) | MACOM | `MAVR-000120-14110P` |
| **L_RF1–L_RF8** | 8 | High-SRF Wirewound RF Choke ($\text{SRF} \ge 7\text{ GHz}$) | $12\text{ nH} \pm 2\%$ | 0402 | Coilcraft | `0402DC-12NXGRW` |
| **L_M1, L_M2** | 2 | Active L-Match Series RF Inductor | $2.7\text{ nH} \pm 0.1\text{ nH}$ | 0402 | Murata | `LQW15AN2N7B00D` |
| **C_M1, C_M2** | 2 | Active L-Match Shunt Hi-Q Capacitor | $0.24\text{ pF} \pm 0.05\text{ pF}$ | 0402 | Murata | `GJM1555C1HR24WB01D` |
| **U1** | 1 | 4-Channel 500 MSPS DDS (2nd Nyquist 300 MHz + BPF) | 10-bit DAC, SPI | LFCSP-56 | Analog Devices | `AD9959BCPZ` |
| **U2–U5** | 4 | 900 MHz High-Speed CFA Pump Buffers | $\pm 15\text{ V}$ / 500 mA | HSOIC-8 | Texas Instruments | `THS3491IDDAR` |
| **U6** | 1 | Ultra-Low-Noise Positive LDO (+15 V Rail) | 1 A, $4.17\,\mu\text{V}_{RMS}$ | VQFN-20 | Texas Instruments | `TPS7A4700RGWR` |
| **U7, U8** | 2 | Ultra-Low-Noise LDO (+3.3 V & +1.8 V DDS Rails) | 500 mA, $0.8\,\mu\text{V}_{RMS}$ | DFN-10 | Analog Devices | `LT3045EDD#PBF` |
| **Y1** | 1 | 25.000 MHz Low-Jitter TCXO | $\pm 2.5\text{ ppm}$, 3.3 V | 2520 SMD | ECS Inc. | `ECS-TXO-2520-33-250-AN-TR` |
| **J1, J2, J3** | 3 | 50 $\Omega$ Edge-Launch SMA Jack | DC–18 GHz, 1.6 mm | Edge-Launch | Amphenol RF | `132289` |
| **C_BP1–C_BP8** | 8 | Pump-Side RF Bypass Capacitor | $2.2\text{ pF}$, 50V C0G | 0402 | Murata | `GJM1555C1H2R2WB01D` |
| **C_DEC1–20** | 20 | IC Decoupling Capacitors | $0.1\,\mu\text{F}$, 25V X7R | 0402 | Murata | `GRM155R71E104KE14D` |
| **C_BLK1–6** | 6 | Bulk Decoupling Capacitors | $10\,\mu\text{F}$, 25V X7R | 0805 | Murata | `GRM21BR71E106KA73L` |
| **R_FB1–8** | 8 | `THS3491` Feedback Resistors | $499\,\Omega \pm 0.1\%$ | 0402 | Vishay | `TNPW0402499RBEED` |
| **R_TERM1–4** | 4 | DDS Output Termination Resistors | $49.9\,\Omega \pm 0.1\%$ | 0402 | Vishay | `TNPW040249R9BEED` |
| **J4 / J5** | 1 / 1 | Power Header / 10-Pin SPI Control Header | 2.54 mm / 1.27 mm | THT / SMD | Molex / Samtec | `0022232041` / `FTSH-105-01-L-DV-K` |

---

## 3. Fabrication & DRC Rules
- **L1 RF Trace Width Tolerance:** $\pm 0.025\text{ mm}$ ($\pm 1\text{ mil}$); **100% Soldermask Keepout** on L1 RF aperture.
- **Surface Finish:** ENIG ($2\text{–}5\,\mu\text{in}$ Au) for flat `MAVR-000120-14110P` flip-chip planarity.
- **Vias:** $0.40\text{ mm}$ finished drill / $0.70\text{ mm}$ pad; GND stitching pitch $\le 2.50\text{ mm}$; $3\times 3$ thermal via array under `U2–U6`.
- **Impedance Coupon:** Required on panel rail ($50\,\Omega \pm 5\%$ L1 microstrip, $\pm 7\%$ L3 stripline).
