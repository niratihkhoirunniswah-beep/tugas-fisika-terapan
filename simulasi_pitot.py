import math
import os
import numpy as np
import matplotlib.pyplot as plt


def kecepatan_pitot(dp, rho, cp=1.0):
    """Menghitung kecepatan lokal v = Cp * sqrt(2 * dp / rho) dalam m/s."""
    dp_arr = np.asarray(dp, dtype=float)
    if np.any(dp_arr < 0):
        raise ValueError("Beda tekanan (dp) tidak boleh negatif.")
    if rho <= 0:
        raise ValueError("Rapat massa (rho) harus lebih besar dari 0.")
    return cp * np.sqrt((2.0 * dp_arr) / rho)


def profil_kecepatan(xi, mode="turbulen"):
    """Mengevaluasi profil kecepatan ternormalisasi f(xi) pada xi = r/R in [0, 1]."""
    xi_arr = np.asarray(xi, dtype=float)
    if np.any((xi_arr < 0.0) | (xi_arr > 1.0)):
        raise ValueError("Koordinat tak-berdimensi xi harus berada pada rentang [0, 1].")

    if mode == "laminar":
        return 1.0 - xi_arr**2
    elif mode == "turbulen":
        return (1.0 - xi_arr) ** (1.0 / 7.0)
    else:
        raise ValueError("Mode profil harus 'laminar' atau 'turbulen'.")


def integrasi_trapesium(f, a, b, n):
    """Integrasi numerik metode trapesium pada [a, b] dengan n sub-interval."""
    if n < 1:
        raise ValueError("Jumlah sub-interval n minimal 1.")
    x = np.linspace(a, b, n + 1)
    y = f(x)
    h = (b - a) / n
    return h * (0.5 * y[0] + np.sum(y[1:-1]) + 0.5 * y[-1])


def integrasi_simpson(f, a, b, n):
    """Integrasi numerik metode Simpson 1/3 pada [a, b] dengan n genap."""
    if n < 2 or n % 2 != 0:
        raise ValueError("Jumlah sub-interval n untuk Simpson harus genap dan minimal 2.")
    x = np.linspace(a, b, n + 1)
    y = f(x)
    h = (b - a) / n
    return (h / 3.0) * (
        y[0] + y[-1] + 4.0 * np.sum(y[1:-1:2]) + 2.0 * np.sum(y[2:-2:2])
    )


def debit_pipa(v_pusat, r, alpha):
    """Menghitung debit volumetrik Q = pi * R^2 * alpha * v_pusat (m^3/s)."""
    area = math.pi * (r**2)
    q_m3_s = area * alpha * v_pusat
    return {
        "m3_s": q_m3_s,
        "m3_jam": q_m3_s * 3600.0,
        "L_s": q_m3_s * 1000.0,
    }


def simulasi_utama(output_dir="gambar"):
    os.makedirs(output_dir, exist_ok=True)

    # Parameter acuan (sesuai Tabel 1 makalah)
    D = 0.250
    R = D / 2.0
    rho_udara = 1.204
    rho_air = 998.0
    dp_list = np.linspace(0.0, 1000.0, 201)

    alpha_lam_eksak = 0.5000
    alpha_turb_eksak = 49.0 / 60.0

    print("=== UJI KONVERGENSI FAKTOR DEBIT ALPHA ===")
    for n in [10, 50, 200, 1000]:
        a_lam = integrasi_trapesium(lambda xi: 2.0 * xi * profil_kecepatan(xi, "laminar"), 0.0, 1.0, n)
        a_turb = integrasi_trapesium(lambda xi: 2.0 * xi * profil_kecepatan(xi, "turbulen"), 0.0, 1.0, n)
        err_lam = abs(a_lam - alpha_lam_eksak) / alpha_lam_eksak
        err_turb = abs(a_turb - alpha_turb_eksak) / alpha_turb_eksak
        print(f"N={n:4d} | Lam={a_lam:.6f} (err={err_lam:.2e}) | Turb={a_turb:.6f} (err={err_turb:.2e})")

    # Grafik 1: Kecepatan vs Delta p (udara vs air)
    v_udara = kecepatan_pitot(dp_list, rho_udara, cp=1.0)
    v_air = kecepatan_pitot(dp_list, rho_air, cp=1.0)

    plt.figure(figsize=(7, 4.5))
    plt.plot(dp_list, v_udara, label="Udara (rho = 1,204 kg/m3)")
    plt.plot(dp_list, v_air, label="Air (rho = 998 kg/m3)")
    plt.xlabel("Beda Tekanan Delta p (Pa)")
    plt.ylabel("Kecepatan Lokal v (m/s)")
    plt.title("Kecepatan Tabung Pitot Statik terhadap Beda Tekanan")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "grafik_kecepatan_dp.png"), dpi=300)
    plt.close()

    # Grafik 2: Profil kecepatan ternormalisasi
    xi_grid = np.linspace(0.0, 1.0, 200)
    plt.figure(figsize=(7, 4.5))
    plt.plot(xi_grid, profil_kecepatan(xi_grid, "laminar"), label="Laminar (1 - xi^2)")
    plt.plot(xi_grid, profil_kecepatan(xi_grid, "turbulen"), label="Turbulen 1/7 ((1 - xi)^(1/7))")
    plt.xlabel("Posisi Radial Tak-Berdimensi xi = r/R")
    plt.ylabel("Profil Kecepatan Ternormalisasi f(xi)")
    plt.title("Perbandingan Profil Kecepatan Laminar dan Turbulen")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "grafik_profil_kecepatan.png"), dpi=300)
    plt.close()

    # Contoh debit pada dp = 250 Pa (udara, Cp = 1.0)
    v_pusat_250 = float(kecepatan_pitot(250.0, rho_udara, cp=1.0))
    q_lam = debit_pipa(v_pusat_250, R, alpha_lam_eksak)
    q_turb = debit_pipa(v_pusat_250, R, alpha_turb_eksak)
    print(f"\nPada dp=250 Pa (udara): v_pusat={v_pusat_250:.2f} m/s | Q_lam={q_lam['m3_s']:.4f} m3/s | Q_turb={q_turb['m3_s']:.4f} m3/s")


if __name__ == "__main__":
    simulasi_utama()