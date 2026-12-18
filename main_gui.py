"""
main_gui.py - Antarmuka grafis (Tkinter) RentGear: Sistem Penyewaan Alat Studio
Mengimpor seluruh class OOP dari model.py.
"""
import tkinter as tk
from tkinter import ttk, messagebox

from model import Alat, Kamera, AlatMusik, Penyewa, Jaminan, Penyewaan, format_rupiah


class AplikasiUtama:
    DISKON_MEMBER = 10  # persen

    def __init__(self, root):
        self.root = root
        self.root.title("RentGear - Sistem Penyewaan Alat Studio")
        self.root.resizable(False, False)

        self.katalog = self._buat_katalog()   # daftar objek Alat (Kamera & AlatMusik)
        self.alat_tampil = []                 # alat yang tampil di combobox (sesuai jenis)
        self.keranjang = []                   # alat yang dipilih untuk disewa

        self._buat_variabel()
        self._buat_widget()
        self.muat_alat()

    # ------------------------------------------------------------------
    # Data awal (katalog alat) - objek dari class di model.py
    # ------------------------------------------------------------------
    def _buat_katalog(self):
        return [
            Kamera("K01", "Canon EOS 80D", 150000, 24, biaya_lensa=25000),
            Kamera("K02", "Sony A6400", 200000, 24, biaya_lensa=30000),
            Kamera("K03", "Nikon D3500", 120000, 24, biaya_lensa=20000),
            AlatMusik("M01", "Gitar Akustik Yamaha", 50000, "Gitar", biaya_perawatan=10000),
            AlatMusik("M02", "Keyboard Roland", 80000, "Keyboard", biaya_perawatan=15000),
            AlatMusik("M03", "Drum Set Pearl", 150000, "Drum", biaya_perawatan=25000),
        ]

    def _buat_variabel(self):
        self.var_nama = tk.StringVar()
        self.var_hp = tk.StringVar()
        self.var_nik = tk.StringVar()
        self.var_jenis = tk.StringVar(value="Kamera")
        self.var_info = tk.StringVar()
        self.var_lama = tk.StringVar()
        self.var_telat = tk.StringVar(value="0")
        self.var_member = tk.BooleanVar(value=False)
        self.var_jaminan_jenis = tk.StringVar(value="KTP")
        self.var_jaminan_nomor = tk.StringVar()

    # ------------------------------------------------------------------
    # Pembuatan widget (semua memakai .grid())
    # ------------------------------------------------------------------
    def _buat_widget(self):
        pad = {"padx": 6, "pady": 4}

        ttk.Label(self.root, text="RENTGEAR - Penyewaan Alat Studio",
                  font=("Segoe UI", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=(10, 4))

        kiri = ttk.Frame(self.root)
        kiri.grid(row=1, column=0, sticky="n", padx=10, pady=6)
        kanan = ttk.LabelFrame(self.root, text=" Struk Penyewaan ")
        kanan.grid(row=1, column=1, sticky="n", padx=10, pady=6)

        # ----- 1. Data penyewa -----
        f1 = ttk.LabelFrame(kiri, text=" 1. Data Penyewa ")
        f1.grid(row=0, column=0, sticky="ew", pady=4)
        for i, (teks, var) in enumerate([("Nama", self.var_nama),
                                         ("No HP", self.var_hp),
                                         ("NIK (16 digit)", self.var_nik)]):
            ttk.Label(f1, text=teks).grid(row=i, column=0, sticky="w", **pad)
            ttk.Entry(f1, textvariable=var, width=30).grid(row=i, column=1, **pad)

        # ----- 2. Pilih alat -----
        f2 = ttk.LabelFrame(kiri, text=" 2. Pilih Alat ")
        f2.grid(row=1, column=0, sticky="ew", pady=4)
        ttk.Label(f2, text="Jenis alat").grid(row=0, column=0, sticky="w", **pad)
        ttk.Radiobutton(f2, text="Kamera", variable=self.var_jenis, value="Kamera",
                        command=self.muat_alat).grid(row=0, column=1, sticky="w")
        ttk.Radiobutton(f2, text="Alat Musik", variable=self.var_jenis, value="Alat Musik",
                        command=self.muat_alat).grid(row=0, column=2, sticky="w")

        ttk.Label(f2, text="Pilih alat").grid(row=1, column=0, sticky="w", **pad)
        self.combo_alat = ttk.Combobox(f2, state="readonly", width=28)
        self.combo_alat.grid(row=1, column=1, columnspan=2, sticky="w", **pad)
        self.combo_alat.bind("<<ComboboxSelected>>", self.tampilkan_info)

        ttk.Label(f2, textvariable=self.var_info, wraplength=330, foreground="#555555")\
            .grid(row=2, column=0, columnspan=3, sticky="w", **pad)

        ttk.Button(f2, text="Tambah Alat", command=self.tambah_alat)\
            .grid(row=3, column=0, columnspan=2, sticky="ew", **pad)
        ttk.Button(f2, text="Hapus Terpilih", command=self.hapus_alat)\
            .grid(row=3, column=2, sticky="ew", **pad)

        self.list_alat = tk.Listbox(f2, height=5, width=48)
        self.list_alat.grid(row=4, column=0, columnspan=3, **pad)

        # ----- 3. Opsi sewa -----
        f3 = ttk.LabelFrame(kiri, text=" 3. Opsi Sewa ")
        f3.grid(row=2, column=0, sticky="ew", pady=4)
        ttk.Label(f3, text="Lama sewa (hari)").grid(row=0, column=0, sticky="w", **pad)
        ttk.Entry(f3, textvariable=self.var_lama, width=10).grid(row=0, column=1, sticky="w", **pad)
        ttk.Label(f3, text="Hari telat kembali").grid(row=1, column=0, sticky="w", **pad)
        ttk.Entry(f3, textvariable=self.var_telat, width=10).grid(row=1, column=1, sticky="w", **pad)
        ttk.Checkbutton(f3, text=f"Member (diskon {self.DISKON_MEMBER}%)",
                        variable=self.var_member).grid(row=2, column=0, columnspan=2, sticky="w", **pad)

        # ----- 4. Jaminan kartu identitas -----
        f4 = ttk.LabelFrame(kiri, text=" 4. Jaminan Kartu Identitas ")
        f4.grid(row=3, column=0, sticky="ew", pady=4)
        ttk.Label(f4, text="Jenis kartu").grid(row=0, column=0, sticky="w", **pad)
        self.combo_jaminan = ttk.Combobox(
            f4, textvariable=self.var_jaminan_jenis, state="readonly",
            values=list(Jaminan.JENIS_VALID.keys()), width=18)
        self.combo_jaminan.grid(row=0, column=1, sticky="w", **pad)
        ttk.Label(f4, text="Nomor kartu").grid(row=1, column=0, sticky="w", **pad)
        ttk.Entry(f4, textvariable=self.var_jaminan_nomor, width=22)\
            .grid(row=1, column=1, sticky="w", **pad)
        ttk.Label(f4, text="Kartu ditahan sebagai jaminan; nomor disamarkan di struk.",
                  wraplength=330, foreground="#555555")\
            .grid(row=2, column=0, columnspan=2, sticky="w", **pad)

        # ----- Tombol aksi -----
        f5 = ttk.Frame(kiri)
        f5.grid(row=4, column=0, sticky="ew", pady=6)
        ttk.Button(f5, text="Hitung & Cetak Struk", command=self.proses_hitung, width=24)\
            .grid(row=0, column=0, padx=4)
        ttk.Button(f5, text="Reset", command=self.reset_form, width=14)\
            .grid(row=0, column=1, padx=4)

        # ----- Area output -----
        self.teks_struk = tk.Text(kanan, width=48, height=28, font=("Courier New", 10),
                                  state="disabled", bg="#fafafa", fg="#1a1a1a")
        self.teks_struk.grid(row=0, column=0, padx=6, pady=6)

    # ------------------------------------------------------------------
    # Event handler
    # ------------------------------------------------------------------
    def muat_alat(self):
        """Mengisi combobox sesuai jenis alat (Radiobutton)."""
        kelas = Kamera if self.var_jenis.get() == "Kamera" else AlatMusik
        self.alat_tampil = [a for a in self.katalog if isinstance(a, kelas)]
        self.combo_alat["values"] = [a.nama for a in self.alat_tampil]
        self.combo_alat.set("")
        self.var_info.set("")

    def tampilkan_info(self, event=None):
        idx = self.combo_alat.current()
        if idx >= 0:
            self.var_info.set(self.alat_tampil[idx].info())   # polimorfisme: info() tiap subclass

    def tambah_alat(self):
        idx = self.combo_alat.current()
        if idx < 0:
            messagebox.showwarning("Alat Belum Dipilih", "Pilih alat terlebih dahulu.")
            return
        alat = self.alat_tampil[idx]
        if alat in self.keranjang:
            messagebox.showinfo("Sudah Ada", f"{alat.nama} sudah ada di daftar sewa.")
            return
        self.keranjang.append(alat)
        self.list_alat.insert(tk.END, f"{alat.nama}  -  {format_rupiah(alat.get_tarif())}/hari")

    def hapus_alat(self):
        sel = self.list_alat.curselection()
        if not sel:
            messagebox.showwarning("Belum Dipilih", "Pilih alat di daftar yang ingin dihapus.")
            return
        del self.keranjang[sel[0]]
        self.list_alat.delete(sel[0])

    def proses_hitung(self):
        """Validasi input -> buat objek OOP -> tampilkan struk."""
        try:
            nama = self.var_nama.get().strip()
            hp = self.var_hp.get().strip()
            nik = self.var_nik.get().strip()
            jenis_jaminan = self.var_jaminan_jenis.get().strip()
            nomor_jaminan = self.var_jaminan_nomor.get().strip()
            lama_txt = self.var_lama.get().strip()
            telat_txt = self.var_telat.get().strip() or "0"

            # Validasi kolom kosong
            if not nama or not hp or not nik or not nomor_jaminan or not lama_txt:
                messagebox.showwarning("Input Kosong",
                                       "Nama, No HP, NIK, nomor kartu jaminan, dan Lama sewa wajib diisi.")
                return
            if not self.keranjang:
                messagebox.showwarning("Alat Kosong", "Tambahkan minimal satu alat.")
                return

            # Validasi angka (ValueError jika huruf / desimal)
            try:
                lama = int(lama_txt)
                telat = int(telat_txt)
            except ValueError:
                messagebox.showerror("Input Tidak Valid",
                                     "Lama sewa dan hari telat harus berupa angka bulat.")
                return

            # Pemanggilan objek OOP dari model.py
            penyewa = Penyewa(nama, hp, nik)
            jaminan = Jaminan(jenis_jaminan, nomor_jaminan)
            transaksi = Penyewaan(penyewa, lama, jaminan)
            transaksi.tambah_alat(*self.keranjang)
            diskon = self.DISKON_MEMBER if self.var_member.get() else 0
            struk = transaksi.cetak_struk(diskon, telat)

            self._tulis_struk(struk)

        except ValueError as e:          # error validasi dari model.py
            messagebox.showerror("Validasi Gagal", str(e))
        except Exception as e:           # jaga-jaga agar program tidak crash
            messagebox.showerror("Kesalahan", f"Terjadi kesalahan tak terduga:\n{e}")

    def reset_form(self):
        for v in (self.var_nama, self.var_hp, self.var_nik, self.var_lama):
            v.set("")
        self.var_telat.set("0")
        self.var_member.set(False)
        self.var_jenis.set("Kamera")
        self.var_jaminan_jenis.set("KTP")
        self.var_jaminan_nomor.set("")
        self.keranjang.clear()
        self.list_alat.delete(0, tk.END)
        self.muat_alat()
        self._tulis_struk("")

    def _tulis_struk(self, teks):
        self.teks_struk.config(state="normal")
        self.teks_struk.delete("1.0", tk.END)
        self.teks_struk.insert(tk.END, teks)
        self.teks_struk.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiUtama(root)
    root.mainloop()
