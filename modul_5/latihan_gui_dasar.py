# Latihan Praktikum 3: GUI Dasar (Label, Entry, Button Tampilkan & Hapus)
import tkinter as tk
from tkinter import messagebox


class AplikasiEntrySederhana:
    def __init__(self, root):
        self.root = root
        self.root.title("Latihan GUI Dasar")
        self.root.geometry("350x210")

        self.label = tk.Label(root, text="Masukkan Teks:", font=("Arial", 12))
        self.label.pack(pady=10)

        self.entry = tk.Entry(root, width=32, font=("Arial", 11))
        self.entry.pack(pady=8)

        frame_btn = tk.Frame(root)
        frame_btn.pack(pady=12)

        self.btn_tampil = tk.Button(frame_btn, text="Tampilkan Pesan", command=self.tampilkan_pesan)
        self.btn_tampil.pack(side=tk.LEFT, padx=6)

        self.btn_hapus = tk.Button(frame_btn, text="Hapus Entry", command=self.hapus_entry)
        self.btn_hapus.pack(side=tk.LEFT, padx=6)

    def tampilkan_pesan(self):
        isi = self.entry.get().strip()
        if isi:
            messagebox.showinfo("Isi Entry", f"Anda mengetik: {isi}")
        else:
            messagebox.showwarning("Peringatan", "Entry masih kosong!")

    def hapus_entry(self):
        self.entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiEntrySederhana(root)
    root.mainloop()
