# ==============================================================================
# SEKOLAH TINGGI TEKNOLOGI BONTANG (STITEK)
# PROGRAM STUDI TEKNIK INFORMATIKA
# Praktikum : Pemrograman Berorientasi Objek (PBO)
# Modul 5   : GUI & Collections
# File      : tugas_praktikum.py (Sistem Manajemen Mahasiswa GUI)
# ==============================================================================
import tkinter as tk
from tkinter import messagebox, ttk, filedialog


class Mahasiswa:
    def __init__(self, nim: str, nama: str, jurusan: str, ipk: float):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = float(ipk)

    def info(self) -> str:
        return f"{self.nim} - {self.nama} ({self.jurusan}) | IPK: {self.ipk:.2f}"

    def update_ipk(self, ipk_baru: float):
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus berada pada rentang 0.00 hingga 4.00.")
        self.ipk = float(ipk_baru)


class SistemManajemenMahasiswaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa - STITEK Bontang")
        self.root.geometry("760x540")

        # Collections: Dictionary menyimpan objek Mahasiswa dengan NIM sebagai key
        self.data_mahasiswa: dict[str, Mahasiswa] = {}

        # 1. Frame Input Data Mahasiswa
        frame_input = tk.LabelFrame(root, text="Input Data Mahasiswa", padx=10, pady=8)
        frame_input.pack(fill=tk.X, padx=10, pady=6)

        tk.Label(frame_input, text="NIM:").grid(row=0, column=0, sticky=tk.W, pady=3)
        self.entry_nim = tk.Entry(frame_input, width=25)
        self.entry_nim.grid(row=0, column=1, padx=6, pady=3)

        tk.Label(frame_input, text="Nama:").grid(row=0, column=2, sticky=tk.W, pady=3)
        self.entry_nama = tk.Entry(frame_input, width=30)
        self.entry_nama.grid(row=0, column=3, padx=6, pady=3)

        tk.Label(frame_input, text="Jurusan:").grid(row=1, column=0, sticky=tk.W, pady=3)
        self.entry_jurusan = tk.Entry(frame_input, width=25)
        self.entry_jurusan.grid(row=1, column=1, padx=6, pady=3)

        tk.Label(frame_input, text="IPK:").grid(row=1, column=2, sticky=tk.W, pady=3)
        self.entry_ipk = tk.Entry(frame_input, width=30)
        self.entry_ipk.grid(row=1, column=3, padx=6, pady=3)

        # 2. Frame Tombol CRUD & Fitur Tambahan
        frame_crud = tk.Frame(root, padx=10, pady=4)
        frame_crud.pack(fill=tk.X)

        tk.Button(frame_crud, text="Tambah", width=11, command=self.tambah_mahasiswa).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_crud, text="Update", width=11, command=self.update_mahasiswa).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_crud, text="Hapus", width=11, command=self.hapus_mahasiswa).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_crud, text="Tampilkan Semua", width=15, command=self.tampilkan_semua).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_crud, text="Rata-rata IPK", width=13, command=self.hitung_rata_rata).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_crud, text="IPK Tertinggi", width=13, command=self.tampilkan_ipk_tertinggi).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_crud, text="Ekspor TXT", width=11, command=self.ekspor_txt).pack(side=tk.LEFT, padx=3)

        # 3. Frame Pencarian & Filter Jurusan
        frame_filter = tk.Frame(root, padx=10, pady=6)
        frame_filter.pack(fill=tk.X)

        tk.Label(frame_filter, text="Cari (NIM/Nama):").pack(side=tk.LEFT)
        self.entry_cari = tk.Entry(frame_filter, width=22)
        self.entry_cari.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_filter, text="Cari", command=self.cari_mahasiswa).pack(side=tk.LEFT, padx=4)

        tk.Label(frame_filter, text="Filter Jurusan:").pack(side=tk.LEFT, padx=(15, 4))
        self.combo_jurusan = ttk.Combobox(frame_filter, state="readonly", width=22, values=["Semua"])
        self.combo_jurusan.set("Semua")
        self.combo_jurusan.pack(side=tk.LEFT, padx=4)
        self.combo_jurusan.bind("<<ComboboxSelected>>", lambda e: self.filter_jurusan())

        # 4. Treeview Daftar Mahasiswa
        frame_tabel = tk.Frame(root, padx=10, pady=6)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(frame_tabel, columns=("NIM", "Nama", "Jurusan", "IPK"), show="headings")
        self.tree.heading("NIM", text="NIM")
        self.tree.heading("Nama", text="Nama")
        self.tree.heading("Jurusan", text="Jurusan")
        self.tree.heading("IPK", text="IPK")
        self.tree.column("NIM", width=120)
        self.tree.column("Nama", width=230)
        self.tree.column("Jurusan", width=200)
        self.tree.column("IPK", width=80, anchor=tk.CENTER)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.isi_form_dari_seleksi)

        scrollbar = ttk.Scrollbar(frame_tabel, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Data awal contoh
        self._muat_data_awal()

    def _muat_data_awal(self):
        awal = [
            Mahasiswa("202212056", "Yudha Achmad", "Teknik Informatika", 3.75),
            Mahasiswa("202212057", "Nasyah Dheamita", "Teknik Informatika", 3.85),
            Mahasiswa("202212058", "Rizky Pratama", "Sistem Informasi", 3.40),
        ]
        for m in awal:
            self.data_mahasiswa[m.nim] = m
        self.tampilkan_semua()

    def _perbarui_combobox_jurusan(self):
        jurusan_unik = sorted({m.jurusan for m in self.data_mahasiswa.values()})
        self.combo_jurusan["values"] = ["Semua"] + jurusan_unik
        if self.combo_jurusan.get() not in self.combo_jurusan["values"]:
            self.combo_jurusan.set("Semua")

    def _render_tree(self, daftar: list[Mahasiswa]):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for m in daftar:
            self.tree.insert("", tk.END, values=(m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"))

    def _validasi_input(self):
        nim = self.entry_nim.get().strip()
        nama = self.entry_nama.get().strip()
        jurusan = self.entry_jurusan.get().strip()
        ipk_str = self.entry_ipk.get().strip()

        if not nim or not nama or not jurusan or not ipk_str:
            raise ValueError("Semua field (NIM, Nama, Jurusan, IPK) wajib diisi.")
        try:
            ipk = float(ipk_str)
        except ValueError:
            raise ValueError("IPK harus berupa angka desimal (contoh: 3.75).")
        if not (0.0 <= ipk <= 4.0):
            raise ValueError("IPK harus berada pada rentang 0.00 hingga 4.00.")
        return nim, nama, jurusan, ipk

    def _bersihkan_form(self):
        self.entry_nim.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.entry_jurusan.delete(0, tk.END)
        self.entry_ipk.delete(0, tk.END)

    def isi_form_dari_seleksi(self, event=None):
        selected = self.tree.selection()
        if not selected:
            return
        vals = self.tree.item(selected[0])["values"]
        self._bersihkan_form()
        self.entry_nim.insert(0, str(vals[0]))
        self.entry_nama.insert(0, str(vals[1]))
        self.entry_jurusan.insert(0, str(vals[2]))
        self.entry_ipk.insert(0, str(vals[3]))

    def tambah_mahasiswa(self):
        try:
            nim, nama, jurusan, ipk = self._validasi_input()
        except ValueError as ve:
            messagebox.showwarning("Validasi Gagal", str(ve))
            return

        if nim in self.data_mahasiswa:
            messagebox.showwarning("Duplikat", f"Mahasiswa dengan NIM {nim} sudah terdaftar.")
            return

        self.data_mahasiswa[nim] = Mahasiswa(nim, nama, jurusan, ipk)
        self._bersihkan_form()
        self.tampilkan_semua()
        messagebox.showinfo("Sukses", f"Mahasiswa {nama} berhasil ditambahkan.")

    def update_mahasiswa(self):
        try:
            nim, nama, jurusan, ipk = self._validasi_input()
        except ValueError as ve:
            messagebox.showwarning("Validasi Gagal", str(ve))
            return

        if nim not in self.data_mahasiswa:
            messagebox.showwarning("Tidak Ditemukan", f"Mahasiswa dengan NIM {nim} tidak ditemukan.")
            return

        mhs = self.data_mahasiswa[nim]
        mhs.nama = nama
        mhs.jurusan = jurusan
        mhs.update_ipk(ipk)
        self._bersihkan_form()
        self.tampilkan_semua()
        messagebox.showinfo("Sukses", f"Data mahasiswa NIM {nim} berhasil diperbarui.")

    def hapus_mahasiswa(self):
        selected = self.tree.selection()
        nim = str(self.tree.item(selected[0])["values"][0]) if selected else self.entry_nim.get().strip()
        if not nim or nim not in self.data_mahasiswa:
            messagebox.showwarning("Peringatan", "Pilih mahasiswa pada tabel atau masukkan NIM yang valid.")
            return
        del self.data_mahasiswa[nim]
        self._bersihkan_form()
        self.tampilkan_semua()
        messagebox.showinfo("Sukses", f"Mahasiswa NIM {nim} berhasil dihapus.")

    def tampilkan_semua(self):
        self._perbarui_combobox_jurusan()
        self.combo_jurusan.set("Semua")
        self._render_tree(list(self.data_mahasiswa.values()))

    def cari_mahasiswa(self):
        keyword = self.entry_cari.get().strip().lower()
        if not keyword:
            self.tampilkan_semua()
            return
        hasil = [
            m for m in self.data_mahasiswa.values()
            if keyword in m.nim.lower() or keyword in m.nama.lower()
        ]
        self._render_tree(hasil)

    def filter_jurusan(self):
        jurusan = self.combo_jurusan.get()
        if jurusan == "Semua":
            self._render_tree(list(self.data_mahasiswa.values()))
        else:
            hasil = [m for m in self.data_mahasiswa.values() if m.jurusan == jurusan]
            self._render_tree(hasil)

    def hitung_rata_rata(self):
        if not self.data_mahasiswa:
            messagebox.showinfo("Rata-rata IPK", "Belum ada data mahasiswa.")
            return
        avg = sum(m.ipk for m in self.data_mahasiswa.values()) / len(self.data_mahasiswa)
        messagebox.showinfo("Rata-rata IPK", f"Rata-rata IPK dari {len(self.data_mahasiswa)} mahasiswa: {avg:.2f}")

    def tampilkan_ipk_tertinggi(self):
        if not self.data_mahasiswa:
            messagebox.showinfo("IPK Tertinggi", "Belum ada data mahasiswa.")
            return
        terbaik = max(self.data_mahasiswa.values(), key=lambda m: m.ipk)
        messagebox.showinfo("Mahasiswa IPK Tertinggi", terbaik.info())

    def ekspor_txt(self):
        if not self.data_mahasiswa:
            messagebox.showwarning("Peringatan", "Tidak ada data untuk diekspor.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")],
            initialfile="data_mahasiswa.txt",
        )
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            f.write("=== DAFTAR DATA MAHASISWA ===\n")
            for m in self.data_mahasiswa.values():
                f.write(m.info() + "\n")
        messagebox.showinfo("Sukses", f"Data berhasil diekspor ke:\n{path}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemManajemenMahasiswaGUI(root)
    root.mainloop()
