# Teori XGBoost

**Penulis:** Reksa (T1-D) | **Pemeriksa:** Dzaky

**Sumber:**
1. Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *Proceedings of the 22nd ACM SIGKDD*, 785-794. https://doi.org/10.1145/2939672.2939785
2. XGBoost developers. (n.d.). *XGBoost parameters* (XGBoost documentation, versi 3.4.2). https://xgboost.readthedocs.io/en/stable/parameter.html
3. XGBoost developers. (n.d.). *Python API Reference: Scikit-Learn API (XGBClassifier)*. https://xgboost.readthedocs.io/en/latest/python/python_api.html
4. scikit-learn developers. (n.d.). *Importance of feature scaling*. https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html

---

## 1. Apa itu XGBoost?

XGBoost (*eXtreme Gradient Boosting*) adalah sistem *tree boosting* yang skalabel, yaitu metode pohon keputusan bertahap yang bisa berjalan cepat dan efisien di data besar (Chen & Guestrin, 2016, hlm. 785). Makalah menyebut *tree boosting* sebagai metode yang efektif dan banyak dipakai, dan XGBoost dipakai luas untuk mendapat hasil terbaik di berbagai kompetisi machine learning (hlm. 785).

Istilah lain untuk *gradient tree boosting* adalah *gradient boosting machine (GBM)* atau *gradient boosted regression tree (GBRT)* (hlm. 785, catatan kaki 1).

Di proyek ini XGBoost dipakai sebagai **metode utama** untuk mengklasifikasi website **Phishing vs Legitimate**.

---

## 2. Cara kerja

### 2.1 Banyak pohon dijumlahkan

XGBoost tidak memakai satu pohon besar, melainkan **K pohon kecil** yang hasilnya **dijumlahkan** (Persamaan 1, hlm. 786):

```
prediksi = pohon_1(x) + pohon_2(x) + ... + pohon_K(x)
```

Setiap pohon memberi **skor angka** di tiap daunnya, bukan langsung label kelas. Untuk satu data, kita lihat ia jatuh ke daun mana di tiap pohon, lalu skor-skornya dijumlahkan (hlm. 786).

**Contoh dari Gambar 1 makalah (hlm. 786):** satu contoh data mendapat skor +2 dari pohon 1 dan +0,9 dari pohon 2, sehingga totalnya 2,9. Contoh data lain mendapat -1 dan -0,9, sehingga totalnya -1,9. (Lihat gambarnya langsung untuk menentukan siapa yang masuk daun mana.)

**Dari skor jadi peluang:** objective `binary:logistic` menghasilkan **peluang** untuk klasifikasi biner, sedangkan `binary:logitraw` menghasilkan **skor sebelum transformasi logistik** (Dok. XGBoost 3.4.2, bagian Learning Task Parameters). Pada antarmuka scikit-learn yang dipakai kode K13, `XGBClassifier` memiliki objective bawaan `binary:logistic` (Dok. XGBoost, Python API Reference, bagian Scikit-Learn API). Jadi keluaran `predict_proba` berupa peluang.

### 2.2 Pohon ditambah satu per satu

Model dilatih secara **aditif**. Pada langkah ke-*t*, ditambahkan pohon baru *f_t* yang **paling memperbaiki** model sebelumnya (hlm. 786). Ini pendekatan *greedy* (pilih yang terbaik saat ini).

Intinya: **pohon baru fokus memperbaiki kesalahan dari pohon-pohon sebelumnya.**

Untuk menghitung "perbaikan" itu dipakai dua statistik dari fungsi loss (hlm. 786):
- **g_i** = turunan pertama (gradien): arah dan besar kesalahan data ke-i.
- **h_i** = turunan kedua: seberapa "melengkung" loss-nya.

Karena memakai turunan kedua, pendekatannya disebut **orde dua** (*second-order*), yang menurut makalah berasal dari Friedman et al. (hlm. 786).

### 2.3 Cara pohon dibangun (cara mencari split)

Makalah menjelaskan dua cara mencari titik pisah (*split*):
- **Exact greedy** (Algoritma 1, hlm. 787): mencoba semua kemungkinan titik pisah. Teliti, tetapi berat untuk data besar.
- **Approximate** (Algoritma 2, hlm. 787): hanya mencoba titik pisah kandidat yang diambil dari persentil nilai fitur.

Di dokumentasi, pilihan ini muncul sebagai parameter `tree_method`: `exact` (exact greedy, semua kandidat split), `approx` (pendekatan memakai quantile sketch dan histogram gradien), `hist` (versi histogram yang lebih cepat), dan `auto` yang **sama dengan `hist`** (Dok. XGBoost 3.4.2).

> Kode K13 tidak mengatur `tree_method`, jadi memakai bawaan. Di versi dokumentasi 3.4.2, bawaannya `auto` = `hist`. **Tulis versi XGBoost yang dipakai di laporan**, karena perilaku bawaan bisa berbeda antar versi.

---

## 3. Fungsi tujuan (objective)

### 3.1 Bentuk umum (Persamaan 2, hlm. 786)

```
L = (jumlah loss semua data) + (jumlah penalti semua pohon)

penalti satu pohon: Ω(f) = γT + ½ λ ||w||²
```

| Simbol | Arti sederhana | Parameter di kode (Dok. XGBoost 3.4.2) |
|---|---|---|
| l | Fungsi loss: selisih prediksi dengan label asli. Makalah menyebutnya *differentiable convex* (hlm. 786) | `objective` |
| T | Jumlah daun di sebuah pohon | Tidak ada parameter yang sama persis dengan T. Parameter terkait: `max_depth`, `max_leaves` (Dok. XGBoost 3.4.2). Hubungan T dengan kedua parameter ini **[ANALISIS KELOMPOK]** |
| w | Skor (bobot) di tiap daun | |
| γ (gamma) | "Hukuman" untuk tiap daun tambahan | `gamma` (alias `min_split_loss`), bawaan 0 |
| λ (lambda) | "Hukuman" untuk skor daun yang terlalu besar | `lambda` (alias `reg_lambda`), bawaan 1 |

Dokumentasi menyatakan γ dan λ di parameter itu **sama** dengan γ dan λ yang dijelaskan di tutorial *Introduction to Boosted Trees* (Dok. XGBoost 3.4.2). Jadi simbol di makalah bisa dihubungkan langsung ke parameter di kode.

**Cara membacanya:** model dinilai dari dua hal sekaligus, yaitu **seberapa akurat** (loss) dan **seberapa sederhana** (penalti). Pohon dengan banyak daun atau skor daun ekstrem dikenai penalti. Makalah menyebut penalti ini membantu menghaluskan bobot akhir agar tidak overfitting, dan model cenderung memilih fungsi yang sederhana tetapi prediktif (hlm. 786). Jika parameter regularisasi diset nol, objective kembali menjadi *gradient tree boosting* tradisional (hlm. 786).

Dokumentasi juga memuat `alpha` (alias `reg_alpha`, bawaan 0), yaitu regularisasi **L1** pada bobot (Dok. XGBoost 3.4.2). Penalti ini **tidak ada** di Persamaan 2 makalah, jadi jangan dicampur saat menjelaskan rumus.

### 3.2 Skor terbaik tiap daun (Persamaan 5, hlm. 787)

Jika bentuk pohon sudah tetap, skor optimal daun ke-j adalah:

```
w*_j = - (jumlah g di daun j) / (jumlah h di daun j + λ)
```

**Cara membacanya:** skor daun ditentukan oleh total gradien data di daun itu, dibagi total h ditambah λ. Semakin besar λ, penyebut makin besar, skor daun makin kecil. Ini menunjukkan langsung cara regularisasi bekerja. Dokumentasi sejalan: menaikkan `lambda` membuat model lebih konservatif (Dok. XGBoost 3.4.2).

### 3.3 Menilai split (Persamaan 6 dan 7, hlm. 787)

Pohon dibangun dari satu daun, lalu cabang ditambah satu per satu secara *greedy* (hlm. 787). Pengurangan loss saat sebuah split dilakukan:

```
L_split = ½ [ skorKiri + skorKanan - skorSebelumSplit ] - γ
```

(skor tiap bagian = (jumlah g)² / (jumlah h + λ))

**Cara membacanya:** jika setelah dipisah skor gabungan kiri-kanan lebih baik dari sebelum dipisah, lalu dikurangi "ongkos" γ, dan hasilnya masih positif, split itu bermanfaat. Cocok dengan dokumentasi: `gamma` adalah pengurangan loss minimum yang dibutuhkan untuk membuat partisi tambahan, dan makin besar gamma, algoritma makin konservatif (Dok. XGBoost 3.4.2).

> Untuk laporan, **cukup jelaskan Persamaan 1, 2, dan 5** yang bisa kamu jelaskan dengan lancar. Persamaan 6 dan 7 hanya jika benar-benar paham.

---

## 4. Dua teknik tambahan anti-overfitting (hlm. 787)

1. **Shrinkage (η, eta).** Skor pohon baru dikecilkan dengan faktor η di setiap langkah, mirip *learning rate*. Pengaruh tiap pohon dikurangi supaya ada ruang bagi pohon berikutnya memperbaiki model (hlm. 787).
2. **Column (feature) subsampling.** Tiap pohon hanya memakai sebagian fitur. Menurut umpan balik pengguna yang dikutip makalah, ini mencegah overfitting lebih baik daripada *row subsampling* biasa dan mempercepat komputasi paralel (hlm. 787).

---

## 5. Hiperparameter penting

Makalah memakai simbol matematis (η, γ, λ, T). Penjelasan nama parameter berikut dicocokkan dengan Dok. XGBoost 3.4.2 (halaman Parameters).

| Parameter (kode) | Arti | Efek | Bawaan / rentang | Hubungan dengan makalah | Status |
|---|---|---|---|---|---|
| `n_estimators` | Jumlah putaran boosting, setara jumlah pohon (K) | Makin banyak, model makin kuat tetapi bisa makin overfit | Bawaan tidak dicantumkan di sini |  K pada Persamaan 1 (hlm. 786) | Terverifikasi (Dok. XGBoost, Python API Reference; lihat catatan di bawah tabel) |
| `max_depth` | Kedalaman maksimum tiap pohon | Dokumentasi: menaikkannya membuat model lebih kompleks dan lebih mungkin overfit | 6; [0, ∞]; 0 = tanpa batas | Makalah memakainya di analisis kompleksitas waktu (hlm. 790) dan eksperimen: kedalaman 8 (hlm. 792) | Terverifikasi (Dok. XGBoost 3.4.2) |
| `learning_rate` | Pengecil kontribusi tiap pohon. Alias dari `eta` | Dokumentasi: mengecilkan bobot tiap langkah agar boosting lebih konservatif, mencegah overfitting | 0,3; [0, 1] | Sama dengan shrinkage η (hlm. 787); eksperimen makalah memakai 0,1 (hlm. 792) | Terverifikasi |
| `subsample` | Porsi **baris** data yang diambil acak sebelum membangun pohon | Dokumentasi: nilai 0,5 berarti separuh data diambil acak, dan ini mencegah overfitting. Pengambilan terjadi sekali di tiap iterasi boosting | 1; (0, 1] | Makalah hanya menyebut *row sub-sampling* "juga didukung" (hlm. 787) | Terverifikasi |
| `colsample_bytree` | Porsi **fitur** yang diambil tiap pohon | Pengambilan terjadi sekali untuk tiap pohon yang dibuat | 1; (0, 1] | Column subsampling (hlm. 787) | Terverifikasi |

**Catatan `n_estimators`:** parameter ini tidak ada di halaman Parameters karena merupakan parameter antarmuka scikit-learn (`XGBClassifier`). Dokumentasi Python API menyebutnya sebagai jumlah putaran boosting (*boosting rounds*), yang setara dengan jumlah pohon (Dok. XGBoost, Python API Reference). Hal ini sejalan dengan makalah, yang menambahkan satu pohon pada tiap langkah (hlm. 786).

**Catatan `colsample_*`:** ada tiga jenis, yaitu `colsample_bytree` (per pohon), `colsample_bylevel` (per tingkat kedalaman), dan `colsample_bynode` (per split). Ketiganya bekerja **kumulatif**. Contoh dari dokumentasi: ketiganya 0,5 dengan 64 fitur menyisakan 8 fitur untuk dipilih di setiap split (Dok. XGBoost 3.4.2).

**Yang tidak disetel di proyek ini (tulis di laporan):**
- Ruang pencarian tuning hanya `n_estimators`, `max_depth`, `learning_rate`, `subsample`.
- `colsample_bytree` **tidak disetel**, hanya dibahas di teori.
- Regularisasi `gamma`, `lambda`, `alpha`, serta `min_child_weight` (jumlah minimum bobot instance, hessian, yang dibutuhkan di sebuah anak node) dan `scale_pos_weight` (penyeimbang bobot kelas) memakai nilai bawaan.

**Parameter lain yang relevan dengan kode proyek:**
- `eval_metric="logloss"` pada K13: dokumentasi menyebut metrik bawaan untuk klasifikasi adalah `logloss` (negative log-likelihood) (Dok. XGBoost 3.4.2). Menurut dokumentasi, `eval_metric` adalah metrik untuk data validasi. Skor tuning proyek tetap Recall Phishing dari `SCORING`.

---

## 6. Kelebihan

Yang **didukung makalah**:

- **Ada regularisasi di objective**, jadi lebih tahan overfitting (hlm. 786).
- **Punya shrinkage dan column subsampling** sebagai pengaman tambahan (hlm. 787).
- **Menangani data jarang dan nilai hilang** lewat *sparsity-aware split finding*: tiap node punya "arah default" untuk nilai yang hilang, dan arah terbaik dipelajari dari data (hlm. 788-789).
- **Skalabel dan cepat.** Makalah menyatakan berjalan lebih dari sepuluh kali lebih cepat dari solusi populer lain di satu mesin dan bisa menangani miliaran data (hlm. 785). Pada Higgs-1M, XGBoost lebih dari 10x lebih cepat dari scikit-learn dengan AUC hampir sama (hlm. 792).
- **Hasil bagus di banyak kasus nyata**, misalnya dipakai di 17 dari 29 solusi juara Kaggle tahun 2015 (hlm. 785).

> Catatan relevansi: dataset PhiUSIIL **tidak punya missing value** menurut UCI, jadi penanganan nilai hilang kemungkinan kurang berperan. Kelompok tetap memeriksa sendiri.

---

## 7. Keterbatasan

Makalah **tidak punya bagian khusus keterbatasan**. Poin berikut dipisah berdasarkan sumbernya:

- **Dari makalah:** pada Higgs, column subsampling justru sedikit menurunkan performa (AUC 0,8304 menjadi 0,8245). Penulis menduga ini karena hanya sedikit fitur yang penting (hlm. 792). Tulis sebagai dugaan penulis.
- **Dari dokumentasi:** XGBoost memakan banyak memori saat melatih pohon yang dalam (Dok. XGBoost 3.4.2, deskripsi `max_depth`).
- **[ANALISIS KELOMPOK]** Hiperparameternya banyak, jadi hasil bergantung pada tuning.
- **[ANALISIS KELOMPOK]** Model ensemble berisi banyak pohon sehingga lebih sulit dijelaskan dibanding satu decision tree atau Logistic Regression.
- **[ANALISIS KELOMPOK]** Makalah menekankan skalabilitas di data sangat besar, sedangkan dataset proyek (sekitar 235 ribu baris) jauh lebih kecil. Keunggulan skalabilitas tidak otomatis menjadi keunggulan akurasi di sini.
- **Keterbatasan proyek (bukan teori):** hanya satu split dan satu kali pelatihan, jadi selisih kecil antarmodel belum tentu bermakna.

---

## 8. Asumsi

Makalah tidak mendaftar "asumsi" secara eksplisit seperti pada Logistic Regression. Yang bisa dirujuk:

- **Fungsi loss harus bisa diturunkan dan convex** (hlm. 786).
- Model berbentuk **jumlah pohon regresi (CART)** (hlm. 786).
- Karena tidak mungkin mencoba semua bentuk pohon, dipakai pendekatan **greedy** yang menambah cabang satu per satu (hlm. 787). **[ANALISIS KELOMPOK]** Akibatnya hasilnya tidak dijamin optimal secara global; makalah tidak menyatakan ini secara eksplisit.
- Model berbasis pohon "(hampir) tidak terpengaruh" oleh penskalaan fitur, sedangkan banyak algoritma lain, misalnya Logistic Regression tanpa penalti, membutuhkan fitur yang dinormalkan agar konvergensi lebih mudah (scikit-learn developers, n.d.). Ini mendasari keputusan proyek bahwa standarisasi hanya dipakai pada Logistic Regression. Kata "hampir" perlu ikut ditulis, jangan diganti "sama sekali tidak".

---

## 9. Rumus yang akan dipakai di laporan

Hanya rumus yang dipahami dan bisa dijelaskan saat tanya jawab.

| No | Rumus | Sumber | Siap dijelaskan? |
|---|---|---|---|
| 1 | Prediksi = jumlah K pohon (Persamaan 1) | hlm. 786 | [ ] |
| 2 | Objective = loss + penalti, Ω = γT + ½λ‖w‖² (Persamaan 2) | hlm. 786 | [ ] |
| 3 | Skor optimal daun w* (Persamaan 5) | hlm. 787 | [ ] |
| 4 | Pengurangan loss saat split (Persamaan 7) | hlm. 787 | [ ] (opsional) |

---

## 10. Daftar pustaka (format APA)

Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 785-794. https://doi.org/10.1145/2939672.2939785

XGBoost developers. (n.d.). *XGBoost parameters* [Dokumentasi, versi 3.4.2]. https://xgboost.readthedocs.io/en/stable/parameter.html

XGBoost developers. (n.d.). *Python API Reference: Scikit-Learn API (XGBClassifier)* [Dokumentasi]. https://xgboost.readthedocs.io/en/latest/python/python_api.html

scikit-learn developers. (n.d.). *Importance of feature scaling* [Dokumentasi]. https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html
