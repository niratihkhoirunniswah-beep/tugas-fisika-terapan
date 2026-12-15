set terminal pngcairo size 800,500 enhanced font 'Arial,11'
set xrange [0:1]
set yrange [0:1.1]
set xlabel 'Posisi Radial Tak-Berdimensi xi = r/R'
set ylabel 'Kecepatan Ternormalisasi f(xi)'
set output 'C:/Users/HUAWEI/Downloads/gambar/grafik_gnuplot_profil.png'
plot (1 - x**2) title 'Laminar (1 - xi^2)' lw 2, (1 - x)**(1.0/7.0) title 'Turbulen 1/7 ((1 - xi)^(1/7))' lw 2
set output
set terminal qt