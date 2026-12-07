# -*- coding: utf-8 -*-
"""Membangun CV PDF satu halaman.

    pip install reportlab
    python build_cv.py

Nomor HP sengaja tidak dimasukkan: berkas ini publik di GitHub, dan nomor yang
terpampang di repo publik cepat dipanen bot. Untuk rekruter, nomor tetap ada di
versi lokal dan di LinkedIn.

Font: memakai font sistem Windows kalau ada (Calibri/Segoe UI/Arial). Di sistem
lain otomatis jatuh ke Helvetica bawaan reportlab.
"""
import os
import pathlib

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, HRFlowable, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle)

HERE = pathlib.Path(__file__).resolve().parent
OUT = str(HERE / "CV_Dzaky_Afandi_Tsaqif.pdf")

NAVY = colors.HexColor("#12324F")
ACCENT = colors.HexColor("#1F6F8B")
GREY = colors.HexColor("#4A4A4A")
LIGHT = colors.HexColor("#B9C4CC")


def reg(name, *filenames):
    for filename in filenames:
        path = pathlib.Path(r"C:\Windows\Fonts") / filename
        if path.exists():
            pdfmetrics.registerFont(TTFont(name, str(path)))
            return True
    return False


BASE = ("CV" if reg("CV", "calibri.ttf", "segoeui.ttf", "arial.ttf", "DejaVuSans.ttf")
        else "Helvetica")
BOLD = ("CV-B" if reg("CV-B", "calibrib.ttf", "segoeuib.ttf", "arialbd.ttf",
                      "DejaVuSans-Bold.ttf")
        else "Helvetica-Bold")

S = {}
S["name"] = ParagraphStyle("name", fontName="CV-B", fontSize=19, leading=21,
                           textColor=NAVY, spaceAfter=1)
S["role"] = ParagraphStyle("role", fontName="CV-B", fontSize=10.2, leading=13,
                           textColor=ACCENT, spaceAfter=2)
S["contact"] = ParagraphStyle("contact", fontName="CV", fontSize=8.5, leading=11,
                              textColor=GREY)
S["h"] = ParagraphStyle("h", fontName="CV-B", fontSize=9.2, leading=11,
                        textColor=NAVY, spaceBefore=7, spaceAfter=0)
S["body"] = ParagraphStyle("body", fontName="CV", fontSize=8.9, leading=11.4,
                           textColor=GREY, alignment=TA_LEFT)
S["bullet"] = ParagraphStyle("bullet", parent=S["body"], leftIndent=9, bulletIndent=0,
                             spaceAfter=0.6)
S["job"] = ParagraphStyle("job", fontName="CV-B", fontSize=9.0, leading=11.2,
                          textColor=colors.HexColor("#222222"), spaceBefore=3)
S["meta"] = ParagraphStyle("meta", fontName="CV", fontSize=8.4, leading=10.4,
                           textColor=ACCENT)


def section(title):
    return [Spacer(1, 3),
            Paragraph(title.upper(), S["h"]),
            HRFlowable(width="100%", thickness=0.7, color=LIGHT,
                       spaceBefore=2, spaceAfter=4)]


def bullets(items):
    return [Paragraph(t, S["bullet"], bulletText="\u2022") for t in items]


def entry(title, meta, detail, with_bullets):
    flow = [Paragraph(
        f"{title} <font name='CV' size='8.4' color='#7A7A7A'>&nbsp;&nbsp;|&nbsp;&nbsp;{meta}</font>",
        S["job"])]
    flow += bullets(detail) if with_bullets else [Paragraph(detail, S["body"])]
    return flow


story = []
story.append(Paragraph("DZAKY AFANDI TSAQIF", S["name"]))
story.append(Paragraph(
    "S1 Teknik Informatika &mdash; Universitas Brawijaya&nbsp;&nbsp;|&nbsp;&nbsp;IPK 3.93/4.00",
    S["role"]))
story.append(Paragraph(
    "Malang, Indonesia&nbsp;&nbsp;&bull;&nbsp;&nbsp;dzakyafandi03@gmail.com"
    "<br/>github.com/jackyjeky&nbsp;&nbsp;&bull;&nbsp;&nbsp;"
    "linkedin.com/in/dzaky-afandi-tsaqif-566b73377",
    S["contact"]))
story.append(Spacer(1, 2))
story.append(HRFlowable(width="100%", thickness=1.4, color=NAVY, spaceBefore=3, spaceAfter=1))

story += section("Profil")
story.append(Paragraph(
    "Mahasiswa Teknik Informatika Universitas Brawijaya (IPK 3.93) yang berfokus pada sistem "
    "embedded/IoT dan pengembangan web. Membangun kontroler AC dan TV berbasis ESP8266 yang dipakai "
    "sehari-hari di jaringan tempat tinggal (REST API, OTA, otomasi kehadiran), serta KosMate &mdash; "
    "platform layanan anak kos yang menjadi dasar proposal Business Plan Hology. Terlibat dalam 10+ "
    "kepanitiaan sejak SMA pada peran logistik, desain, dan operasional acara.",
    S["body"]))

story += section("Pendidikan")
story += entry("Universitas Brawijaya &mdash; S1 Teknik Informatika",
               "Malang, Jawa Timur &nbsp;|&nbsp; Agustus 2025 &ndash; sekarang",
               "IPK 3.93/4.00 (semester 3). Minat: sistem embedded, Internet of Things, "
               "dan rekayasa perangkat lunak.",
               False)

story += section("Proyek Teknis")
story += entry("Jarvis &mdash; Kontroler AC &amp; TV melalui Wi-Fi (ESP8266)",
               "Proyek mandiri &nbsp;|&nbsp; 2026",
               ["Menulis firmware 1.600+ baris (C++/Arduino) untuk NodeMCU ESP8266 dengan web UI dan "
                "REST API guna mengendalikan AC dan TV dari jaringan lokal.",
                "Mengontrol AC Polytron memakai protokol IR Whirlpool dan TV TCL memakai raw IR timing "
                "hasil dekripsi remote; sebelumnya menguji empat protokol AC lain (TCL112, Kelon, Midea, "
                "Gree). State disimpan di EEPROM dan frame tidak valid ditolak sebelum dikirim.",
                "Menambahkan OTA update tanpa kabel, API key, presence detection (ping ponsel &rarr; "
                "AC/TV), serta CCTV yang hanya aktif saat rumah kosong.",
                "Stack: C++/Arduino, ESP8266, IRremoteESP8266, ArduinoJson, HTTP/REST, Python, Termux/ADB."],
               True)

story += entry("KosMate &mdash; Platform Layanan Anak Kos",
               "Tugas mata kuliah &nbsp;|&nbsp; dasar proposal Hology 2026",
               ["Membangun prototipe web (HTML/CSS/JS) dengan 6 kategori layanan, 11 penyedia contoh, "
                "pencarian, filter harga/radius/rating, dan perbandingan hingga 3 pilihan.",
                "Menyusun alur end-to-end: katalog &rarr; detail &rarr; checkout &rarr; riwayat pesanan "
                "&rarr; chat &rarr; \u201cRencanaku\u201d (CRUD + ekspor CSV), dengan state persisten di "
                "localStorage dan deploy otomatis ke GitHub Pages."],
               True)

story += entry("Klasifikasi Data dengan Python",
               "Tugas kuliah &nbsp;|&nbsp; 2026",
               "Implementasi Naive Bayes dan K-Nearest Neighbors pada dataset Iris beserta laporan "
               "evaluasi; eksplorasi anotasi dataset plat nomor untuk pipeline YOLOv7.",
               False)

story += section("Pengalaman Organisasi")
story += entry("Ketua Divisi Logistik &mdash; Mission College TemanKita",
               "Nov 2025 &ndash; Jan 2026",
               "Menyusun kebutuhan perlengkapan dan mengoordinasikan distribusi logistik selama "
               "rangkaian acara.", False)
story += entry("Wakil Ketua &mdash; Expo Robotik SMA", "Nov 2025 &ndash; Jan 2026",
               "Mengoordinasikan pameran tahunan ekstrakurikuler robotik: pembagian tim, rundown, "
               "dan koordinasi peserta.", False)
story += entry("Koordinator Divisi Desain &amp; Media &mdash; BSAC (Brawijaya Student Athletics "
               "Championship)", "2026",
               "Memimpin produksi materi visual dan kebutuhan desain acara.", False)
story += entry("Staf &mdash; Artropolis (BEM FILKOM), BUFEST (HMDTIF FILKOM), BNEC Brawijaya Esport",
               "2026",
               "Operasional acara, pengelolaan perlengkapan dan audio, serta produksi aset visual "
               "(feed media sosial, spanduk, ID card).", False)
story += entry("Anggota &mdash; PTM UB (Persatuan Tenis Meja)", "2026 &ndash; sekarang",
               "Mengikuti latihan rutin; sebelumnya memimpin komunitas tenis meja di SMA dan "
               "menghubungkan siswa dengan kompetisi.", False)

story += section("Prestasi")
rows = [[Paragraph(f"<b>{a}</b>", S["body"]), Paragraph(b, S["body"])] for a, b in [
    ("Finalis Business Plan Hology 2026", "KosMate &mdash; platform layanan anak kos"),
    ("Finalis OSN Fisika Tingkat Provinsi", "2023"),
    ("Finalis KSM Fisika Tingkat Provinsi", "2022"),
    ("Peserta Program Pengabdian kepada Masyarakat", ""),
]]
t = Table(rows, colWidths=[95 * mm, 80 * mm])
t.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ("RIGHTPADDING", (0, 0), (-1, -1), 0),
    ("TOPPADDING", (0, 0), (-1, -1), 0.6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 0.6),
]))
story.append(t)

story += section("Keahlian")
for line in [
    "<b>Pemrograman:</b> C++ (Arduino/ESP8266), Python, JavaScript, HTML/CSS",
    "<b>Embedded &amp; IoT:</b> ESP8266, IRremoteESP8266, sensor/aktuator, OTA, REST API, EEPROM",
    "<b>Tools:</b> Git/GitHub, Arduino IDE, VS Code, Figma, Canva, Microsoft Office",
    "<b>Lainnya:</b> manajemen logistik, koordinasi tim, produksi acara",
    "<b>Bahasa:</b> Indonesia (native), Inggris (menengah)",
]:
    story.append(Paragraph(line, S["body"]))

doc = BaseDocTemplate(OUT, pagesize=A4,
                      leftMargin=15 * mm, rightMargin=15 * mm,
                      topMargin=12 * mm, bottomMargin=10 * mm,
                      title="CV - Dzaky Afandi Tsaqif",
                      author="Dzaky Afandi Tsaqif",
                      subject="Curriculum Vitae",
                      creator="reportlab")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f",
              leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="p", frames=[frame])])
doc.build(story)

print("halaman:", doc.page)
print("ukuran KB:", round(os.path.getsize(OUT) / 1024, 1))
print(OUT)
