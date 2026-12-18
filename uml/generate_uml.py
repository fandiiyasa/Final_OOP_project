"""generate_uml.py - Membuat ulang 3 diagram UML RentGear (SVG) setelah
deposit uang diganti jaminan kartu identitas.

Jalankan: python3 generate_uml.py
Lalu render SVG -> PNG dengan Chrome headless (lihat README_uml.txt).
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
FONT = "Helvetica, Arial, sans-serif"


def esc(s):
    return escape(str(s))


def txt(x, y, s, size=14, weight="normal", anchor="start", fill="#000"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{esc(s)}</text>')


def svg_doc(w, h, body, title):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect width="100%" height="100%" fill="#ffffff"/>
  <defs>
    <marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto" markerUnits="strokeWidth">
      <path d="M0,0 L9,3 L0,6 z" fill="#000000"/>
    </marker>
    <marker id="hollowTriangle" markerWidth="16" markerHeight="16" refX="1" refY="8" orient="auto" markerUnits="userSpaceOnUse">
      <path d="M0,1 L15,8 L0,15 z" fill="#ffffff" stroke="#000000" stroke-width="1.5"/>
    </marker>
  </defs>
  <title>{esc(title)}</title>
{body}
</svg>
'''


# ======================================================================
# 1. CLASS DIAGRAM
# ======================================================================
def class_box(x, y, w, name, attrs, methods, line_h=23, name_size=15, mem_size=13.5):
    header_h = 42
    attr_h = len(attrs) * line_h + 18 if attrs else 12
    meth_h = len(methods) * line_h + 18 if methods else 12
    h = header_h + attr_h + meth_h
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="#000000" stroke-width="1.6"/>',
        f'<line x1="{x}" y1="{y + header_h}" x2="{x + w}" y2="{y + header_h}" stroke="#000000" stroke-width="1.4"/>',
        f'<line x1="{x}" y1="{y + header_h + attr_h}" x2="{x + w}" y2="{y + header_h + attr_h}" stroke="#000000" stroke-width="1.4"/>',
        txt(x + w / 2, y + 27, name, size=name_size, weight="bold", anchor="middle"),
    ]
    yr = y + header_h + 22
    for i, line in enumerate(attrs):
        parts.append(txt(x + 12, yr + i * line_h, line, size=mem_size))
    ym = y + header_h + attr_h + 22
    for i, line in enumerate(methods):
        parts.append(txt(x + 12, ym + i * line_h, line, size=mem_size))
    return "\n".join(parts), h


def build_class_diagram():
    W, H = 1920, 960
    top_y = 70
    left_y = 580
    parts = []

    alat_attrs = [
        "+ kode : str",
        "+ nama : str",
        "# _kondisi : str",
        "- __tarif_per_hari : float",
    ]
    alat_methods = [
        "+ __init__(kode, nama, tarif, kondisi)",
        "+ get_tarif() : float",
        "+ set_tarif(tarif) : void",
        "+ hitung_sewa(hari, diskon=0) : float",
        "+ get_kondisi() : str",
        "+ set_kondisi(kondisi) : void",
        "+ info() : str",
    ]

    penyewaan_attrs = [
        "+ penyewa : Penyewa",
        "+ jaminan : Jaminan",
        "+ daftar_alat : list[Alat]",
        "+ lama_sewa : int",
        "- __total_biaya : float",
    ]
    penyewaan_methods = [
        "+ __init__(penyewa, lama_sewa, jaminan)",
        "+ tambah_alat(*alat) : void",
        "+ hitung_total(diskon=0) : float",
        "+ hitung_denda(hari_telat) : float",
        "+ get_total_biaya() : float",
        "+ cetak_struk(diskon=0, hari_telat=0) : str",
    ]

    penyewa_attrs = [
        "+ nama : str",
        "+ no_hp : str",
        "- __no_identitas : str",
    ]
    penyewa_methods = [
        "+ __init__(nama, no_hp, no_identitas)",
        "+ get_no_identitas() : str",
        "+ get_no_identitas_tersamar() : str",
        "+ validasi_no_hp(no) : bool",
    ]

    kamera_attrs = [
        "+ resolusi : int",
        "+ biaya_lensa : float",
    ]
    kamera_methods = [
        "+ __init__(kode, nama, tarif, resolusi, ...)",
        "+ hitung_sewa(hari, diskon=0) : float «override»",
        "+ info() : str «override»",
    ]

    musik_attrs = [
        "+ jenis : str",
        "# _biaya_perawatan : float",
    ]
    musik_methods = [
        "+ __init__(kode, nama, tarif, jenis, ...)",
        "+ hitung_sewa(hari, diskon=0) : float «override»",
        "+ info() : str «override»",
    ]

    jaminan_attrs = [
        "+ jenis : str",
        "+ JENIS_VALID : dict",
        "- __nomor : str",
        "- __status : str",
    ]
    jaminan_methods = [
        "+ __init__(jenis, nomor)",
        "+ get_nomor() : str",
        "+ get_nomor_tersamar() : str",
        "+ get_status() : str",
        "+ kembalikan() : void",
        "+ is_ditahan() : bool",
        "+ info() : str",
    ]

    boxes = {}
    specs = {
        "Alat": (300, top_y, 470, "Alat (Superclass)", alat_attrs, alat_methods),
        "Penyewaan": (900, top_y, 470, "Penyewaan", penyewaan_attrs, penyewaan_methods),
        "Penyewa": (1500, top_y, 360, "Penyewa", penyewa_attrs, penyewa_methods),
        "Kamera": (60, left_y, 450, "Kamera", kamera_attrs, kamera_methods),
        "AlatMusik": (570, left_y, 460, "AlatMusik", musik_attrs, musik_methods),
        "Jaminan": (1450, left_y, 420, "Jaminan", jaminan_attrs, jaminan_methods),
    }
    geom = {}
    for key, (x, y, w, name, attrs, methods) in specs.items():
        s, h = class_box(x, y, w, name, attrs, methods)
        parts.append(s)
        geom[key] = (x, y, w, h)
        # cek lebar teks agar tidak melebihi kotak
        for line in attrs + methods:
            est = len(line) * 7.2 + 24
            if est > w:
                print(f"PERINGATAN: teks mungkin melebihi kotak {key}: {line!r} (est {est:.0f} > {w})")

    # Inheritance: Kamera & AlatMusik -> Alat (hollow triangle)
    alat_bottom = geom["Alat"][1] + geom["Alat"][3]      # 401
    kam_cx = 60 + 450 / 2                                 # 285
    mus_cx = 570 + 460 / 2                                # 800
    alat_cx = 300 + 470 / 2                               # 535
    mid_y = 550
    parts.append(f'<line x1="{kam_cx}" y1="{mid_y}" x2="{kam_cx}" y2="{left_y}" stroke="#000" stroke-width="1.6"/>')
    parts.append(f'<line x1="{mus_cx}" y1="{mid_y}" x2="{mus_cx}" y2="{left_y}" stroke="#000" stroke-width="1.6"/>')
    parts.append(f'<line x1="{kam_cx}" y1="{mid_y}" x2="{mus_cx}" y2="{mid_y}" stroke="#000" stroke-width="1.6"/>')
    parts.append(f'<line x1="{alat_cx}" y1="{alat_bottom + 30}" x2="{alat_cx}" y2="{mid_y}" stroke="#000" stroke-width="1.6"/>')
    parts.append(f'<polygon points="{alat_cx},{alat_bottom} {alat_cx - 15},{alat_bottom + 30} {alat_cx + 15},{alat_bottom + 30}" '
                 f'fill="#ffffff" stroke="#000" stroke-width="1.6"/>')

    # Composition: Penyewaan "mencakup 1..*" Alat
    y_comp = 240
    parts.append(f'<line x1="{868}" y1="{y_comp}" x2="{782}" y2="{y_comp}" stroke="#000" stroke-width="1.6"/>')
    parts.append(f'<polygon points="900,{y_comp} 884,{y_comp - 8} 868,{y_comp} 884,{y_comp + 8}" '
                 f'fill="#ffffff" stroke="#000" stroke-width="1.6"/>')
    parts.append(f'<polygon points="770,{y_comp} 782,{y_comp - 7} 782,{y_comp + 7}" fill="#000"/>')
    parts.append(txt(825, y_comp - 12, "mencakup 1..*", size=13, anchor="middle"))

    # Association: Penyewaan -> Penyewa
    y_assoc = 170
    parts.append(f'<line x1="1370" y1="{y_assoc}" x2="1500" y2="{y_assoc}" stroke="#000" stroke-width="1.6"/>')
    parts.append(txt(1435, y_assoc - 10, "melakukan 1 : 0..*", size=13, anchor="middle"))

    # Association: Penyewaan -> Jaminan (baru)
    jx, jy, jw, jh = geom["Jaminan"]
    j_cx = jx + jw / 2
    parts.append(f'<polyline points="1370,330 1410,330 1410,535 {j_cx},535 {j_cx},{jy}" '
                 f'fill="none" stroke="#000" stroke-width="1.6"/>')
    parts.append(txt(1420, 470, "menahan 1", size=13))
    parts.append(txt(1638, 568, "1", size=13, anchor="end"))

    parts.insert(0, txt(20, 38, "Class Diagram - RentGear: Sistem Penyewaan Alat Studio", size=22, weight="bold"))
    return svg_doc(W, H, "\n".join(parts), "Class Diagram RentGear")


# ======================================================================
# 2. USE CASE DIAGRAM
# ======================================================================
def actor(cx, cy, label):
    g = [
        f'<circle cx="{cx}" cy="{cy - 46}" r="14" fill="#fff" stroke="#000" stroke-width="1.8"/>',
        f'<line x1="{cx}" y1="{cy - 32}" x2="{cx}" y2="{cy + 14}" stroke="#000" stroke-width="1.8"/>',
        f'<line x1="{cx - 28}" y1="{cy - 14}" x2="{cx + 28}" y2="{cy - 14}" stroke="#000" stroke-width="1.8"/>',
        f'<line x1="{cx}" y1="{cy + 14}" x2="{cx - 22}" y2="{cy + 52}" stroke="#000" stroke-width="1.8"/>',
        f'<line x1="{cx}" y1="{cy + 14}" x2="{cx + 22}" y2="{cy + 52}" stroke="#000" stroke-width="1.8"/>',
        txt(cx, cy + 82, label, size=16, anchor="middle"),
    ]
    return "\n".join(g)


def oval(cx, cy, rx, ry, label_lines, size=15):
    out = [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#ffffff" stroke="#000000" stroke-width="1.7"/>']
    if isinstance(label_lines, str):
        label_lines = [label_lines]
    total = len(label_lines)
    start_y = cy - (total - 1) * (size + 4) / 2 + size * 0.35
    for i, line in enumerate(label_lines):
        out.append(txt(cx, start_y + i * (size + 4), line, size=size, anchor="middle"))
    return "\n".join(out)


def build_use_case_diagram():
    W, H = 1540, 1060
    parts = [txt(20, 38, "Use Case Diagram - RentGear", size=24, weight="bold")]

    # System boundary
    parts.append('<rect x="280" y="70" width="1070" height="940" fill="none" stroke="#000" stroke-width="1.8"/>')
    parts.append(txt(815, 100, "Sistem RentGear", size=17, weight="bold", anchor="middle"))

    # Actors
    parts.append(actor(140, 640, "Petugas"))
    parts.append(actor(1455, 170, "Penyewa"))

    # Use cases (kolom kiri)
    cx = 650
    rx, ry = 185, 40
    ucs = {
        "input_penyewa": (150, ["Input Data Penyewa"]),
        "pilih_alat": (258, ["Pilih Alat Sewa"]),
        "lama_sewa": (366, ["Tentukan Lama Sewa & Opsi Tambahan"]),
        "jaminan": (474, ["Input Jaminan Kartu Identitas"]),
        "hitung": (594, ["Hitung Biaya Sewa"]),
        "struk": (706, ["Lihat & Cetak Struk"]),
        "denda": (818, ["Hitung Denda Keterlambatan"]),
        "reset": (930, ["Reset Form"]),
    }
    for key, (y, labels) in ucs.items():
        parts.append(oval(cx, y, rx, ry, labels, size=15))

    # Validasi Input (include target)
    vx, vy = 1130, 290
    parts.append(oval(vx, vy, 140, 42, ["Validasi Input"], size=15))

    # Garis asosiasi Petugas ke semua use case
    for key, (y, _) in ucs.items():
        parts.append(f'<line x1="176" y1="640" x2="{cx - rx}" y2="{y}" stroke="#000" stroke-width="1.5"/>')

    # Penyewa -> Input Data Penyewa
    parts.append(f'<line x1="{cx + rx}" y1="150" x2="1458" y2="150" stroke="#000" stroke-width="1.5"/>')

    # <<include>> ke Validasi Input
    includes = [
        ((cx + rx, 150), (vx - 120, vy - 24), (930, 185), "«include»"),
        ((cx + rx, 366), (vx - 130, vy + 22), (920, 378), "«include»"),
        ((cx + rx, 474), (vx - 138, vy + 40), (910, 430), "«include»"),
    ]
    for (x1, y1), (x2, y2), (lx, ly), label in includes:
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1.5" '
                     f'stroke-dasharray="7,6" marker-end="url(#arrow)"/>')
        parts.append(txt(lx, ly, label, size=13))

    # <<extend>> Hitung Denda Keterlambatan -> Hitung Biaya Sewa
    parts.append(f'<polyline points="835,818 1245,818 1245,594 838,594" fill="none" stroke="#000" '
                 f'stroke-width="1.5" stroke-dasharray="7,6" marker-end="url(#arrow)"/>')
    parts.append(txt(1258, 710, "«extend»", size=13))

    return svg_doc(W, H, "\n".join(parts), "Use Case Diagram RentGear")


# ======================================================================
# 3. ACTIVITY DIAGRAM
# ======================================================================
def action(cx, cy, w, h, lines, size=15):
    x, y = cx - w / 2, cy - h / 2
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" ry="30" '
           f'fill="#ffffff" stroke="#000000" stroke-width="1.8"/>']
    total = len(lines)
    start_y = cy - (total - 1) * (size + 4) / 2 + size * 0.35
    for i, line in enumerate(lines):
        out.append(txt(cx, start_y + i * (size + 4), line, size=size, anchor="middle"))
    return "\n".join(out)


def diamond(cx, cy, hw, hh, label, size=15):
    pts = f"{cx},{cy - hh} {cx + hw},{cy} {cx},{cy + hh} {cx - hw},{cy}"
    return (f'<polygon points="{pts}" fill="#ffffff" stroke="#000000" stroke-width="1.8"/>'
            + txt(cx, cy + 5, label, size=size, anchor="middle"))


def arrow_line(x1, y1, x2, y2):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1.8" '
            f'marker-end="url(#arrow)"/>')


def build_activity_diagram():
    W, H = 1540, 1530
    cx = 700
    parts = [txt(20, 45, "Activity Diagram - Proses Penyewaan Alat", size=26, weight="bold")]

    # Start
    parts.append(f'<circle cx="{cx}" cy="70" r="16" fill="#fff" stroke="#000" stroke-width="1.8"/>')

    # Main actions
    y1, y2, y3, y4, y5 = 155, 270, 385, 510, 625
    parts.append(arrow_line(cx, 86, cx, y1 - 43))
    parts.append(action(cx, y1, 430, 84, ["Isi data penyewa", "(nama, no HP, NIK)"]))
    parts.append(arrow_line(cx, y1 + 42, cx, y2 - 43))
    parts.append(action(cx, y2, 430, 84, ["Pilih jenis alat & alat,", "tambahkan ke daftar sewa"]))
    parts.append(arrow_line(cx, y2 + 42, cx, y3 - 43))
    parts.append(action(cx, y3, 430, 86, ["Isi lama sewa, hari telat,", "centang Member (diskon 10%)"]))
    parts.append(arrow_line(cx, y3 + 43, cx, y4 - 53))
    parts.append(action(cx, y4, 460, 104, ["Pilih jenis & isi nomor kartu jaminan", "(KTP / SIM / KTM / Kartu Pelajar)"]))
    parts.append(arrow_line(cx, y4 + 52, cx, y5 - 39))
    parts.append(action(cx, y5, 430, 78, ["Klik Hitung & Cetak Struk"]))

    # Decision: Input valid?
    dy1 = 770
    parts.append(arrow_line(cx, y5 + 39, cx, dy1 - 58))
    parts.append(diamond(cx, dy1, 150, 58, "Input valid?"))

    # Error branch
    err_cx, err_cy = 1245, dy1
    parts.append(arrow_line(cx + 150, dy1, err_cx - 205, err_cy))
    parts.append(txt(905, dy1 - 10, "Tidak", size=14, anchor="middle"))
    parts.append(action(err_cx, err_cy, 410, 112,
                        ["Tampilkan messagebox error", "(kosong / tidak valid /", "nomor kartu salah)"]))
    # loop back ke Input Data Penyewa
    parts.append(f'<polyline points="{err_cx},{err_cy - 56} {err_cx},152 {cx + 215},152" fill="none" '
                 f'stroke="#000" stroke-width="1.8" marker-end="url(#arrow)"/>')
    parts.append(txt(err_cx + 12, 470, "ulangi", size=14))

    # Ya -> buat objek
    y6 = 935
    parts.append(arrow_line(cx, dy1 + 58, cx, y6 - 57))
    parts.append(txt(cx + 15, dy1 + 86, "Ya", size=14))
    parts.append(action(cx, y6, 460, 114,
                        ["Buat objek Penyewa, Jaminan & Penyewaan",
                         "hitung_sewa() (polimorfisme)"]))

    # Decision: Hari telat > 0?
    dy2 = 1115
    parts.append(arrow_line(cx, y6 + 57, cx, dy2 - 50))
    parts.append(diamond(cx, dy2, 150, 50, "Hari telat > 0?"))

    # Ya -> hitung denda (kanan)
    den_cx, den_cy = 1225, dy2
    parts.append(arrow_line(cx + 150, dy2, den_cx - 190, den_cy))
    parts.append(txt(895, dy2 - 10, "Ya", size=14, anchor="middle"))
    parts.append(action(den_cx, den_cy, 380, 88, ["Hitung denda", "hitung_denda(hari_telat)"]))

    # Output struk
    y7 = 1290
    parts.append(arrow_line(cx, dy2 + 50, cx, y7 - 50))
    parts.append(txt(cx + 12, dy2 + 78, "Tidak", size=14))
    parts.append(action(cx, y7, 470, 100, ["Tampilkan struk di Text",
                                           "(termasuk jaminan tersamar)"]))
    parts.append(f'<polyline points="{den_cx},{den_cy + 44} {den_cx},1300 {cx + 236},1300" fill="none" '
                 f'stroke="#000" stroke-width="1.8" marker-end="url(#arrow)"/>')

    # End
    parts.append(arrow_line(cx, y7 + 50, cx, 1415))
    parts.append(f'<circle cx="{cx}" cy="1445" r="22" fill="#fff" stroke="#000" stroke-width="1.8"/>')
    parts.append(f'<circle cx="{cx}" cy="1445" r="14" fill="#fff" stroke="#000" stroke-width="1.8"/>')

    return svg_doc(W, H, "\n".join(parts), "Activity Diagram RentGear")


if __name__ == "__main__":
    files = {
        "class_diagram.svg": build_class_diagram(),
        "use_case_diagram.svg": build_use_case_diagram(),
        "activity_diagram.svg": build_activity_diagram(),
    }
    for name, content in files.items():
        path = OUT / name
        path.write_text(content, encoding="utf-8")
        print("Ditulis:", path)
