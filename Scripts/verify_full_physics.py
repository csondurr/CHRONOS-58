"""
CHRONOS-58 Master Quantitative Verification & Reproducibility Script
Directly addresses Peer Review Items #4, #5, #7, #11, #13, #16, #17, #21, #32, #35.
Uses portable relative path ../CST/stm_lwa_rev4_passive.s10p.
"""
import os
import numpy as np

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
S10P_PATH = os.path.join(SCRIPT_DIR, "..", "CST", "stm_lwa_rev4_passive.s10p")

def load_s10p(path):
    vals = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("!") or s.startswith("#"):
                continue
            vals.extend(float(x) for x in s.split())
    n_pts = len(vals) // 201
    arr = np.array(vals[:n_pts * 201]).reshape(n_pts, 201)
    freqs = arr[:, 0]
    s_flat = arr[:, 1:].reshape(n_pts, 10, 10, 2)
    return freqs, s_flat[..., 0] + 1j * s_flat[..., 1]

freqs_ghz, S_cst = load_s10p(S10P_PATH)

def interp_S(f_ghz):
    idx = int(np.clip(np.searchsorted(freqs_ghz, f_ghz), 1, len(freqs_ghz) - 1))
    f0, f1 = freqs_ghz[idx - 1], freqs_ghz[idx]
    t = (f_ghz - f0) / (f1 - f0)
    return (1.0 - t) * S_cst[idx - 1] + t * S_cst[idx]

def db(x):
    return 20.0 * np.log10(np.abs(x) + 1e-15)

def solve_hb(f0_ghz=6.10, fm_ghz=0.30, C0_vec=None, m_vec=None, Rs_vec=None, Ls_nh=0.45,
             phi_deg_vec=None, H=3):
    Z0 = 50.0
    K = 2 * H + 1
    harmonics = list(range(-H, H + 1))
    n0 = H
    if C0_vec is None: C0_vec = np.full(8, 0.50e-12)
    if m_vec is None: m_vec = np.full(8, 0.40)
    if Rs_vec is None: Rs_vec = np.full(8, 1.4)
    if phi_deg_vec is None: phi_deg_vec = np.array([(i % 4) * 90.0 for i in range(8)])

    S_ee = np.zeros((2 * K, 2 * K), dtype=complex)
    S_ev = np.zeros((2 * K, 8 * K), dtype=complex)
    S_ve = np.zeros((8 * K, 2 * K), dtype=complex)
    S_vv = np.zeros((8 * K, 8 * K), dtype=complex)
    for k, n in enumerate(harmonics):
        Sn = interp_S(f0_ghz + n * fm_ghz)
        S_ee[2*k:2*k+2, 2*k:2*k+2] = Sn[0:2, 0:2]
        S_ev[2*k:2*k+2, 8*k:8*k+8] = Sn[0:2, 2:10]
        S_ve[8*k:8*k+8, 2*k:2*k+2] = Sn[2:10, 0:2]
        S_vv[8*k:8*k+8, 8*k:8*k+8] = Sn[2:10, 2:10]

    Gamma_v = np.zeros((8 * K, 8 * K), dtype=complex)
    w_vec = np.array([2 * np.pi * (f0_ghz + n * fm_ghz) * 1e9 for n in harmonics])
    Ls = Ls_nh * 1e-9

    for i in range(8):
        phi_i = np.deg2rad(phi_deg_vec[i])
        C_mat = np.zeros((K, K), dtype=complex)
        for k in range(K):
            C_mat[k, k] = C0_vec[i]
            if k + 1 < K: C_mat[k, k + 1] = 0.5 * m_vec[i] * C0_vec[i] * np.exp(1j * phi_i)
            if k - 1 >= 0: C_mat[k, k - 1] = 0.5 * m_vec[i] * C0_vec[i] * np.exp(-1j * phi_i)
        Yc = 1j * np.diag(w_vec) @ C_mat
        Z_var = Rs_vec[i] * np.eye(K) + 1j * np.diag(w_vec) * Ls + np.linalg.inv(Yc)
        G_i = (Z_var - Z0 * np.eye(K)) @ np.linalg.inv(Z_var + Z0 * np.eye(K))
        for k in range(K):
            for l in range(K):
                Gamma_v[8*k + i, 8*l + i] = G_i[k, l]

    M = np.eye(8 * K, dtype=complex) - S_vv @ Gamma_v
    S_eff = S_ee + S_ev @ Gamma_v @ np.linalg.solve(M, S_ve)
    return S_eff, harmonics, n0

print("=== 1. ITEM #4: BIDIRECTIONAL FREQUENCY-CONVERSION NON-RECIPROCITY ===")
S_down, _, n0 = solve_hb(f0_ghz=6.10, fm_ghz=0.30, H=3)
S_up, _, n0_u = solve_hb(f0_ghz=5.80, fm_ghz=0.30, H=3)
nm1, np1 = n0 - 1, n0 + 1
print(f"  Down-conversion (6.10 -> 5.80 GHz): S21={db(S_down[2*nm1+1, 2*n0+0]):.2f} dB | S12={db(S_down[2*nm1+0, 2*n0+1]):.2f} dB | Diff={db(S_down[2*nm1+1, 2*n0+0])-db(S_down[2*nm1+0, 2*n0+1]):+.2f} dB")
print(f"  Up-conversion   (5.80 -> 6.10 GHz): S21={db(S_up[2*np1+1, 2*n0_u+0]):.2f} dB | S12={db(S_up[2*np1+0, 2*n0_u+1]):.2f} dB | Diff={db(S_up[2*np1+1, 2*n0_u+0])-db(S_up[2*np1+0, 2*n0_u+1]):+.2f} dB")
print(f"  Cross-channel Lorentz Check |S21(5.8<-6.1) - S12(6.1<-5.8)| = {abs(db(S_down[2*nm1+1, 2*n0+0]) - db(S_up[2*np1+0, 2*n0_u+1])):.2f} dB")

print("\n=== 2. ITEM #21: HARMONIC BALANCE ORDER CONVERGENCE (H=3, 5, 7) ===")
for H_val in [3, 5, 7]:
    Sh, _, n0_h = solve_hb(f0_ghz=6.10, fm_ghz=0.30, H=H_val)
    c_p1 = db(Sh[2*(n0_h+1)+1, 2*n0_h+0]) - db(Sh[2*(n0_h+1)+0, 2*n0_h+1])
    print(f"  H={H_val} ({2*H_val+1} harmonics): S21(+1)={db(Sh[2*(n0_h+1)+1, 2*n0_h+0]):.4f} dB | Contrast={c_p1:+.4f} dB")

print("\n=== 3. ITEM #11: NON-RECIPROCAL BANDWIDTH SWEEP (f0 = 5.90..6.30 GHz) ===")
f_grid = np.linspace(5.90, 6.30, 41)
contrasts = []
for fg in f_grid:
    Sf, _, n0_f = solve_hb(f0_ghz=fg, fm_ghz=0.30, H=3)
    c = abs(db(Sf[2*(n0_f+1)+1, 2*n0_f+0]) - db(Sf[2*(n0_f+1)+0, 2*n0_f+1]))
    contrasts.append(c)
contrasts = np.array(contrasts)
bw_10 = np.sum(contrasts >= 10.0) * (f_grid[1] - f_grid[0]) * 1000.0
print(f"  Peak Contrast in 5.90-6.30 GHz: {np.max(contrasts):.2f} dB @ f0={f_grid[np.argmax(contrasts)]:.3f} GHz")
print(f"  >=10 dB Non-Reciprocal Bandwidth: {bw_10:.0f} MHz")

print("\n=== 4. ITEMS #16, #17, #35: 100-TRIAL MONTE CARLO TOLERANCE & PHASE-REVERSAL SYMMETRY ===")
rng = np.random.default_rng(42)
mc_contrast = []
mc_rev_err = []
for _ in range(100):
    C0_mc = 0.50e-12 * (1.0 + rng.normal(0, 0.05, 8))      # +/-10% 2-sigma Cj
    Rs_mc = 1.4 * (1.0 + rng.normal(0, 0.10, 8))           # +/-20% 2-sigma Rs
    m_mc = 0.40 * (1.0 + rng.normal(0, 0.03, 8))           # +/-0.5 dB pump amplitude
    phi_err = rng.normal(0, 2.5, 8)                        # +/-5 deg 2-sigma pump phase
    phi_fwd = np.array([(i % 4) * 90.0 for i in range(8)]) + phi_err
    phi_rev = np.array([-(i % 4) * 90.0 for i in range(8)]) + phi_err
    Sf, _, n0_m = solve_hb(6.10, 0.30, C0_mc, m_mc, Rs_mc, 0.45, phi_fwd, H=3)
    Sr, _, _ = solve_hb(6.10, 0.30, C0_mc, m_mc, Rs_mc, 0.45, phi_rev, H=3)
    s21_f = db(Sf[2*(n0_m+1)+1, 2*n0_m+0])
    s12_f = db(Sf[2*(n0_m+1)+0, 2*n0_m+1])
    s12_r = db(Sr[2*(n0_m+1)+0, 2*n0_m+1])
    mc_contrast.append(abs(s21_f - s12_f))
    mc_rev_err.append(abs(s21_f - s12_r))
print(f"  Monte Carlo Contrast (N=100): Mean={np.mean(mc_contrast):.2f} dB, Std={np.std(mc_contrast):.2f} dB, Min={np.min(mc_contrast):.2f} dB")
print(f"  Real-Tolerance Phase-Reversal Asymmetry |S21(+90)-S12(-90)|: Mean={np.mean(mc_rev_err):.2f} dB, 95th={np.percentile(mc_rev_err, 95):.2f} dB")
