# Latihan Praktikum 4: Konversi Suhu (Celsius ke Fahrenheit) dengan OOP GUI
import tkinter as tk
from tkinter import messagebox


class KonversiSuhuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu (Celsius -> Fahrenheit)")
        self.root.geometry("360x220")

        tk.Label(root, text="Konverter Celsius ke Fahrenheit", font=("Arial", 13, "bold")).pack(pady=10)

        frame_input = tk.Frame(root)
        frame_input.pack(pady=5)

        tk.Label(frame_input, text="Suhu (°C):", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)
        self.entry_celsius = tk.Entry(frame_input, width=18, font=("Arial", 11))
        self.entry_celsius.pack(side=tk.LEFT, padx=5)

        self.btn_konversi = tk.Button(root, text="Konversi", font=("Arial", 11), command=self.konversi)
        self.btn_konversi.pack(pady=10)

        self.label_hasil = tk.Label(root, text="Hasil: - °F", font=("Arial", 12, "bold"), fg="#1f4e79")
        self.label_hasil.pack(pady=8)

    def konversi(self):
        raw = self.entry_celsius.get().strip()
        if not raw:
            messagebox.showwarning("Peringatan", "Masukkan nilai suhu Celsius terlebih dahulu!")
            return
        try:
            celsius = float(raw)
            fahrenheit = (celsius * 9 / 5) + 32
            self.label_hasil.config(text=f"Hasil: {fahrenheit:.2f} °F")
        except ValueError:
            messagebox.showerror("Input Tidak Valid", "Harap masukkan angka yang valid!")


if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhuApp(root)
    root.mainloop()
