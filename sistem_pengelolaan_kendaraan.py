from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox


# =========================================================
# MODEL OOP: CLASS, OBJECT, ENCAPSULATION, INHERITANCE,
# DAN POLYMORPHISM
# =========================================================

class Kendaraan:
    """Class induk yang mewakili satu kendaraan."""

    def __init__(self, kode, nomor_polisi, nama, jenis, tahun):
        self.kode = kode
        self.nomor_polisi = nomor_polisi
        self.nama = nama
        self.jenis = jenis
        self.tahun = tahun
        self._status = "Tersedia"  # Encapsulation

    @property
    def status(self):
        """Akses baca status kendaraan secara terkontrol."""
        return self._status

    def keluarkan(self):
        if self._status != "Tersedia":
            return False
        self._status = "Digunakan"
        return True

    def masukkan(self):
        if self._status != "Digunakan":
            return False
        self._status = "Tersedia"
        return True

    def tampilkan_info(self):
        """Method yang dapat dioverride oleh class turunan."""
        return (
            f"{self.kode} | {self.nomor_polisi} | {self.nama} | "
            f"{self.jenis} | {self.tahun} | {self.status}"
        )


class KendaraanDinas(Kendaraan):
    """Inheritance: kendaraan dinas mewarisi class Kendaraan."""

    def __init__(self, kode, nomor_polisi, nama, jenis, tahun, unit):
        super().__init__(kode, nomor_polisi, nama, jenis, tahun)
        self.unit = unit

    def tampilkan_info(self):
        """Polymorphism: override method tampilkan_info()."""
        return super().tampilkan_info() + f" | Unit: {self.unit}"


class Pengguna:
    """Class untuk menyimpan data pengguna kendaraan."""

    def __init__(self, nomor, nama):
        self.nomor = nomor
        self.nama = nama


class PengelolaKendaraan:
    """Class yang mengelola data kendaraan dan transaksi."""

    def __init__(self, nama):
        self.nama = nama
        self.daftar_kendaraan = {}
        self.riwayat = []

    def tambah_kendaraan(self, kendaraan):
        if kendaraan.kode in self.daftar_kendaraan:
            return False, "Kode kendaraan sudah digunakan."
        for item in self.daftar_kendaraan.values():
            if item.nomor_polisi.upper() == kendaraan.nomor_polisi.upper():
                return False, "Nomor polisi sudah terdaftar."
        self.daftar_kendaraan[kendaraan.kode] = kendaraan
        return True, "Kendaraan berhasil ditambahkan."

    def kendaraan_keluar(self, pengguna, kode, tujuan):
        kendaraan = self.daftar_kendaraan.get(kode)
        if kendaraan is None:
            return False, "Kendaraan tidak ditemukan."
        if not kendaraan.keluarkan():
            return False, "Kendaraan sedang digunakan dan belum dikembalikan."

        self.riwayat.append({
            "waktu": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "pengguna": pengguna.nama,
            "aksi": "Kendaraan Keluar",
            "kode": kendaraan.kode,
            "kendaraan": kendaraan.nama,
            "polisi": kendaraan.nomor_polisi,
            "tujuan": tujuan
        })
        return True, f"Kendaraan {kendaraan.nama} berhasil dicatat keluar."

    def kendaraan_masuk(self, pengguna, kode, kondisi):
        kendaraan = self.daftar_kendaraan.get(kode)
        if kendaraan is None:
            return False, "Kendaraan tidak ditemukan."
        if not kendaraan.masukkan():
            return False, "Kendaraan ini belum tercatat keluar."

        self.riwayat.append({
            "waktu": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "pengguna": pengguna.nama,
            "aksi": "Kendaraan Masuk",
            "kode": kendaraan.kode,
            "kendaraan": kendaraan.nama,
            "polisi": kendaraan.nomor_polisi,
            "tujuan": kondisi
        })
        return True, f"Kendaraan {kendaraan.nama} berhasil dicatat masuk."


# =========================================================
# GUI TKINTER
# =========================================================

class AplikasiKendaraan:
    BG = "#F4F7FB"
    SIDEBAR = "#14243A"
    PRIMARY = "#2563EB"
    TEXT = "#172B4D"
    MUTED = "#718096"
    WHITE = "#FFFFFF"

    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pengelolaan Kendaraan")
        self.root.geometry("1200x760")
        self.root.minsize(1000, 650)
        self.root.configure(bg=self.BG)

        self.pengelola = PengelolaKendaraan("Sistem Pengelolaan Kendaraan")
        self._isi_data_awal()
        self._atur_style()
        self._buat_layout()
        self.tampilkan_halaman("dashboard")

    def _isi_data_awal(self):
        self.pengelola.tambah_kendaraan(
            Kendaraan("K001", "BL 1234 AA", "Toyota Avanza", "Mobil", 2022)
        )
        self.pengelola.tambah_kendaraan(
            KendaraanDinas("K002", "BL 5678 BB", "Mitsubishi L300",
                           "Mobil Operasional", 2021, "Logistik")
        )
        self.pengelola.tambah_kendaraan(
            Kendaraan("K003", "BL 9012 CC", "Honda Vario", "Motor", 2023)
        )
        self.pengelola.tambah_kendaraan(
            Kendaraan("K004", "BL 3456 DD", "Toyota Hilux", "Mobil", 2020)
        )

    def _atur_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview", background=self.WHITE, foreground=self.TEXT,
            fieldbackground=self.WHITE, rowheight=35, borderwidth=0,
            font=("Segoe UI", 9)
        )
        style.configure(
            "Treeview.Heading", background="#EAF0F8", foreground=self.TEXT,
            font=("Segoe UI", 9, "bold"), relief="flat", padding=(8, 10)
        )
        style.map(
            "Treeview", background=[("selected", "#DBEAFE")],
            foreground=[("selected", self.TEXT)]
        )
        style.configure("TEntry", padding=7, font=("Segoe UI", 10))
        style.configure("TCombobox", padding=6, font=("Segoe UI", 10))

    def _buat_layout(self):
        self.sidebar = tk.Frame(self.root, bg=self.SIDEBAR, width=235)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand = tk.Frame(self.sidebar, bg=self.SIDEBAR)
        brand.pack(fill="x", padx=20, pady=(28, 34))
        tk.Label(
            brand, text="▣  KENDARAAN", bg=self.SIDEBAR, fg=self.WHITE,
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w")
        tk.Label(
            brand, text="SISTEM PENGELOLAAN", bg=self.SIDEBAR,
            fg="#9FB1C9", font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=30, pady=(4, 0))

        tk.Label(
            self.sidebar, text="MENU UTAMA", bg=self.SIDEBAR,
            fg="#8295AE", font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=22, pady=(0, 10))

        self.nav_buttons = {}
        menu = [
            ("dashboard", "▦   Dashboard"),
            ("kendaraan", "▤   Data Kendaraan"),
            ("keluar", "↗   Kendaraan Keluar"),
            ("masuk", "↙   Kendaraan Masuk"),
            ("riwayat", "◷   Riwayat Aktivitas"),
        ]

        for key, label in menu:
            btn = tk.Button(
                self.sidebar, text=label, anchor="w", relief="flat",
                bd=0, padx=20, pady=13, cursor="hand2",
                bg=self.SIDEBAR, fg="#D7E1EF",
                activebackground="#243B59", activeforeground=self.WHITE,
                font=("Segoe UI", 10, "bold"),
                command=lambda k=key: self.tampilkan_halaman(k)
            )
            btn.pack(fill="x", padx=10, pady=2)
            self.nav_buttons[key] = btn

        tk.Frame(self.sidebar, bg="#30445E", height=1).pack(
            fill="x", padx=20, pady=(25, 15)
        )
        tk.Label(
            self.sidebar, text="APLIKASI OOP PYTHON", bg=self.SIDEBAR,
            fg="#9FB1C9", font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", padx=22)
        tk.Label(
            self.sidebar, text="Python • Tkinter", bg=self.SIDEBAR,
            fg="#8295AE", font=("Segoe UI", 9)
        ).pack(anchor="w", padx=22, pady=5)

        self.main = tk.Frame(self.root, bg=self.BG)
        self.main.pack(side="left", fill="both", expand=True)

        header = tk.Frame(self.main, bg=self.WHITE, height=70)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(
            header, text="Sistem Informasi Pengelolaan Kendaraan",
            bg=self.WHITE, fg=self.TEXT, font=("Segoe UI", 15, "bold")
        ).pack(side="left", padx=28)
        tk.Label(
            header, text="ADMINISTRATOR  ●", bg=self.WHITE,
            fg="#64748B", font=("Segoe UI", 9, "bold")
        ).pack(side="right", padx=28)

        self.content = tk.Frame(self.main, bg=self.BG)
        self.content.pack(fill="both", expand=True, padx=28, pady=23)

    def _bersihkan_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def _judul_halaman(self, judul, subjudul):
        tk.Label(
            self.content, text=judul, bg=self.BG, fg=self.TEXT,
            font=("Segoe UI", 21, "bold")
        ).pack(anchor="w")
        tk.Label(
            self.content, text=subjudul, bg=self.BG, fg=self.MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(5, 19))

    def _tombol(self, parent, teks, perintah, warna=None):
        return tk.Button(
            parent, text=teks, command=perintah, cursor="hand2",
            bg=warna or self.PRIMARY, fg=self.WHITE,
            activebackground="#1D4ED8", activeforeground=self.WHITE,
            relief="flat", bd=0, padx=15, pady=9,
            font=("Segoe UI", 9, "bold")
        )

    def tampilkan_halaman(self, halaman):
        self.halaman = halaman
        for key, btn in self.nav_buttons.items():
            btn.configure(bg="#243B59" if key == halaman else self.SIDEBAR)
        self._bersihkan_content()

        if halaman == "dashboard":
            self._halaman_dashboard()
        elif halaman == "kendaraan":
            self._halaman_kendaraan()
        elif halaman == "keluar":
            self._halaman_transaksi("keluar")
        elif halaman == "masuk":
            self._halaman_transaksi("masuk")
        elif halaman == "riwayat":
            self._halaman_riwayat()

    def _kartu_statistik(self, parent, judul, nilai, catatan, warna):
        card = tk.Frame(
            parent, bg=self.WHITE, highlightthickness=1,
            highlightbackground="#E6ECF3", padx=17, pady=15
        )
        card.pack(side="left", fill="both", expand=True, padx=(0, 12))
        tk.Label(
            card, text=judul.upper(), bg=self.WHITE, fg=self.MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")
        tk.Label(
            card, text=str(nilai), bg=self.WHITE, fg=warna,
            font=("Segoe UI", 25, "bold")
        ).pack(anchor="w", pady=(7, 1))
        tk.Label(
            card, text=catatan, bg=self.WHITE, fg=self.MUTED,
            font=("Segoe UI", 8)
        ).pack(anchor="w")

    def _buat_tabel(self, parent, kolom, lebar=None):
        wrap = tk.Frame(
            parent, bg=self.WHITE, highlightthickness=1,
            highlightbackground="#E6ECF3"
        )
        wrap.pack(fill="both", expand=True)
        tree = ttk.Treeview(wrap, columns=kolom, show="headings")
        for i, kol in enumerate(kolom):
            tree.heading(kol, text=kol.replace("_", " ").upper())
            tree.column(
                kol, width=(lebar[i] if lebar else 130),
                anchor="w", stretch=True
            )
        scroll_y = ttk.Scrollbar(wrap, orient="vertical", command=tree.yview)
        scroll_x = ttk.Scrollbar(wrap, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        tree.pack(side="top", fill="both", expand=True, padx=1, pady=1)
        scroll_x.pack(side="bottom", fill="x")
        scroll_y.pack(side="right", fill="y")
        tree.tag_configure("digunakan", foreground="#DC2626")
        tree.tag_configure("tersedia", foreground="#15803D")
        return tree

    def _halaman_dashboard(self):
        self._judul_halaman(
            "Dashboard", "Ringkasan informasi pengelolaan kendaraan."
        )
        daftar = list(self.pengelola.daftar_kendaraan.values())
        total = len(daftar)
        tersedia = sum(1 for k in daftar if k.status == "Tersedia")
        digunakan = sum(1 for k in daftar if k.status == "Digunakan")
        aktivitas = len(self.pengelola.riwayat)

        cards = tk.Frame(self.content, bg=self.BG)
        cards.pack(fill="x", pady=(0, 21))
        self._kartu_statistik(cards, "Total Kendaraan", total,
                              "Seluruh kendaraan terdaftar", "#2563EB")
        self._kartu_statistik(cards, "Tersedia", tersedia,
                              "Siap digunakan", "#0F9F6E")
        self._kartu_statistik(cards, "Digunakan", digunakan,
                              "Sedang berada di luar", "#DC6B35")
        self._kartu_statistik(cards, "Aktivitas", aktivitas,
                              "Transaksi tercatat", "#7C3AED")

        top = tk.Frame(self.content, bg=self.BG)
        top.pack(fill="x", pady=(0, 12))
        tk.Label(
            top, text="Daftar Kendaraan", bg=self.BG, fg=self.TEXT,
            font=("Segoe UI", 13, "bold")
        ).pack(side="left")
        self._tombol(
            top, "Lihat Semua Kendaraan",
            lambda: self.tampilkan_halaman("kendaraan")
        ).pack(side="right")

        tree = self._buat_tabel(
            self.content,
            ("kode", "nomor_polisi", "nama", "jenis", "tahun", "status"),
            (75, 125, 180, 145, 70, 110)
        )
        for k in daftar:
            tree.insert(
                "", "end",
                values=(k.kode, k.nomor_polisi, k.nama, k.jenis, k.tahun, k.status),
                tags=("tersedia" if k.status == "Tersedia" else "digunakan",)
            )

    def _halaman_kendaraan(self):
        self._judul_halaman(
            "Data Kendaraan", "Kelola daftar kendaraan yang terdaftar."
        )
        bar = tk.Frame(self.content, bg=self.BG)
        bar.pack(fill="x", pady=(0, 13))
        tk.Label(
            bar, text="Daftar kendaraan", bg=self.BG, fg=self.TEXT,
            font=("Segoe UI", 13, "bold")
        ).pack(side="left")
        self._tombol(
            bar, "+ Tambah Kendaraan", self._dialog_tambah_kendaraan
        ).pack(side="right")

        self.tree_kendaraan = self._buat_tabel(
            self.content,
            ("kode", "nomor_polisi", "nama", "jenis", "tahun", "status", "unit"),
            (75, 125, 175, 135, 65, 105, 120)
        )
        self._refresh_tabel_kendaraan()

    def _refresh_tabel_kendaraan(self):
        if not hasattr(self, "tree_kendaraan") or not self.tree_kendaraan.winfo_exists():
            return
        for item in self.tree_kendaraan.get_children():
            self.tree_kendaraan.delete(item)
        for k in self.pengelola.daftar_kendaraan.values():
            unit = k.unit if isinstance(k, KendaraanDinas) else "-"
            self.tree_kendaraan.insert(
                "", "end",
                values=(k.kode, k.nomor_polisi, k.nama, k.jenis,
                        k.tahun, k.status, unit),
                tags=("tersedia" if k.status == "Tersedia" else "digunakan",)
            )

    def _dialog_tambah_kendaraan(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Tambah Kendaraan")
        dialog.geometry("460x570")
        dialog.resizable(False, False)
        dialog.configure(bg=self.WHITE)
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(
            dialog, text="Tambah Kendaraan Baru", bg=self.WHITE,
            fg=self.TEXT, font=("Segoe UI", 17, "bold")
        ).pack(anchor="w", padx=25, pady=(20, 5))
        tk.Label(
            dialog, text="Lengkapi informasi kendaraan berikut.",
            bg=self.WHITE, fg=self.MUTED, font=("Segoe UI", 9)
        ).pack(anchor="w", padx=25, pady=(0, 12))

        fields = {}
        for key, label in [
            ("kode", "Kode kendaraan"),
            ("nomor_polisi", "Nomor polisi"),
            ("nama", "Nama / merek kendaraan"),
            ("jenis", "Jenis kendaraan"),
            ("tahun", "Tahun kendaraan")
        ]:
            tk.Label(
                dialog, text=label, bg=self.WHITE, fg=self.TEXT,
                font=("Segoe UI", 9, "bold")
            ).pack(anchor="w", padx=25, pady=(7, 3))
            entry = ttk.Entry(dialog)
            entry.pack(fill="x", padx=25)
            fields[key] = entry

        dinas = tk.BooleanVar(value=False)
        tk.Checkbutton(
            dialog, text="Kendaraan dinas / memiliki unit penanggung jawab",
            variable=dinas, bg=self.WHITE, fg=self.TEXT,
            activebackground=self.WHITE
        ).pack(anchor="w", padx=22, pady=(12, 5))

        tk.Label(
            dialog, text="Unit penanggung jawab (opsional)",
            bg=self.WHITE, fg=self.TEXT, font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", padx=25, pady=(3, 3))
        unit_entry = ttk.Entry(dialog)
        unit_entry.pack(fill="x", padx=25)

        def simpan():
            kode = fields["kode"].get().strip().upper()
            polisi = fields["nomor_polisi"].get().strip().upper()
            nama = fields["nama"].get().strip()
            jenis = fields["jenis"].get().strip()
            try:
                tahun = int(fields["tahun"].get().strip())
                if tahun < 1900 or tahun > datetime.now().year + 1:
                    raise ValueError
            except ValueError:
                messagebox.showerror(
                    "Input tidak valid", "Tahun kendaraan tidak valid.",
                    parent=dialog
                )
                return

            if not all([kode, polisi, nama, jenis]):
                messagebox.showwarning(
                    "Data belum lengkap", "Semua kolom utama wajib diisi.",
                    parent=dialog
                )
                return

            if dinas.get():
                kendaraan = KendaraanDinas(
                    kode, polisi, nama, jenis, tahun,
                    unit_entry.get().strip() or "-"
                )
            else:
                kendaraan = Kendaraan(kode, polisi, nama, jenis, tahun)

            sukses, pesan = self.pengelola.tambah_kendaraan(kendaraan)
            if not sukses:
                messagebox.showerror("Gagal", pesan, parent=dialog)
                return

            dialog.destroy()
            self.tampilkan_halaman("kendaraan")
            messagebox.showinfo("Berhasil", pesan, parent=self.root)

        self._tombol(dialog, "Simpan Kendaraan", simpan).pack(
            fill="x", padx=25, pady=20
        )

    def _halaman_transaksi(self, jenis):
        keluar = jenis == "keluar"
        judul = "Pencatatan Kendaraan Keluar" if keluar else "Pencatatan Kendaraan Masuk"
        sub = (
            "Catat kendaraan yang akan digunakan atau keluar dari lokasi."
            if keluar else
            "Catat kendaraan yang telah kembali ke lokasi."
        )
        self._judul_halaman(judul, sub)

        panel = tk.Frame(
            self.content, bg=self.WHITE, padx=25, pady=23,
            highlightthickness=1, highlightbackground="#E6ECF3"
        )
        panel.pack(fill="x", anchor="n")
        tk.Label(
            panel, text="Formulir Transaksi", bg=self.WHITE, fg=self.TEXT,
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w", pady=(0, 16))

        form = tk.Frame(panel, bg=self.WHITE)
        form.pack(fill="x")
        tk.Label(
            form, text="Nama pengguna / pengemudi", bg=self.WHITE,
            fg=self.TEXT, font=("Segoe UI", 9, "bold")
        ).grid(row=0, column=0, sticky="w", padx=(0, 18), pady=6)
        nama_entry = ttk.Entry(form)
        nama_entry.grid(row=1, column=0, sticky="ew", padx=(0, 18), pady=(0, 14))

        tk.Label(
            form, text="Kode kendaraan", bg=self.WHITE, fg=self.TEXT,
            font=("Segoe UI", 9, "bold")
        ).grid(row=0, column=1, sticky="w", pady=6)
        kode_entry = ttk.Entry(form)
        kode_entry.grid(row=1, column=1, sticky="ew", pady=(0, 14))

        tk.Label(
            form,
            text="Tujuan penggunaan" if keluar else "Kondisi kendaraan saat kembali",
            bg=self.WHITE, fg=self.TEXT, font=("Segoe UI", 9, "bold")
        ).grid(row=2, column=0, columnspan=2, sticky="w", pady=6)
        detail_entry = ttk.Entry(form)
        detail_entry.grid(
            row=3, column=0, columnspan=2, sticky="ew", pady=(0, 14)
        )
        form.columnconfigure(0, weight=1)
        form.columnconfigure(1, weight=1)

        tk.Label(
            panel,
            text="Pastikan kode kendaraan sesuai dengan Data Kendaraan.",
            bg=self.WHITE, fg=self.MUTED, font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(0, 14))

        def proses():
            nama = nama_entry.get().strip()
            kode = kode_entry.get().strip().upper()
            detail = detail_entry.get().strip()
            if not nama or not kode or not detail:
                messagebox.showwarning(
                    "Data belum lengkap",
                    "Nama, kode kendaraan, dan keterangan wajib diisi.",
                    parent=self.root
                )
                return

            pengguna = Pengguna("P001", nama)
            if keluar:
                sukses, pesan = self.pengelola.kendaraan_keluar(
                    pengguna, kode, detail
                )
            else:
                sukses, pesan = self.pengelola.kendaraan_masuk(
                    pengguna, kode, detail
                )

            if sukses:
                messagebox.showinfo("Transaksi berhasil", pesan, parent=self.root)
                self.tampilkan_halaman(jenis)
            else:
                messagebox.showerror("Transaksi gagal", pesan, parent=self.root)

        warna = "#0F9F6E" if keluar else "#D97706"
        teks = "Proses Kendaraan Keluar" if keluar else "Proses Kendaraan Masuk"
        self._tombol(panel, teks, proses, warna).pack(anchor="w")

        hint = tk.Frame(self.content, bg="#EAF2FF", padx=18, pady=14)
        hint.pack(fill="x", pady=18)
        tk.Label(
            hint, text="Petunjuk", bg="#EAF2FF", fg="#1D4ED8",
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")
        petunjuk = (
            "Kendaraan yang sudah keluar tidak dapat dicatat keluar kembali "
            "sebelum transaksi masuk dilakukan."
            if keluar else
            "Kendaraan hanya dapat dicatat masuk apabila statusnya sedang digunakan."
        )
        tk.Label(
            hint, text=petunjuk, bg="#EAF2FF", fg="#355477",
            font=("Segoe UI", 9), wraplength=760, justify="left"
        ).pack(anchor="w", pady=(4, 0))

    def _halaman_riwayat(self):
        self._judul_halaman(
            "Riwayat Aktivitas",
            "Daftar transaksi kendaraan keluar dan kendaraan masuk."
        )
        bar = tk.Frame(self.content, bg=self.BG)
        bar.pack(fill="x", pady=(0, 13))
        tk.Label(
            bar, text="Riwayat transaksi", bg=self.BG, fg=self.TEXT,
            font=("Segoe UI", 13, "bold")
        ).pack(side="left")

        tree = self._buat_tabel(
            self.content,
            ("waktu", "pengguna", "aksi", "kode", "kendaraan", "nomor_polisi", "tujuan"),
            (135, 135, 145, 75, 150, 120, 190)
        )
        for item in self.pengelola.riwayat:
            tree.insert(
                "", "end",
                values=(
                    item["waktu"], item["pengguna"], item["aksi"],
                    item["kode"], item["kendaraan"], item["polisi"],
                    item["tujuan"]
                )
            )


def jalankan():
    root = tk.Tk()
    AplikasiKendaraan(root)
    root.mainloop()


if __name__ == "__main__":
    jalankan()
