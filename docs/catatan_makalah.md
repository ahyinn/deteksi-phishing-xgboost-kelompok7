# Catatan Studi Pustaka Dataset PhiUSIIL dan Metrik

Sumber utama:

- Prasad, A., & Chandra, S. (2024). "PhiUSIIL: A diverse security profile
  empowered phishing URL detection framework based on similarity index and
  incremental learning." *Computers & Security*, 136, 103545.
  https://doi.org/10.1016/j.cose.2023.103545
- UCI Machine Learning Repository, dataset 967.
- Dokumentasi resmi scikit-learn, bagian Model Evaluation.

## Dataset

Makalah menjelaskan bahwa 235.795 baris terdiri dari 134.850 URL legitimate
(label 1) dan 100.945 URL phishing (label 0). Dataset memiliki 56 kolom:
FILENAME, 54 fitur, dan label. UCI mencatat tidak ada missing value.

## Fitur turunan

`CharContinuationRate` dan `URLTitleMatchScore` dihitung dari struktur string
URL dan isi tag title pada setiap baris, tanpa memakai label. `URLCharProb`
dan `TLDLegitimateProb` memakai tabel frekuensi dari korpus eksternal 10 juta
URL legitimate. Karena tabel acuan berasal dari korpus eksternal, fitur ini
perlu dicatat sebagai bahan analisis dan pertanyaan dosen.

## Metrik

Untuk proyek ini, Phishing (label 0) adalah kelas positif:

- Recall = TP / (TP + FN)
- Precision = TP / (TP + FP)
- F1 = 2 * Precision * Recall / (Precision + Recall)
- Accuracy = (TP + TN) / seluruh sampel
- ROC-AUC menggunakan peluang kelas 1 (Legitimate)

Contoh angka pada dokumen ini adalah ilustrasi, bukan hasil model.
