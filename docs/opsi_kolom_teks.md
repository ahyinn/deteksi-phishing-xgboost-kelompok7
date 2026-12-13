# Opsi Perlakuan Kolom Teks dan TLD (T1-C)

**Pembuat:** Aldi | **Pemeriksa:** Reksa
**Notebook sumber:** `notebooks/01_kolom_teks_aldi.ipynb`

> Semua poin di bawah adalah OPSI, bukan keputusan. Perlakuan kolom teks dan TLD menunggu arahan dosen (pertanyaan 2). Sementara memakai rencana awal proposal: model memakai kolom numerik saja.

## 1. Data dari notebook (hasil nyata)

| Kolom | Nilai unik | Catatan |
|---|---|---|
| URL | 235.370 | Hampir semua baris berbeda (425 URL muncul dua kali) |
| Domain | 220.086 | Hampir unik |
| TLD | 695 | Kardinalitas sedang |
| Title | 197.874 | Hampir unik; jumlah `Title` kosong: 0 |

`FILENAME` diabaikan sesuai keterangan UCI.

TLD terbanyak (jumlah baris): com 112.554; org 18.793; net 7.097; app 6.508; uk 6.395; co 5.422; io 4.201; de 3.996; ru 3.875; au 2.979.

Sepuluh TLD dengan baris Legitimate terbanyak (Phishing / Legitimate): com 43.769 / 68.785; org 2.269 / 16.524; uk 322 / 6.073; net 3.099 / 3.998; de 686 / 3.310; au 373 / 2.606; jp 137 / 2.082; edu 5 / 1.856; it 218 / 1.669; nl 191 / 1.536.

Angka ini menunjukkan sebaran saja. Jangan menyimpulkan TLD tertentu "aman" atau "berbahaya" dari tabel ini.

## 2. Opsi

### Opsi 1. Kolom teks tidak dipakai (rencana awal proposal)
- Kelebihan: sesuai rencana awal; tidak perlu preprocessing teks; risiko kebocoran kecil.
- Kekurangan: informasi `URL`, `Domain`, `Title`, `TLD` tidak dipakai langsung.
- Catatan: fitur numerik turunan dari URL dan Title sudah ada (misalnya `URLLength`, `NoOfSubDomain`, `URLTitleMatchScore`, `TLDLegitimateProb`).

### Opsi 2. TLD dikodekan sebagai kategori
- Kelebihan: informasi ekstensi domain tetap dipakai.
- Kekurangan: one-hot penuh menambah 695 kolom; kategori yang jarang muncul perlu dikelompokkan (misalnya N TLD teratas dan satu kategori "lainnya"). Pengodean apa pun harus dipelajari dari data latih saja.
- Catatan untuk dibahas: menurut catatan T1-E (makalah Prasad dan Chandra, 2024, Section 3.1.4), `TLDLegitimateProb` dihitung dari frekuensi TLD pada 10 juta URL legitimate, sehingga bisa sudah mewakili sebagian informasi TLD. Mengodekan TLD lagi mungkin berlebihan. Ini dugaan yang perlu dikonfirmasi ke dosen.

### Opsi 3. `URL`, `Domain`, `Title` diolah sebagai teks
- Kelebihan: memakai isi teks langsung.
- Kekurangan: nilainya hampir unik sehingga tidak cocok dikodekan sebagai kategori; butuh teknik pengolahan teks yang di luar rencana proyek; pekerjaan bertambah.
- Catatan: proposal membatasi proyek pada fitur yang tersedia di dataset, tetapi belum membahas pengolahan teks.

### Opsi 4. Opsi lain usulan kelompok
Diisi setelah diskusi kelompok dan arahan dosen.

## 3. Pemeriksaan oleh Reksa

- [x] Notebook dijalankan ulang, angka sama dengan tabel di atas.
- [x] Opsi ditulis sebagai opsi, bukan keputusan.
- [x] Angka di tabel cocok dengan keluaran notebook.

Tanggal pemeriksaan: 13 Desember 2026   Status: Lolos
