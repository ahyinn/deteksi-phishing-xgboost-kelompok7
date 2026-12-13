# Catatan Keputusan Pra-pemrosesan

| No | Keputusan | Alasan | Bukti | Diputuskan oleh | Tanggal |
|---|---|---|---|---|---|
| 1 | Menghapus URL duplikat sebelum split, mempertahankan baris pertama tiap URL | Mencegah URL yang sama muncul di data latih dan uji | `notebooks/01_cek_awal_lukmanul.ipynb`, `notebooks/02b_korelasi_split_aldi.ipynb` | Aldi Saputra | 13 Desember 2026 |
| 2 | Menggunakan 80:20 stratified dengan `random_state=42` | Sesuai rencana proposal dan memastikan proporsi kelas sama | `src/common.py`, `notebooks/02b_korelasi_split_aldi.ipynb` | Aldi Saputra | 13 Desember 2026 |
| 3 | Tidak menghapus pencilan | Pencilan dihitung tetapi tidak ada alasan yang cukup untuk mengubah distribusi data | `notebooks/02b_korelasi_split_aldi.ipynb` | Kelompok 7 | 13 Desember 2026 |
| 4 | Menggunakan hanya kolom numerik untuk model | Menunggu arahan dosen untuk kolom teks dan TLD; rencana awal proposal memakai fitur numerik | `docs/opsi_kolom_teks.md`, `src/common.py` | Kelompok 7 (sementara) | 13 Desember 2026 |
| 5 | Standarisasi hanya di Pipeline Logistic Regression | Mencegah scaler belajar dari data uji atau seluruh data | `src/pipeline.py`, `notebooks/03a_logreg_fadhila.ipynb` | Kelompok 7 | 13 Desember 2026 |
| 6 | Menyimpan hasil cleaning terpisah sebagai `data/processed/clean.csv` | Memisahkan artefak cleaning dari data train/test dan memudahkan pemeriksaan Tahap 2 | `src/common.py` | Kelompok 7 | 13 Desember 2026 |

Keputusan 4 masih menunggu konfirmasi dosen. Jika dosen memberi arahan lain,
perubahan harus dicatat dan notebook dijalankan ulang.
