# Teori Logistic Regression

Logistic Regression adalah model klasifikasi linear yang memodelkan peluang
kelas melalui fungsi sigmoid. Untuk satu baris fitur, model menghitung kombinasi
linear `z = b0 + b1*x1 + ... + bn*xn`, kemudian mengubah `z` menjadi peluang
melalui `p = 1 / (1 + exp(-z))`.

Pada proyek ini, kelas positif adalah Phishing (label 0). Logistic Regression
dipakai sebagai baseline. Pipeline memuat `StandardScaler` sebelum classifier
agar scaler dipelajari hanya dari data latih pada tiap lipatan CV.

Parameter utama:

- `C`: kebalikan kekuatan regularisasi L2. Nilai kecil memberi regularisasi
  lebih kuat.
- `penalty`: L2 adalah bawaan scikit-learn pada konfigurasi proyek.
- `max_iter`: dinaikkan menjadi 1000 untuk memberi ruang konvergensi.

Kelebihan: mudah dijelaskan, cepat, dan memberikan baseline yang transparan.
Keterbatasan: hubungan linear antar fitur dan log-odds; pola non-linear atau
interaksi kompleks dapat kurang terwakili.

Sumber yang digunakan:

- Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). *Applied Logistic
  Regression* (3rd ed.). Wiley.
- scikit-learn developers. (n.d.). *LogisticRegression*. Dokumentasi resmi.
