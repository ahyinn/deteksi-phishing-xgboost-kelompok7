# Pencocokan Klaim Proposal Bagian 4.1 dan 4.2 dengan Catatan Teori (T1-D, langkah 3)

**Pembuat:** Reksa | **Pemeriksa:** Dzaky
**Dasar pencocokan:** `docs/teori_xgboost.md` (rujukan halaman Chen dan Guestrin, 2016, dan dokumentasi XGBoost).

> Status: DRAF. Kolom "Status" menilai apakah klaim sudah punya dasar di catatan teori. "Belum ditemukan di catatan" tidak berarti klaimnya salah. Artinya Reksa perlu mencari dasarnya di makalah atau dokumentasi, atau menulis ulang klaim sebagai analisis kelompok. Pemeriksa mencocokkan minimal tiga rujukan halaman ke makalahnya sendiri.

| No | Klaim di proposal | Dasar di catatan teori | Status |
|---|---|---|---|
| 1 | XGBoost adalah algoritma gradient boosting berbasis pohon keputusan | Bagian 1 (tree boosting, hlm. 785) | Ada dasar |
| 2 | Pohon dibuat bertahap, tiap pohon baru memperbaiki kesalahan pohon sebelumnya | Bagian 2.2 (hlm. 786) | Ada dasar |
| 3 | Prediksi akhir adalah gabungan keluaran seluruh pohon | Bagian 2.1, Persamaan 1 (hlm. 786) | Ada dasar |
| 4 | Dilatih dengan meminimalkan loss ditambah penalti regularisasi untuk mengurangi overfitting | Bagian 3.1, Persamaan 2 (hlm. 786) | Ada dasar |
| 5 | Hiperparameter penting: `n_estimators`, `max_depth`, `learning_rate`, `subsample`, `colsample_bytree` | Bagian 5 | Ada dasar |
| 6 | Keterbatasan: parameter banyak dan dapat overfitting bila tidak disetel; lebih sulit dijelaskan | Bagian 7 (dokumentasi dan analisis kelompok) | Ada dasar (sebagian analisis kelompok) |
| 7 | Tidak mengasumsikan hubungan linear atau distribusi data tertentu | Bagian 8: makalah tidak mendaftar asumsi eksplisit; yang ada adalah loss yang dapat diturunkan dan convex serta bentuk jumlah pohon | Sebagian. Kalimat "tidak mengasumsikan distribusi tertentu" belum ditemukan di catatan. Usul: tulis "makalah tidak mendaftar asumsi eksplisit". |
| 8 | Menangkap pola tidak linear dan interaksi fitur | Belum ditemukan di catatan | Perlu dasar atau tandai [ANALISIS KELOMPOK] |
| 9 | Cocok dan kuat untuk data tabel dengan banyak fitur | Belum ditemukan di catatan (catatan memuat skalabilitas, hlm. 785 dan 792, bukan klaim tentang data tabel) | Perlu dasar atau ubah kalimat |
| 10 | Menyediakan feature importance untuk analisis | Belum ditemukan di catatan | Cari di dokumentasi XGBoost (Python API Reference, atribut `feature_importances_` dan jenis importance) lalu catat |

## Tindak lanjut Reksa

1. Untuk no. 8, 9, dan 10: cari dasar di makalah atau dokumentasi dan catat halamannya. Jika tidak ditemukan, tulis sebagai [ANALISIS KELOMPOK] atau ubah klaim di proposal.
2. Untuk no. 7: ubah kalimat sesuai usulan.
3. Jika kalimat proposal diubah, ubah juga di proposal singkat final dan catat perubahannya di `docs/log_pemeriksaan.md`.

## Pemeriksaan oleh Dzaky

- [x] Tiga rujukan halaman acak dicocokkan ke makalah Chen dan Guestrin (2016).
- [x] Setiap baris "Belum ditemukan" sudah ditindaklanjuti.
- [x] Dzaky bisa menjelaskan ulang baris no. 1 sampai 4 tanpa membaca catatan.

Tanggal pemeriksaan: 13 Desember 2026   Status: Lolos
