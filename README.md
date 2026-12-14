# Simulasi Numerik Tabung Pitot Statik

Program untuk memodelkan kecepatan lokal tabung Pitot statik serta integrasi debit volumetrik pada aliran laminar dan turbulen (profil hukum pangkat 1/7).

## Penyusun & Mata Kuliah
- **Anggota:** Niratih Khoirun Niswah, Oktavian Fasya Dwi Kurniawan
- **Mata Kuliah:** Fisika Terapan

## Isi Repositori
- `simulasi_pitot.py` — skrip utama simulasi numerik tabung Pitot statik dan penghasil grafik Python.
- `grafik_kecepatan_dp.png` — grafik kecepatan aliran terhadap beda tekanan ($\Delta p$).
- `grafik_profil_kecepatan.png` — grafik perbandingan profil kecepatan aliran laminar dan turbulen.
- `grafik_gnuplot_profil.png` — grafik profil kecepatan hasil ekspor Gnuplot.
- Laporan studi kasus (`.pdf`) — dokumentasi analisis dan pembahasan hasil simulasi.

## Kebutuhan Pustaka & Perangkat Lunak
- Python 3.12+ (`numpy`, `matplotlib`)
- Gnuplot 6.0+

## Cara Menjalankan
```powershell
python simulasi_pitot.py
```
