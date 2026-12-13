from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "reports" / "Panduan_Push_Per_Tahap_Kelompok7.docx"


def heading(document, text, level=1):
    paragraph = document.add_heading(text, level=level)
    paragraph.paragraph_format.keep_with_next = True


def add_bullet(document, text):
    paragraph = document.add_paragraph(style="List Bullet")
    paragraph.add_run(text)


def add_code(document, text):
    table = document.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    cell.text = text
    run = cell.paragraphs[0].runs[0]
    run.font.name = "Consolas"
    run.font.size = Pt(9)


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    document = Document()
    document.sections[0].top_margin = Inches(0.7)
    document.sections[0].bottom_margin = Inches(0.7)
    document.sections[0].left_margin = Inches(0.7)
    document.sections[0].right_margin = Inches(0.7)

    title = document.add_heading("Panduan Push Per Tahap", 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub = document.add_paragraph("Kelompok 7 - Deteksi Phishing dengan XGBoost")
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    document.add_paragraph(
        "Dokumen ini menjelaskan file yang harus dipush oleh tiap anggota, "
        "urutan pull/push, branch, commit, dan pemeriksaan pull request."
    )

    heading(document, "1. Aturan penting")
    add_bullet(document, "Jangan push langsung ke branch main.")
    add_bullet(document, "Satu kartu tugas memakai satu branch.")
    add_bullet(document, "Sebelum mulai, lakukan pull dari main.")
    add_bullet(document, "Gunakan git add hanya untuk file kartu tugas, jangan git add .")
    add_bullet(document, "Jangan push data/raw/*.csv, kunci API, kata sandi, atau data pribadi.")
    add_bullet(document, "Jika file lebih dari 100 MB, jangan commit; tulis cara mengunduh di README.")
    add_bullet(document, "Setelah push, buka pull request dan minta pemeriksa menjalankan ulang.")

    heading(document, "2. Perintah awal untuk semua anggota")
    add_code(
        document,
        "git fetch origin\n"
        "git switch main\n"
        "git pull origin main\n"
        "git switch -c t1-b-lukmanul",
    )
    document.add_paragraph(
        "Ganti nama branch sesuai kartu tugas. Jika branch sudah ada, gunakan "
        "git switch nama-branch, lalu tarik perubahan terbaru dari main."
    )

    heading(document, "3. Urutan push per tahap")

    table = document.add_table(rows=1, cols=5)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    headers = ["Tahap", "Anggota / kartu", "Branch", "File yang dipush", "Pemeriksa"]
    for index, text in enumerate(headers):
        table.cell(0, index).text = text
        table.cell(0, index).paragraphs[0].runs[0].bold = True

    rows = [
        ("1", "Fadhila - T1-A", "t1-a-fadhila",
         "README.md; .gitignore; requirements.txt; docs/catatan_konsultasi.md",
         "Lukmanul"),
        ("1", "Lukmanul - T1-B", "t1-b-lukmanul",
         "notebooks/01_cek_awal_lukmanul.ipynb; docs/hasil_cek_awal.md",
         "Aldi"),
        ("1", "Aldi - T1-C", "t1-c-aldi",
         "notebooks/01_kolom_teks_aldi.ipynb; docs/opsi_kolom_teks.md; docs/data_dictionary.csv",
         "Reksa"),
        ("1", "Reksa - T1-D", "t1-d-reksa",
         "docs/teori_xgboost.md; docs/pencocokan_klaim_xgboost.md; slide metode",
         "Dzaky"),
        ("1", "Dzaky - T1-E", "t1-e-dzaky",
         "docs/catatan_makalah.md; slide evaluasi",
         "Fadhila"),
        ("2", "Lukmanul - T2-A", "t2-a-lukmanul",
         "notebooks/02a_eda_umum_lukmanul.ipynb; reports/figures/distribusi_kelas.png; reports/tables/statistik_deskriptif.csv",
         "Reksa"),
        ("2", "Aldi - T2-B", "t2-b-aldi",
         "notebooks/02b_korelasi_split_aldi.ipynb; docs/catatan_keputusan_preprocessing.md; src/common.py; data/processed/train.csv; data/processed/test.csv",
         "Dzaky"),
        ("2", "Fadhila - T2-C", "t2-c-fadhila",
         "notebooks/02c_eda_url_fadhila.ipynb; reports/figures/eda_*.png; baris kamus URL",
         "Aldi"),
        ("2", "Reksa - T2-D", "t2-d-reksa",
         "notebooks/02d_eda_halaman_reksa.ipynb; reports/figures/eda_*.png; baris kamus halaman",
         "Fadhila"),
        ("2", "Dzaky - T2-E", "t2-e-dzaky",
         "notebooks/02e_eda_turunan_dzaky.ipynb; src/evaluate.py; tests/test_evaluate.py; baris kamus turunan",
         "Lukmanul"),
        ("3", "Fadhila - T3-A", "t3-a-fadhila",
         "notebooks/03a_logreg_fadhila.ipynb; models/logreg_best.joblib; reports/tables/tuning_logreg.csv",
         "Reksa"),
        ("3", "Reksa - T3-B", "t3-b-reksa",
         "notebooks/03b_xgboost_reksa.ipynb; models/xgb_best.joblib; reports/tables/tuning_xgb.csv",
         "Fadhila"),
        ("3", "Lukmanul - T3-C", "t3-c-lukmanul",
         "notebooks/03c_seleksi_fitur_lukmanul.ipynb; reports/tables/fitur_terpilih.csv; models/xgb_selected.joblib",
         "Aldi"),
        ("3", "Aldi - T3-D", "t3-d-aldi",
         "notebooks/03d_skenario_d_aldi.ipynb; models/logreg_selected.joblib",
         "Dzaky"),
        ("3", "Dzaky - T3-E", "t3-e-dzaky",
         "notebooks/03e_evaluasi_dzaky.ipynb; reports/tables/perbandingan_model.csv; reports/figures/cm_*.png",
         "Lukmanul"),
        ("4", "Fadhila - T4-A", "t4-a-fadhila",
         "bagian pendahuluan; docs/pembagian_tugas.md; laporan gabungan",
         "Reksa"),
        ("4", "Reksa - T4-B", "t4-b-reksa",
         "bagian teori XGBoost; hasil tuning",
         "Fadhila"),
        ("4", "Lukmanul - T4-C", "t4-c-lukmanul",
         "bagian deskripsi data/EDA; lampiran data dictionary",
         "Dzaky"),
        ("4", "Aldi - T4-D", "t4-d-aldi",
         "bagian metodologi; README.md; requirements.txt",
         "Lukmanul"),
        ("4", "Dzaky - T4-E", "t4-e-dzaky",
         "bagian hasil/pembahasan; tabel FN/FP; keterbatasan",
         "Aldi"),
        ("5", "Dzaky - T5-A", "t5-a-dzaky",
         "notebooks/05_demo_dzaky.ipynb; reports/naskah_demo.md",
         "Reksa"),
        ("5", "Fadhila - T5-B", "t5-b-fadhila",
         "reports/PJBL_ML_A_Kelompok07_XGBoost.zip; bukti unggah",
         "Aldi"),
        ("5", "Fadhila - T5-C", "t5-c-fadhila",
         "reports/lembar_pernyataan_ai.md; reports/lembar_kontribusi.md",
         "Lukmanul"),
        ("5", "Semua - T5-D", "t5-d-semua",
         "slide final; catatan gladi; hasil latihan",
         "Aldi"),
    ]

    for row in rows:
        cells = table.add_row().cells
        for index, text in enumerate(row):
            cells[index].text = text

    heading(document, "4. Contoh push kartu T1-B")
    add_code(
        document,
        "git switch t1-b-lukmanul\n"
        "git pull origin main\n"
        "git status\n"
        "git add notebooks/01_cek_awal_lukmanul.ipynb\n"
        "git add docs/hasil_cek_awal.md\n"
        "git commit -m \"feat(t1-b): tambah cek awal dataset\"\n"
        "git push -u origin t1-b-lukmanul",
    )
    document.add_paragraph(
        "Jika git pull origin main menghasilkan konflik, jangan hapus perubahan "
        "teman. Buka file konflik, pilih bagian yang benar, lalu jalankan "
        "git add file_yang_sudah_diperbaiki dan commit."
    )

    heading(document, "5. Cara memperbarui branch sebelum push")
    add_code(
        document,
        "git switch t1-b-lukmanul\n"
        "git fetch origin\n"
        "git pull origin main\n"
        "git status",
    )
    document.add_paragraph(
        "Perintah pull origin main menggabungkan perubahan terbaru main ke branch "
        "kartu tugas. Setelah selesai, jalankan ulang notebook sebelum push."
    )

    heading(document, "6. Setelah push")
    add_bullet(document, "Buka GitHub dan buat Pull Request dari branch kartu tugas ke main.")
    add_bullet(document, "Isi judul dengan nama kartu, misalnya T1-B - Cek Awal Dataset.")
    add_bullet(document, "Cantumkan file yang diubah dan hasil pengujian.")
    add_bullet(document, "Pemeriksa menjalankan ulang notebook dari awal.")
    add_bullet(document, "Pemeriksa mencatat hasil di docs/log_pemeriksaan.md.")
    add_bullet(document, "Branch hanya digabung ke main setelah status Lolos.")

    heading(document, "7. File yang tidak boleh dipush")
    add_bullet(document, "data/raw/*.csv, karena dataset besar dan harus diunduh dari UCI.")
    add_bullet(document, ".ipynb_checkpoints/, __pycache__/, .venv/, venv/, .env")
    add_bullet(document, "Kunci API, kata sandi, token, atau data pribadi.")
    add_bullet(document, "File sementara atau hasil yang belum dijalankan.")

    heading(document, "8. Catatan untuk branch yang sudah berisi semua perubahan")
    document.add_paragraph(
        "Branch saat ini bernama t1-a-fadhila dan berisi banyak perubahan dari "
        "Tahap 1 sampai 5. Jangan push semua perubahan tersebut dengan satu commit. "
        "Pisahkan per kartu tugas: buat branch baru dari main, lalu pindahkan hanya "
        "file milik kartu tersebut. Untuk setiap kartu, buat satu commit terpisah "
        "dan satu pull request."
    )

    document.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
