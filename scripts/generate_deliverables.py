from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import pandas as pd
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pptx import Presentation
from pptx.util import Inches, Pt
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
TABLES = REPORTS / "tables"


def metric_table():
    return pd.read_csv(TABLES / "perbandingan_model.csv").set_index("skenario")


def report_content():
    table = metric_table()
    best = table.loc["B_XGB_semua"]
    return [
        ("Halaman Judul", [
            "Deteksi Website Phishing Menggunakan XGBoost pada Dataset PhiUSIIL",
            "Kelompok 7 (Makloni), Kelas A",
            "Muhammad Fadhila Arifin; Lukmanul Hakim; Aldi Saputra;",
            "Reksa Chiara Ramadhan; Dzaky Ribal Faiz",
        ]),
        ("Pendahuluan", [
            "Penelitian ini membahas klasifikasi website phishing dan legitimate.",
            "Masalah utama adalah meminimalkan phishing yang lolos (FN) karena",
            "biaya kesalahannya lebih berbahaya daripada alarm palsu.",
            "Tujuan: membandingkan Logistic Regression dan XGBoost, menyetel",
            "hiperparameter, melakukan seleksi fitur, dan mengevaluasi pada data uji.",
        ]),
        ("Landasan Teori", [
            "XGBoost adalah gradient boosting berbasis pohon yang menambahkan pohon",
            "baru secara bertahap. Objective adalah loss ditambah penalti regularisasi.",
            "Logistic Regression memodelkan peluang melalui fungsi sigmoid dan",
            "dipakai sebagai baseline pembanding.",
        ]),
        ("Dataset", [
            "Dataset PhiUSIIL berisi 235.795 baris dan 56 kolom.",
            "Label 0 adalah Phishing dan label 1 adalah Legitimate.",
            "Dataset memiliki 134.850 Legitimate dan 100.945 Phishing.",
            "Tidak ada missing value pada pemeriksaan ulang.",
        ]),
        ("Eksplorasi Data", [
            "Terdapat 425 URL duplikat dan tidak ada baris duplikat penuh setelah",
            "FILENAME dikeluarkan. Duplikat URL dipertahankan satu kali sebelum split.",
            "Fitur turunan memiliki korelasi kuat terhadap label, terutama",
            "URLSimilarityIndex.",
        ]),
        ("Pra-pemrosesan", [
            "URL duplikat dihapus, lalu data dibagi 80:20 stratified.",
            "Random state ditetapkan 42 dan tidak diubah untuk mencari hasil bagus.",
            "Standarisasi dipakai hanya di Pipeline Logistic Regression.",
            "Kolom teks dan FILENAME tidak dipakai oleh model.",
        ]),
        ("Pemodelan", [
            "Skenario A: Logistic Regression semua fitur.",
            "Skenario B: XGBoost semua fitur.",
            "Skenario C: XGBoost 20 fitur terpilih.",
            "Skenario D: Logistic Regression 20 fitur terpilih.",
        ]),
        ("Tuning", [
            "Logistic Regression diuji C = 0.01, 0.1, 1, dan 10.",
            "XGBoost memakai RandomizedSearchCV dengan 20 kombinasi dan CV 5 lipatan.",
            "Parameter terbaik XGBoost: n_estimators 100, max_depth 3,",
            "learning_rate 0.1, subsample 1.0.",
        ]),
        ("Hasil", [
            f"XGBoost semua fitur: recall {best['recall_phishing']:.6f}, "
            f"precision {best['precision_phishing']:.6f}, "
            f"F1 {best['f1_phishing']:.6f}.",
            f"Confusion matrix: TP={int(best['TP'])}, FN={int(best['FN'])}, "
            f"FP={int(best['FP'])}, TN={int(best['TN'])}.",
            "Skenario C menghasilkan angka yang sama dengan XGBoost semua fitur.",
        ]),
        ("Analisis Kesalahan", [
            "XGBoost semua fitur menghasilkan satu FN dan nol FP pada data uji.",
            "FN adalah https://eildonrealestate.com/ yang aktualnya phishing",
            "tetapi diprediksi legitimate.",
            "Tidak ada FP pada hasil model utama.",
        ]),
        ("Keterbatasan", [
            "Eksperimen memakai satu split dan satu kali pelatihan.",
            "Performa sangat tinggi perlu ditafsirkan dengan hati-hati.",
            "Model menerima baris fitur dataset, bukan URL mentah.",
            "Penyetelan XGBoost memakai random search, bukan seluruh grid 54 kombinasi.",
        ]),
        ("Kesimpulan", [
            "XGBoost utama mencapai recall phishing mendekati 1.0 pada data uji.",
            "Seleksi 20 fitur tidak menurunkan metrik pada hasil yang tersedia.",
            "Kesimpulan final tetap dibatasi oleh satu split dan karakteristik dataset.",
        ]),
    ]


def create_pdf():
    path = REPORTS / "laporan_akhir.pdf"
    doc = SimpleDocTemplate(
        str(path),
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )
    styles = getSampleStyleSheet()
    story = []
    for index, (title, paragraphs) in enumerate(report_content()):
        story.append(Paragraph(title, styles["Heading1"]))
        for text in paragraphs:
            story.append(Paragraph(text, styles["BodyText"]))
            story.append(Spacer(1, 0.2 * cm))
        if index != len(report_content()) - 1:
            story.append(PageBreak())
    doc.build(story)


def create_docx():
    path = REPORTS / "laporan_akhir.docx"
    document = Document()
    document.add_heading("Deteksi Website Phishing Menggunakan XGBoost", 0)
    document.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for index, (title, paragraphs) in enumerate(report_content()):
        if index > 0:
            document.add_page_break()
        document.add_heading(title, level=1)
        for text in paragraphs:
            document.add_paragraph(text)
    document.save(path)


def create_proposal():
    path = REPORTS / "proposal_singkat.pdf"
    doc = SimpleDocTemplate(str(path), pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    proposal = [
        ("Proposal Singkat", [
            "Deteksi Website Phishing Menggunakan XGBoost pada Dataset PhiUSIIL",
            "Kelompok 7 (Makloni), Kelas A",
        ]),
        ("Rumusan Masalah", [
            "Bagaimana membangun model klasifikasi untuk membedakan website",
            "Phishing dan Legitimate dengan Recall kelas Phishing sebagai metrik utama?",
        ]),
        ("Metode", [
            "XGBoost dipakai sebagai metode utama dan Logistic Regression sebagai",
            "baseline. Data dibagi 80:20 stratified dengan random_state 42.",
        ]),
        ("Rencana Evaluasi", [
            "Metrik: Recall, Precision, F1, ROC-AUC, Accuracy, dan Confusion Matrix.",
            "Skenario A-D dibandingi pada data uji yang sama.",
        ]),
    ]
    for index, (title, paragraphs) in enumerate(proposal):
        story.append(Paragraph(title, styles["Heading1"]))
        for text in paragraphs:
            story.append(Paragraph(text, styles["BodyText"]))
        if index != len(proposal) - 1:
            story.append(PageBreak())
    doc.build(story)


def create_pptx():
    path = REPORTS / "presentasi_final.pptx"
    presentation = Presentation()
    presentation.slide_width = Inches(13.333)
    presentation.slide_height = Inches(7.5)
    for title, paragraphs in report_content():
        slide = presentation.slides.add_slide(presentation.slide_layouts[5])
        slide.shapes.title.text = title
        box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(11.3), Inches(5))
        frame = box.text_frame
        frame.word_wrap = True
        for index, text in enumerate(paragraphs):
            paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
            paragraph.text = text
            paragraph.font.size = Pt(24)
    presentation.save(path)


def create_stage1_pptx():
    path = REPORTS / "presentasi_tahap1.pptx"
    presentation = Presentation()
    slides = [
        ("Latar Belakang", "Phishing menimbulkan kerugian; deteksi otomatis diperlukan."),
        ("Rumusan Masalah", "Bagaimana membedakan Phishing dan Legitimate dengan Recall utama?"),
        ("Tujuan", "Membandingkan XGBoost dan Logistic Regression secara reproduksibel."),
        ("Dataset", "PhiUSIIL, 235.795 baris, 56 kolom."),
        ("Metode", "XGBoost utama; Logistic Regression baseline."),
        ("Evaluasi", "Recall Phishing sebagai metrik utama; Precision, F1, ROC-AUC, Accuracy."),
    ]
    for title, text in slides:
        slide = presentation.slides.add_slide(presentation.slide_layouts[5])
        slide.shapes.title.text = title
        box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(11), Inches(3))
        box.text_frame.text = text
    presentation.save(path)


def create_forms():
    (REPORTS / "lembar_pernyataan_ai.md").write_text(
        """# Lembar Pernyataan Penggunaan AI

Layanan: Copilot SDK in VS Code.
Bagian: implementasi kode, notebook, dokumentasi, laporan, dan slide.
Setiap anggota wajib memeriksa, memahami, dan menandatangani pernyataan ini.
""",
        encoding="utf-8",
    )
    (REPORTS / "lembar_kontribusi.md").write_text(
        """# Lembar Kontribusi Individu

| Anggota | Bagian | Persentase | Penilaian sejawat |
|---|---|---:|---|
| Muhammad Fadhila Arifin | Tahap 1, 3A, 4A, 5B | | |
| Lukmanul Hakim | Tahap 1B, 2A, 3C | | |
| Aldi Saputra | Tahap 1C, 2B, 3D | | |
| Reksa Chiara Ramadhan | Tahap 1D, 2D, 3B | | |
| Dzaky Ribal Faiz | Tahap 1E, 2E, 3E, 5A | | |

Persentase dan tanda tangan harus diisi oleh anggota.
""",
        encoding="utf-8",
    )
    (REPORTS / "naskah_demo.md").write_text(
        """# Naskah Demo

1. Jalankan `05_demo_dzaky.ipynb` dari awal.
2. Tunjukkan lima sampel data uji.
3. Jelaskan bahwa model menerima baris fitur, bukan URL mentah.
4. Tunjukkan satu FN pada URL `https://eildonrealestate.com/`.
5. Kaitkan hasil dengan Recall kelas Phishing.
""",
        encoding="utf-8",
    )


def create_zip():
    path = REPORTS / "PJBL_ML_A_Kelompok07_XGBoost.zip"
    include = [
        "README.md",
        "requirements.txt",
        "scripts",
        "src",
        "tests",
        "notebooks",
        "docs",
        "models",
        "reports/tables",
        "reports/figures",
        "reports/laporan_akhir.pdf",
        "reports/laporan_akhir.docx",
        "reports/presentasi_final.pptx",
        "reports/presentasi_tahap1.pptx",
        "reports/proposal_singkat.pdf",
        "reports/lembar_pernyataan_ai.md",
        "reports/lembar_kontribusi.md",
        "reports/naskah_demo.md",
    ]
    with ZipFile(path, "w", ZIP_DEFLATED) as archive:
        for item in include:
            source = ROOT / item
            if source.is_file():
                archive.write(source, item)
            elif source.is_dir():
                for file in source.rglob("*"):
                    if file.is_file():
                        archive.write(file, file.relative_to(ROOT).as_posix())


def main():
    REPORTS.mkdir(parents=True, exist_ok=True)
    create_pdf()
    create_docx()
    create_proposal()
    create_pptx()
    create_stage1_pptx()
    create_forms()
    create_zip()


if __name__ == "__main__":
    main()
