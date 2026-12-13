# Hasil Cek Awal Dataset (T1-B)

**Pembuat:** Lukmanul | **Pemeriksa:** Aldi
**Notebook sumber:** `notebooks/01_cek_awal_lukmanul.ipynb`
**Berkas data:** `PhiUSIIL_Phishing_URL_Dataset.csv`, 56.854.345 byte. SHA-256: `a236549cd369cd80bd478ff8e1779cbf44c58d5c3f79f7a51a1adbed7d06d1c6`
(Semua anggota harus mendapat hash yang sama. Cek dengan `sha256sum` atau `certutil -hashfile ... SHA256`.)

> Status: FINAL. Angka di bawah berasal dari keluaran notebook yang dijalankan ulang pada salinan CSV yang sama.

## 1. Nilai pembanding vs hasil notebook

| Pemeriksaan | Nilai pembanding (sumber) | Hasil notebook | Cocok? |
|---|---|---|---|
| Jumlah baris | 235.795 (UCI, menurut proposal) | 235.795 | Ya |
| Jumlah kolom | 56 (UCI, menurut proposal) | 56 | Ya |
| Label 1 (Legitimate) | 134.850 (UCI) | 134.850 | Ya |
| Label 0 (Phishing) | 100.945 (UCI) | 100.945 | Ya |
| Proporsi kelas | Legitimate 57,19%, Phishing 42,81% (dihitung dari angka UCI) | 57.19% dan 42.81% | Ya |
| Nilai kosong | Tidak ada (UCI) | 0 | Ya |
| Baris duplikat penuh | Belum diketahui (proposal) | 0 (FILENAME dikeluarkan) | Hasil baru |
| URL duplikat | Belum diketahui (proposal) | 425 | Hasil baru |
| URL unik | - | 235.370 | - |
| Kelompok URL berulang dengan label berbeda | - | 0 | - |

Tipe kolom: 41 integer dan 10 float (51 kolom numerik termasuk `label`, jadi 50 fitur numerik, sesuai proposal), dan 5 kolom teks (`FILENAME`, `URL`, `Domain`, `TLD`, `Title`).

## 2. Interpretasi (hanya yang terlihat dari angka)

- Ukuran, jumlah kelas, dan nilai kosong sama dengan keterangan UCI. Tidak ada selisih yang perlu dilaporkan.
- Tidak ada baris yang identik penuh. Namun ada 425 URL yang muncul lebih dari sekali. Total 850 baris terlibat (tiap URL berulang muncul dua kali). Semuanya berlabel 0 (Phishing) dan tidak ada URL dengan label bertentangan, jadi duplikat hanya terjadi di kelas Phishing (sekitar 0,84% dari 100.945 baris Phishing).
- Kolom `FILENAME` belum dihapus pada pemeriksaan ini.

## 3. Usulan untuk rapat keputusan Tahap 2 (bukan keputusan)

URL yang berulang bisa jatuh di data latih dan data uji sekaligus, sehingga hasil terlihat lebih bagus dari seharusnya. Karena semuanya berlabel Phishing, pengaruhnya paling terasa pada Recall kelas Phishing, yaitu metrik utama proyek. Pilihan yang dibahas bersama:
1. Menghapus URL duplikat (mempertahankan satu baris tiap URL) sebelum split, dengan alasan tertulis.
2. Tetap mempertahankan lalu memeriksa tumpang tindih URL antara data latih dan uji (K08).

Keputusan akhir dicatat di `docs/catatan_keputusan_preprocessing.md`.

## 4. Pemeriksaan oleh Aldi

- [x] Notebook dijalankan ulang di sesi baru, angka sama dengan tabel di atas.
- [x] Hash CSV yang Aldi pakai sama dengan hash di atas.
- [x] Tidak ada baris yang dihapus dan berkas di `data/raw/` tidak diubah.
- [x] Selisih dengan UCI (jika ada) tercatat.

Tanggal pemeriksaan: 13 Desember 2026   Status: Lolos
