"""
model.py - Backend OOP RentGear: Sistem Penyewaan Alat Studio
Berisi class: Alat (superclass), Kamera, AlatMusik (subclass),
Penyewa, Jaminan (kartu identitas), dan Penyewaan.
"""


def format_rupiah(angka):
    """Mengubah angka menjadi format Rp 1.250.000"""
    return "Rp {:,.0f}".format(angka).replace(",", ".")


class Alat:
    """Superclass: alat yang dapat disewa."""

    def __init__(self, kode, nama, tarif_per_hari, kondisi="Baik"):
        if not str(kode).strip() or not str(nama).strip():
            raise ValueError("Kode dan nama alat tidak boleh kosong.")
        self.kode = kode                      # public
        self.nama = nama                      # public
        self._kondisi = kondisi               # protected
        self.__tarif_per_hari = 0             # private
        self.set_tarif(tarif_per_hari)        # lewat setter agar divalidasi

    # ---------- Getter / Setter ----------
    def get_tarif(self):
        return self.__tarif_per_hari

    def set_tarif(self, tarif):
        if isinstance(tarif, bool) or not isinstance(tarif, (int, float)):
            raise ValueError("Tarif harus berupa angka.")
        if tarif <= 0:
            raise ValueError("Tarif harus lebih besar dari 0.")
        self.__tarif_per_hari = tarif

    def get_kondisi(self):
        return self._kondisi

    def set_kondisi(self, kondisi):
        if kondisi not in ("Baik", "Rusak Ringan", "Rusak Berat"):
            raise ValueError("Kondisi tidak valid.")
        self._kondisi = kondisi

    # ---------- Method yang akan di-override ----------
    def hitung_sewa(self, hari, diskon=0):
        """Simulasi overloading: parameter diskon (persen) bersifat opsional."""
        if not isinstance(hari, int) or hari <= 0:
            raise ValueError("Lama sewa harus bilangan bulat lebih dari 0.")
        if not 0 <= diskon <= 100:
            raise ValueError("Diskon harus antara 0 sampai 100 persen.")
        total = self.__tarif_per_hari * hari
        return total - (total * diskon / 100)

    def info(self):
        return f"[{self.kode}] {self.nama} | {format_rupiah(self.__tarif_per_hari)}/hari | Kondisi: {self._kondisi}"


class Kamera(Alat):
    """Subclass 1: kamera. Ada biaya lensa/baterai per hari."""

    def __init__(self, kode, nama, tarif_per_hari, resolusi, biaya_lensa=0,
                 kondisi="Baik"):
        super().__init__(kode, nama, tarif_per_hari, kondisi)
        self.resolusi = resolusi              # public (MP)
        self.biaya_lensa = biaya_lensa        # public, per hari

    # OVERRIDING
    def hitung_sewa(self, hari, diskon=0):
        dasar = super().hitung_sewa(hari, diskon)
        return dasar + (self.biaya_lensa * hari)

    def info(self):
        return super().info() + f" | Kamera {self.resolusi} MP"


class AlatMusik(Alat):
    """Subclass 2: alat musik. Ada biaya perawatan sekali bayar per sewa."""

    def __init__(self, kode, nama, tarif_per_hari, jenis, biaya_perawatan=0, kondisi="Baik"):
        super().__init__(kode, nama, tarif_per_hari, kondisi)
        self.jenis = jenis                        # public
        self._biaya_perawatan = biaya_perawatan   # protected

    # OVERRIDING
    def hitung_sewa(self, hari, diskon=0):
        dasar = super().hitung_sewa(hari, diskon)
        return dasar + self._biaya_perawatan

    def info(self):
        return super().info() + f" | Jenis: {self.jenis}"


class Penyewa:
    """Data penyewa. No identitas bersifat private (sensitif)."""

    def __init__(self, nama, no_hp, no_identitas):
        if not str(nama).strip():
            raise ValueError("Nama penyewa tidak boleh kosong.")
        if not Penyewa.validasi_no_hp(no_hp):
            raise ValueError("No HP tidak valid (10-13 digit angka, mis. 081234567890).")
        if not str(no_identitas).isdigit() or len(str(no_identitas)) != 16:
            raise ValueError("No identitas (NIK) harus 16 digit angka.")
        self.nama = nama
        self.no_hp = no_hp
        self.__no_identitas = str(no_identitas)

    @staticmethod
    def validasi_no_hp(no):
        no = str(no)
        return no.isdigit() and 10 <= len(no) <= 13

    def get_no_identitas(self):
        return self.__no_identitas

    def get_no_identitas_tersamar(self):
        """Untuk ditampilkan di struk: hanya 4 digit terakhir."""
        return "*" * 12 + self.__no_identitas[-4:]


class Jaminan:
    """Jaminan kartu identitas yang ditahan selama penyewaan (pengganti deposit uang).

    Jenis kartu yang diterima beserta rentang panjang nomornya:
      - KTP           : 16 digit
      - SIM           : 12-14 digit
      - KTM           : 8-12 digit
      - Kartu Pelajar : 8-12 digit
    """

    JENIS_VALID = {
        "KTP": (16, 16),
        "SIM": (12, 14),
        "KTM": (8, 12),
        "Kartu Pelajar": (8, 12),
    }

    def __init__(self, jenis, nomor):
        if not isinstance(jenis, str) or jenis not in Jaminan.JENIS_VALID:
            raise ValueError("Jenis jaminan harus KTP, SIM, KTM, atau Kartu Pelajar.")
        nomor = str(nomor).strip()
        panjang_min, panjang_maks = Jaminan.JENIS_VALID[jenis]
        if not nomor.isdigit() or not (panjang_min <= len(nomor) <= panjang_maks):
            raise ValueError(
                f"Nomor {jenis} harus {panjang_min}-{panjang_maks} digit angka."
            )
        self.jenis = jenis               # public
        self.__nomor = nomor             # private (data sensitif)
        self.__status = "Ditahan"        # private

    def get_nomor(self):
        return self.__nomor

    def get_nomor_tersamar(self):
        """Untuk ditampilkan di struk: hanya 4 digit terakhir."""
        return "*" * (len(self.__nomor) - 4) + self.__nomor[-4:]

    def get_status(self):
        return self.__status

    def kembalikan(self):
        """Menandai kartu jaminan sudah dikembalikan ke penyewa."""
        self.__status = "Dikembalikan"

    def is_ditahan(self):
        return self.__status == "Ditahan"

    def info(self):
        return f"{self.jenis} {self.get_nomor_tersamar()} ({self.__status})"


class Penyewaan:
    """Transaksi penyewaan: menghubungkan Penyewa, Jaminan, dan banyak Alat."""

    TARIF_DENDA = 1.5  # denda per hari = 150% tarif harian

    def __init__(self, penyewa, lama_sewa, jaminan):
        if not isinstance(penyewa, Penyewa):
            raise ValueError("Penyewa tidak valid.")
        if not isinstance(lama_sewa, int) or lama_sewa <= 0:
            raise ValueError("Lama sewa harus bilangan bulat lebih dari 0.")
        if not isinstance(jaminan, Jaminan):
            raise ValueError("Jaminan kartu identitas tidak valid.")
        self.penyewa = penyewa
        self.jaminan = jaminan
        self.daftar_alat = []
        self.lama_sewa = lama_sewa
        self.__total_biaya = 0

    def tambah_alat(self, *alat):
        """Simulasi overloading: menerima 1 atau banyak alat sekaligus (*args)."""
        for a in alat:
            if not isinstance(a, Alat):
                raise ValueError("Objek yang ditambahkan harus berupa Alat.")
            self.daftar_alat.append(a)

    def hitung_total(self, diskon=0):
        """Polimorfisme: tiap alat memanggil hitung_sewa() versinya sendiri."""
        if not self.daftar_alat:
            raise ValueError("Belum ada alat yang dipilih.")
        self.__total_biaya = sum(a.hitung_sewa(self.lama_sewa, diskon) for a in self.daftar_alat)
        return self.__total_biaya

    def hitung_denda(self, hari_telat):
        if not isinstance(hari_telat, int) or hari_telat < 0:
            raise ValueError("Hari telat harus bilangan bulat >= 0.")
        tarif_harian = sum(a.get_tarif() for a in self.daftar_alat)
        return tarif_harian * self.TARIF_DENDA * hari_telat

    def get_total_biaya(self):
        return self.__total_biaya

    def cetak_struk(self, diskon=0, hari_telat=0):
        total = self.hitung_total(diskon)
        denda = self.hitung_denda(hari_telat)
        garis = "=" * 46
        baris = [garis, "        STRUK PENYEWAAN - RENTGEAR", garis,
                 f"Penyewa   : {self.penyewa.nama}",
                 f"No HP     : {self.penyewa.no_hp}",
                 f"NIK       : {self.penyewa.get_no_identitas_tersamar()}",
                 f"Lama sewa : {self.lama_sewa} hari",
                 "-" * 46]
        for a in self.daftar_alat:
            baris.append(f"{a.nama:<24}{format_rupiah(a.hitung_sewa(self.lama_sewa, diskon)):>20}")
        baris += ["-" * 46,
                  f"{'Diskon':<24}{str(diskon) + '%':>20}",
                  f"{'Total sewa':<24}{format_rupiah(total):>20}",
                  f"{'Jaminan':<24}{self.jaminan.jenis:>20}",
                  f"{'No. jaminan':<24}{self.jaminan.get_nomor_tersamar():>20}",
                  f"{'Status jaminan':<24}{self.jaminan.get_status():>20}"]
        if hari_telat > 0:
            baris.append(f"{'Denda ' + str(hari_telat) + ' hari':<24}{format_rupiah(denda):>20}")
        baris += ["-" * 46,
                  f"{'TOTAL BAYAR':<24}{format_rupiah(total):>20}",
                  garis]
        return "\n".join(baris)
