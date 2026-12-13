# Deteksi Website Phishing dengan XGBoost

## Kelompok 7

Proyek ini membangun dan membandingkan model klasifikasi untuk membedakan website **phishing** dan **legitimate** menggunakan dataset **PhiUSIIL Phishing URL Dataset**.

- Mata kuliah/kelas: Kelas A
- Model utama: XGBoost
- Model pembanding: Logistic Regression
- Metrik utama: Recall phishing
- Anggota:
  - Muhammad Fadhila Arifin
  - Lukmanul Hakim
  - Aldi Saputra
  - Reksa Chiara Ramadhan
  - Dzaky Ribal Faiz

> Label `0` berarti **Phishing** dan label `1` berarti **Legitimate**.

## Daftar isi

- [Tujuan proyek](#tujuan-proyek)
- [Ringkasan hasil](#ringkasan-hasil)
- [Dataset](#dataset)
- [Metodologi](#metodologi)
- [Struktur proyek](#struktur-proyek)
- [Persyaratan](#persyaratan)
- [Cara menjalankan](#cara-menjalankan)
- [Urutan notebook](#urutan-notebook)
- [Output proyek](#output-proyek)
- [Perintah bermanfaat](#perintah-bermanfaat)
- [Troubleshooting](#troubleshooting)
- [Batasan penelitian](#batasan-penelitian)

## Tujuan proyek

Tujuan proyek ini adalah:

1. Membandingkan Logistic Regression dan XGBoost untuk deteksi phishing.
2. Mengoptimalkan model dengan cross-validation.
3. Menentukan fitur paling penting dan mengevaluasi model dengan 20 fitur terpilih.
4. Meminimalkan **false negative**, yaitu phishing yang salah diprediksi sebagai legitimate.
5. Menyediakan notebook, model, tabel hasil, grafik, dan dokumentasi yang dapat direproduksi.

Recall phishing dipilih sebagai metrik utama karena biaya melewatkan website phishing dianggap lebih berbahaya daripada menghasilkan alarm palsu.

## Ringkasan hasil

Eksperimen membandingkan empat skenario pada data uji yang sama:

| Skenario | Model | Fitur |
| --- | --- | --- |
| A | Logistic Regression | Semua fitur numerik |
| B | XGBoost | Semua fitur numerik |
| C | XGBoost | 20 fitur terpilih |
| D | Logistic Regression | 20 fitur terpilih |

Hasil yang tersimpan di `reports/tables/perbandingan_model.csv` adalah:

| Skenario | Accuracy | Precision phishing | Recall phishing | F1 phishing | ROC-AUC |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 0.999936 | 1.000000 | 0.999851 | 0.999925 | 1.000000 |
| B | 0.999979 | 1.000000 | 0.999950 | 0.999975 | 1.000000 |
| C | 0.999979 | 1.000000 | 0.999950 | 0.999975 | 1.000000 |
| D | 0.999788 | 1.000000 | 0.999503 | 0.999751 | 1.000000 |

Confusion matrix pada data uji:

| Skenario | TP | FN | FP | TN |
| --- | ---: | ---: | ---: | ---: |
| A | 20.101 | 3 | 0 | 26.970 |
| B | 20.103 | 1 | 0 | 26.970 |
| C | 20.103 | 1 | 0 | 26.970 |
| D | 20.094 | 10 | 0 | 26.970 |

Pada tabel di atas:

- **TP**: phishing yang berhasil dikenali sebagai phishing.
- **FN**: phishing yang salah diprediksi sebagai legitimate.
- **FP**: legitimate yang salah diprediksi sebagai phishing.
- **TN**: legitimate yang berhasil dikenali sebagai legitimate.

Model utama adalah **XGBoost dengan semua fitur**. Model XGBoost dengan 20 fitur terpilih menghasilkan metrik yang sama pada hasil yang tersedia.

## Dataset

Dataset mentah harus berada di:

```text
data/raw/PhiUSIIL_Phishing_URL_Dataset.csv
```

Ringkasan dataset:

- Ukuran mentah: **235.795 baris dan 56 kolom**
- Label legitimate: **134.850 baris**
- Label phishing: **100.945 baris**
- Setelah menghapus URL duplikat dan kolom `FILENAME`: **235.370 baris dan 55 kolom**
- Fitur numerik yang dipakai model: **50 fitur**
- Kolom teks yang tidak dipakai model: `URL`, `Domain`, `TLD`, dan `Title`
- Kolom `FILENAME` dihapus karena bukan fitur perilaku URL.

Data dibagi menjadi:

| Data | Jumlah baris | Label phishing | Label legitimate |
| --- | ---: | ---: | ---: |
| Train | 188.296 | 80.416 | 107.880 |
| Test | 47.074 | 20.104 | 26.970 |

Pembagian menggunakan:

- Rasio train/test: **80:20**
- `stratify=y`
- `random_state=42`

Detail nama kolom dan penjelasan fitur tersedia di [docs/data_dictionary.csv](docs/data_dictionary.csv).

## Metodologi

### 1. Pemeriksaan dan cleaning

Notebook tahap awal memeriksa:

- Ukuran dataset dan tipe kolom
- Distribusi label
- Nilai kosong
- Baris duplikat
- URL duplikat
- Kolom teks dan TLD

Proses cleaning melakukan:

1. Menghapus URL duplikat dengan `keep="first"`.
2. Menghapus kolom `FILENAME`.
3. Memastikan tidak ada nilai kosong.
4. Memastikan label hanya bernilai `0` atau `1`.

### 2. Exploratory Data Analysis

Notebook `02_*` melakukan:

- Distribusi kelas
- Statistik deskriptif
- Analisis korelasi
- Analisis URL dan domain
- Analisis halaman website
- Analisis fitur turunan
- Pembagian train/test

Visualisasi hasil disimpan di `reports/figures/`.

### 3. Pembagian data

`src/common.py` membuat:

- `data/processed/clean.csv`
- `data/processed/train.csv`
- `data/processed/test.csv`

Pada proses pemodelan, `load_split()` hanya mengambil kolom numerik. Kolom teks tidak dimasukkan ke model.

### 4. Logistic Regression

Logistic Regression digunakan sebagai baseline. Pipeline berisi:

1. `StandardScaler`
2. `LogisticRegression`

GridSearchCV menguji nilai `C`:

```text
0.01, 0.1, 1, 10
```

Parameter dipilih berdasarkan recall phishing dengan 5-fold stratified cross-validation.

### 5. XGBoost

XGBoost digunakan sebagai model utama. RandomizedSearchCV menguji 20 kombinasi parameter dari ruang:

| Parameter | Nilai yang diuji |
| --- | --- |
| `n_estimators` | 100, 200, 300 |
| `max_depth` | 3, 5, 7 |
| `learning_rate` | 0.05, 0.1, 0.2 |
| `subsample` | 0.8, 1.0 |

Penyetelan menggunakan:

- 5-fold stratified cross-validation
- `random_state=42`
- Metrik utama: recall phishing
- Metrik pembanding: precision dan F1 phishing

### 6. Seleksi fitur

XGBoost digunakan untuk menghitung feature importance. Model kemudian diuji dengan:

- 10 fitur teratas
- 20 fitur teratas
- 30 fitur teratas

Pada hasil yang tersedia, 10, 20, dan 30 fitur menghasilkan nilai cross-validation yang sama. Proyek memilih **20 fitur** untuk keseimbangan antara sederhana dan informatif.

20 fitur terpilih adalah:

```text
URLSimilarityIndex
LineOfCode
IsHTTPS
NoOfSelfRef
NoOfExternalRef
NoOfImage
LargestLineLength
HasDescription
HasCopyrightInfo
NoOfJS
NoOfCSS
IsDomainIP
DomainLength
TLDLegitimateProb
URLCharProb
TLDLength
CharContinuationRate
URLLength
NoOfQMarkInURL
NoOfEqualsInURL
```

### 7. Evaluasi

Semua skenario dievaluasi pada data uji yang sama menggunakan:

- Accuracy
- Precision phishing
- Recall phishing
- F1 phishing
- ROC-AUC
- Confusion matrix

## Struktur proyek

```text
.
├── app.py                    # Halaman beranda Streamlit
├── data/
│   ├── raw/                  # Dataset mentah
│   └── processed/            # clean.csv, train.csv, test.csv
├── docs/                     # Catatan keputusan, teori, dan data dictionary
├── models/                   # Model .joblib hasil pelatihan
├── notebooks/                # Notebook eksperimen dan demo
├── pages/                    # Halaman Streamlit lainnya
├── reports/
│   ├── figures/              # Grafik dan confusion matrix
│   └── tables/               # Tabel hasil eksperimen
├── scripts/                  # Script pembantu
├── src/
│   ├── common.py             # Cleaning, split, dan loading data
│   ├── evaluate.py           # Fungsi evaluasi
│   └── pipeline.py           # Pelatihan, seleksi, dan analisis error
├── tests/                    # Unit test
├── utils.py                  # Fungsi bersama aplikasi Streamlit
├── .gitignore
├── requirements.txt
└── README.md
```

## Persyaratan

- Windows 10/11
- Python **3.11 atau lebih baru**
- PowerShell
- Koneksi internet untuk instalasi dependency
- Ruang penyimpanan yang cukup untuk dataset dan output notebook

Dependency utama berada di `requirements.txt`:

- pandas
- numpy
- scikit-learn
- xgboost
- matplotlib
- seaborn
- joblib
- jupyter
- streamlit

## Cara menjalankan

Semua perintah berikut dijalankan dari PowerShell.

### 1. Masuk ke folder proyek

```powershell
cd D:\ML\deteksi-phishing-xgboost-kelompok7
```

Jika lokasi proyek berbeda, sesuaikan path tersebut.

### 2. Buat virtual environment

```powershell
py -m venv .venv
```

Jika `py` tidak tersedia:

```powershell
python -m venv .venv
```

### 3. Aktifkan virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

Jika PowerShell memblokir script aktivasi:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Setelah aktif, prompt PowerShell akan menampilkan `(.venv)`.

### 4. Instal dependency

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Periksa instalasi:

```powershell
python --version
python -m pip check
```

### 5. Pastikan dataset tersedia

Pastikan file berikut ada:

```text
data/raw/PhiUSIIL_Phishing_URL_Dataset.csv
```

Dataset tidak dibuat oleh kode proyek. Jika file belum ada, letakkan dataset mentah pada path tersebut.

### 6. Jalankan Jupyter

```powershell
jupyter notebook
```

Browser akan membuka Jupyter. Buka folder `notebooks/`, lalu jalankan notebook sesuai urutan di bagian berikutnya.

Pada setiap notebook, pilih:

```text
Kernel > Restart & Run All
```

### 7. Alternatif menggunakan VS Code

1. Buka proyek:

   ```powershell
   code .
   ```

2. Buka salah satu file `.ipynb` di folder `notebooks`.
3. Pilih kernel Python dari `.venv`.
4. Jalankan semua cell dengan **Run All**.

Notebook memiliki pengecekan direktori kerja dan akan kembali ke akar repositori jika dijalankan dari folder `notebooks`.

### 8. Jalankan unit test

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```

### 9. Jalankan aplikasi Streamlit

```powershell
streamlit run app.py
```

Browser akan membuka aplikasi lokal. Menu di sidebar berisi halaman:

- **Beranda**: ringkasan proyek dan metrik XGBoost utama.
- **Prediksi**: prediksi manual atau upload CSV.
- **Perbandingan Model**: tabel, grafik, dan confusion matrix.
- **Analisis Data**: distribusi kelas, korelasi, EDA, dan statistik.
- **Analisis Kesalahan**: false negative dan false positive.
- **Tentang**: dataset, metode, fitur, dan batasan.

Pada halaman **Prediksi**:

- Pilih **XGBoost** atau **Logistic Regression** di sidebar.
- Gunakan tab **Prediksi manual** untuk mengisi 20 fitur.
- Gunakan tab **Upload CSV** untuk memprediksi banyak baris sekaligus.
- Unduh template CSV atau hasil prediksi dari tab upload.

CSV upload wajib memiliki 20 kolom fitur yang tercantum pada
`reports/tables/fitur_terpilih.csv`. Kolom tambahan seperti URL atau ID
tetap dipertahankan pada hasil.

## Urutan notebook

Jalankan notebook berikut dari atas ke bawah:

| Urutan | Notebook | Fungsi |
| ---: | --- | --- |
| 1 | `01_cek_awal_lukmanul.ipynb` | Pemeriksaan awal dataset |
| 2 | `01_kolom_teks_aldi.ipynb` | Analisis kolom teks dan TLD |
| 3 | `02a_eda_umum_lukmanul.ipynb` | EDA umum |
| 4 | `02b_korelasi_split_aldi.ipynb` | Korelasi, cleaning, dan split data |
| 5 | `02c_eda_url_fadhila.ipynb` | EDA URL |
| 6 | `02d_eda_halaman_reksa.ipynb` | EDA halaman website |
| 7 | `02e_eda_turunan_dzaky.ipynb` | EDA fitur turunan |
| 8 | `03a_logreg_fadhila.ipynb` | Pelatihan Logistic Regression |
| 9 | `03b_xgboost_reksa.ipynb` | Pelatihan dan tuning XGBoost |
| 10 | `03c_seleksi_fitur_lukmanul.ipynb` | Seleksi 20 fitur |
| 11 | `03d_skenario_d_aldi.ipynb` | Logistic Regression dengan fitur terpilih |
| 12 | `03e_evaluasi_dzaky.ipynb` | Evaluasi semua skenario |
| 13 | `05_demo_dzaky.ipynb` | Contoh prediksi model |

Notebook `02b_korelasi_split_aldi.ipynb` adalah titik awal yang wajib dijalankan sebelum notebook pelatihan. Notebook tersebut membuat `train.csv` dan `test.csv`.

## Output proyek

### Data

| File | Keterangan |
| --- | --- |
| `data/processed/clean.csv` | Dataset setelah URL duplikat dihapus dan `FILENAME` dibuang |
| `data/processed/train.csv` | Data training 80% |
| `data/processed/test.csv` | Data testing 20% |

### Model

| File | Keterangan |
| --- | --- |
| `models/logreg_best.joblib` | Logistic Regression terbaik |
| `models/xgb_best.joblib` | XGBoost terbaik |
| `models/logreg_selected.joblib` | Logistic Regression dengan 20 fitur |
| `models/xgb_selected.joblib` | XGBoost dengan 20 fitur |

### Tabel hasil

| File | Keterangan |
| --- | --- |
| `reports/tables/perbandingan_model.csv` | Metrik semua skenario |
| `reports/tables/tuning_logreg.csv` | Hasil GridSearchCV Logistic Regression |
| `reports/tables/tuning_xgb.csv` | Hasil RandomizedSearchCV XGBoost |
| `reports/tables/seleksi_fitur_cv.csv` | CV untuk 10, 20, dan 30 fitur |
| `reports/tables/fitur_terpilih.csv` | 20 fitur terpilih |
| `reports/tables/false_negative.csv` | Kasus phishing yang lolos |
| `reports/tables/false_positive.csv` | Kasus legitimate yang salah diberi alarm |
| `reports/tables/demo_samples.csv` | Contoh URL dan probabilitas prediksi |

### Visualisasi

Folder `reports/figures/` berisi:

- Distribusi kelas
- Korelasi fitur
- Grafik EDA
- Confusion matrix untuk skenario A-D

## Perintah bermanfaat

### Memeriksa struktur proyek

```powershell
Get-ChildItem -Recurse -File
```

### Menjalankan test tertentu

```powershell
python tests\test_common.py
python tests\test_evaluate.py
```

### Menonaktifkan virtual environment

```powershell
deactivate
```

### Menghapus virtual environment

Jika perlu membuat ulang environment:

```powershell
Remove-Item -Recurse -Force .venv
py -m venv .venv
```

Perintah penghapusan di atas hanya menghapus folder `.venv` pada akar proyek.

## Troubleshooting

### `ModuleNotFoundError`

Pastikan virtual environment aktif dan dependency telah dipasang:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### `Dataset tidak ditemukan`

Periksa nama dan lokasi file:

```text
data/raw/PhiUSIIL_Phishing_URL_Dataset.csv
```

Nama file harus tepat dan berada di dalam folder `data/raw`.

### `Jalankan create_split() terlebih dahulu`

Jalankan notebook `02b_korelasi_split_aldi.ipynb` hingga selesai. Notebook tersebut membuat `train.csv` dan `test.csv`.

### `No module named src`

Pastikan PowerShell berada pada akar repositori:

```powershell
cd D:\ML\deteksi-phishing-xgboost-kelompok7
```

Notebook juga berusaha otomatis pindah ke akar repositori jika dijalankan dari folder `notebooks`.

### Jupyter memakai Python yang salah

Di Jupyter:

```text
Kernel > Change kernel > Python (.venv)
```

Di VS Code, pilih interpreter:

```text
.venv\Scripts\python.exe
```

### Training terlalu lama

XGBoost menjalankan RandomizedSearchCV dengan 20 kombinasi dan 5-fold CV. Waktu dapat meningkat pada CPU dengan kemampuan terbatas. Jangan menjalankan ulang notebook training jika output model dan tabel sudah tersedia.

### PowerShell menolak aktivasi environment

Gunakan:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Batasan penelitian

- Eksperimen memakai satu pembagian train/test dan satu kali pelatihan.
- Hasil sangat tinggi perlu ditafsirkan dengan hati-hati.
- Model menerima baris fitur numerik, bukan URL mentah.
- Kolom teks `URL`, `Domain`, `TLD`, dan `Title` tidak digunakan.
- RandomizedSearchCV menguji 20 kombinasi, bukan seluruh kombinasi parameter.
- Validasi eksternal pada dataset atau lingkungan lain belum dilakukan.
- Kesimpulan dapat dipengaruhi oleh karakteristik khusus dataset PhiUSIIL.

## Catatan pengembangan

- Fungsi utama berada di `src/common.py`, `src/pipeline.py`, dan `src/evaluate.py`.
- Notebook dibuat untuk dijalankan dari akar repositori.
- Jangan mengubah `random_state` jika ingin mempertahankan hasil yang tersedia.
- Model dan laporan dihasilkan dari notebook; jalankan notebook secara berurutan untuk reproduksi penuh.
