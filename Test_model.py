"""test_model.py - Pengujian logika backend lewat terminal (Tahap 2)."""
from model import *

def cek(judul, kondisi):
    print(f"[{'PASS' if kondisi else 'FAIL'}] {judul}")
    assert kondisi, judul

def harus_error(judul, fungsi):
    try:
        fungsi()
        cek(judul, False)
    except ValueError as e:
        cek(f"{judul} -> '{e}'", True)

print("=== 1. INHERITANCE & OVERRIDING ===")
kam = Kamera("K01", "Canon EOS 80D", 150000, 24, biaya_lensa=25000)
gtr = AlatMusik("M01", "Gitar Akustik Yamaha", 50000, "Gitar", biaya_perawatan=10000)
print(kam.info()); print(gtr.info())
cek("Kamera 3 hari = 450.000 + 75.000", kam.hitung_sewa(3) == 525000)
cek("Gitar 3 hari = 150.000 + 10.000", gtr.hitung_sewa(3) == 160000)
cek("isinstance Kamera adalah Alat", isinstance(kam, Alat))
cek("Deposit uang sudah dihapus dari Alat", not hasattr(Alat, "hitung_deposit"))
cek("Deposit uang sudah dihapus dari Kamera", not hasattr(kam, "hitung_deposit"))
cek("Deposit uang sudah dihapus dari AlatMusik", not hasattr(gtr, "hitung_deposit"))
cek("Nilai deposit lama tidak ada lagi di Kamera", not hasattr(kam, "get_nilai_deposit"))

print("\n=== 2. OVERLOADING (default parameter & *args) ===")
cek("hitung_sewa tanpa diskon", kam.hitung_sewa(2) == 300000 + 50000)
cek("hitung_sewa diskon 10%", kam.hitung_sewa(2, 10) == 270000 + 50000)
p = Penyewa("Budi Santoso", "081234567890", "3374010101010001")
j = Jaminan("KTP", "3374010101010001")
t = Penyewaan(p, 3, j)
t.tambah_alat(kam)
t.tambah_alat(gtr, AlatMusik("M02", "Keyboard Roland", 80000, "Keyboard"))
cek("tambah_alat 1 + 2 alat = 3 alat", len(t.daftar_alat) == 3)

print("\n=== 3. ENKAPSULASI ===")
cek("Getter tarif", kam.get_tarif() == 150000)
kam.set_tarif(175000); cek("Setter tarif valid", kam.get_tarif() == 175000)
harus_error("Setter tarif negatif ditolak", lambda: kam.set_tarif(-5))
harus_error("Setter tarif huruf ditolak", lambda: kam.set_tarif("abc"))
cek("Atribut private tidak bisa diakses langsung", not hasattr(kam, "__tarif_per_hari"))
cek("Private memang di-mangle (_Alat__tarif_per_hari)", hasattr(kam, "_Alat__tarif_per_hari"))
cek("NIK private lewat getter", p.get_no_identitas() == "3374010101010001")
print("Struk NIK tersamar:", p.get_no_identitas_tersamar())
cek("Nomor jaminan private lewat getter", j.get_nomor() == "3374010101010001")
cek("Private nomor jaminan di-mangle (_Jaminan__nomor)", hasattr(j, "_Jaminan__nomor"))
cek("Nomor jaminan tersamar di struk", j.get_nomor_tersamar() == "************0001")
cek("Jaminan berstatus Ditahan", j.get_status() == "Ditahan" and j.is_ditahan())
j2 = Jaminan("SIM", "123456789012")
j2.kembalikan()
cek("Jaminan bisa ditandai Dikembalikan", j2.get_status() == "Dikembalikan" and not j2.is_ditahan())

print("\n=== 4. VALIDASI ERROR ===")
harus_error("Nama penyewa kosong", lambda: Penyewa("", "081234567890", "3374010101010001"))
harus_error("No HP berisi huruf", lambda: Penyewa("A", "08abc", "3374010101010001"))
harus_error("NIK bukan 16 digit", lambda: Penyewa("A", "081234567890", "123"))
harus_error("Jenis jaminan tidak dikenal", lambda: Jaminan("Paspor", "1234567890123456"))
harus_error("Nomor KTP bukan 16 digit", lambda: Jaminan("KTP", "123"))
harus_error("Nomor KTP berisi huruf", lambda: Jaminan("KTP", "33740101010100AB"))
harus_error("Nomor SIM di luar 12-14 digit", lambda: Jaminan("SIM", "12345"))
harus_error("Nomor KTM di luar 8-12 digit", lambda: Jaminan("KTM", "1234567890123"))
harus_error("Lama sewa 0", lambda: Penyewaan(p, 0, j))
harus_error("Penyewaan tanpa objek Jaminan", lambda: Penyewaan(p, 3, "KTP"))
harus_error("Diskon 150%", lambda: kam.hitung_sewa(1, 150))
harus_error("Hitung tanpa alat", lambda: Penyewaan(p, 1, j).hitung_total())
harus_error("Tambah objek bukan Alat", lambda: t.tambah_alat("bukan alat"))
cek("Jenis jaminan lain yang valid (KTM, Kartu Pelajar)",
    Jaminan("KTM", "12345678").jenis == "KTM"
    and Jaminan("Kartu Pelajar", "123456789012").jenis == "Kartu Pelajar")

print("\n=== 5. TRANSAKSI & STRUK ===")
total = t.hitung_total()
cek(f"Total sewa 3 alat = {total}", total == (175000*3+75000) + (150000+10000) + (240000))
cek("get_total_biaya tersimpan", t.get_total_biaya() == total)
struk = t.cetak_struk(diskon=10, hari_telat=2)
print(struk)
cek("Struk memuat jaminan kartu identitas", "Jaminan" in struk and "KTP" in struk)
cek("Nomor jaminan tersamar di struk", "************0001" in struk)
cek("Struk tidak memuat deposit uang", "Deposit" not in struk)
cek("Total bayar tanpa deposit = total sewa setelah diskon", "Rp 908.500" in struk)
print("\nSEMUA PENGUJIAN BERHASIL")
