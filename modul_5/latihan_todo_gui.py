# Latihan Praktikum 5: Aplikasi GUI Manajemen Tugas (To-Do List)
import tkinter as tk
from tkinter import messagebox, ttk


class Tugas:
    def __init__(self, nama_tugas, status="Belum Selesai"):
        self.nama_tugas = nama_tugas
        self.status = status


class AplikasiTodoList:
    def __init__(self, root):
        self.root = root
        self.root.title("Manajemen Tugas (To-Do List)")
        self.root.geometry("540x380")

        self.daftar_tugas = []

        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack(fill=tk.X)

        tk.Label(frame_input, text="Nama Tugas:", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        self.entry_tugas = tk.Entry(frame_input, width=38, font=("Arial", 10))
        self.entry_tugas.pack(side=tk.LEFT, padx=5)

        frame_btn = tk.Frame(root, padx=10, pady=5)
        frame_btn.pack()

        tk.Button(frame_btn, text="Tambah", width=11, command=self.tambah_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_btn, text="Edit", width=11, command=self.edit_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_btn, text="Tandai Selesai", width=13, command=self.tandai_selesai).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_btn, text="Hapus", width=11, command=self.hapus_tugas).pack(side=tk.LEFT, padx=4)

        frame_tabel = tk.Frame(root, padx=10, pady=10)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(frame_tabel, columns=("Tugas", "Status"), show="headings")
        self.tree.heading("Tugas", text="Nama Tugas")
        self.tree.heading("Status", text="Status")
        self.tree.column("Tugas", width=330)
        self.tree.column("Status", width=140, anchor=tk.CENTER)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(frame_tabel, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def refresh_tree(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for idx, t in enumerate(self.daftar_tugas):
            self.tree.insert("", tk.END, iid=str(idx), values=(t.nama_tugas, t.status))

    def tambah_tugas(self):
        nama = self.entry_tugas.get().strip()
        if not nama:
            messagebox.showwarning("Peringatan", "Nama tugas tidak boleh kosong!")
            return
        self.daftar_tugas.append(Tugas(nama))
        self.entry_tugas.delete(0, tk.END)
        self.refresh_tree()

    def edit_tugas(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin diedit!")
            return
        nama_baru = self.entry_tugas.get().strip()
        if not nama_baru:
            messagebox.showwarning("Peringatan", "Isi nama tugas baru di kolom input!")
            return
        idx = int(selected[0])
        self.daftar_tugas[idx].nama_tugas = nama_baru
        self.entry_tugas.delete(0, tk.END)
        self.refresh_tree()

    def tandai_selesai(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin ditandai selesai!")
            return
        idx = int(selected[0])
        self.daftar_tugas[idx].status = "Selesai"
        self.refresh_tree()

    def hapus_tugas(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin dihapus!")
            return
        idx = int(selected[0])
        del self.daftar_tugas[idx]
        self.refresh_tree()


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTodoList(root)
    root.mainloop()
