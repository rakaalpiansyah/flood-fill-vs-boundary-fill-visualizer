# Perbandingan Flood Fill dan Boundary Fill

Proyek ini berisi implementasi visualisasi algoritma **area filling** menggunakan Python, NumPy, dan Matplotlib. Program menampilkan dua animasi berdampingan untuk membandingkan perilaku **Flood Fill** dan **Boundary Fill** pada area 2D yang memiliki bentuk tidak beraturan dan rintangan di dalamnya.

## Isi Program

File utama ada di [main.py](main.py).

Di dalam file tersebut terdapat:

- `AnimatedFilling.generate_test_grids()`
  - Membuat grid uji untuk Flood Fill dan Boundary Fill.
  - Grid dibentuk dari gabungan beberapa lingkaran agar area terlihat kompleks.
  - Ada dua lubang/rintangan di bagian dalam supaya perbedaan algoritma lebih terlihat.

- `AnimatedFilling.flood_fill_generator()`
  - Mengisi area berdasarkan warna awal (`old_color`).
  - Algoritma memakai pendekatan iteratif dengan stack, bukan rekursif.
  - Setiap beberapa langkah, fungsi mengirim salinan grid untuk keperluan animasi.

- `AnimatedFilling.boundary_fill_generator()`
  - Mengisi area sampai bertemu warna batas (`boundary_color`).
  - Juga memakai stack agar aman dari keterbatasan kedalaman rekursi.

- `run_side_by_side_animation()`
  - Menjalankan visualisasi dua plot berdampingan.
  - Plot kiri memperlihatkan hasil Flood Fill.
  - Plot kanan memperlihatkan hasil Boundary Fill.

## Cara Kerja Singkat

1. Program membuat dua grid uji.
2. Titik awal pengisian ditempatkan di area aman.
3. Flood Fill mengisi seluruh area dengan warna target selama nilai sel masih sama dengan warna awal.
4. Boundary Fill mengisi area selama sel belum menyentuh warna batas.
5. Matplotlib menampilkan proses pengisian secara animasi.

## Warna yang Dipakai
<img width="2878" height="1651" alt="image" src="https://github.com/user-attachments/assets/af3dc078-e36f-4a97-8560-e425bb71dbc0" />

- Putih: area kosong
- Abu-abu tua: batas atau rintangan
- Biru: area yang sudah diisi
- Biru muda: area lama sebelum diisi
- Hijau: titik awal pengisian

## Persyaratan

Dependensi yang dibutuhkan ada di [requirements.txt](requirements.txt):

- numpy
- matplotlib

## Instalasi

Disarankan memakai virtual environment.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Menjalankan Program

```bash
python main.py
```

Setelah dijalankan, akan muncul jendela Matplotlib berisi dua animasi perbandingan.

