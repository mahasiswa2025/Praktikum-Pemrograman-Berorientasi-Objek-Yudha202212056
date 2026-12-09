# ==============================================================================
# SEKOLAH TINGGI TEKNOLOGI BONTANG (STITEK)
# PROGRAM STUDI TEKNIK INFORMATIKA
# Praktikum : Pemrograman Berorientasi Objek (PBO)
# Modul 4   : Abstraction & Special Methods
# File      : tugas_praktikum.py
# ==============================================================================
from abc import ABC, abstractmethod


class PoinTidakValidError(Exception):
    """Custom exception jika poin bernilai negatif."""
    pass


class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass


class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        if poin < 0:
            raise PoinTidakValidError("Poin tidak boleh bernilai negatif!")
        self.poin = poin

    def akses(self):
        return f"Member {self.nama} memiliki hak akses penuh ke fitur premium."

    def __str__(self):
        return f"Member: {self.nama} - Poin: {self.poin}"

    def __add__(self, other):
        if isinstance(other, Member):
            return self.poin + other.poin
        raise TypeError("Penjumlahan hanya didukung antar objek Member.")

    def __len__(self):
        return len(self.nama)


def input_poin(nama_member):
    while True:
        raw = input(f"Masukkan poin untuk {nama_member}: ").strip()
        try:
            if raw == "":
                raise ValueError("Input tidak boleh kosong!")
            nilai = int(raw)
            if nilai < 0:
                raise PoinTidakValidError("Poin tidak boleh negatif! Silakan masukkan >= 0.")
            return nilai
        except ValueError as ve:
            print(f"[ValueError] Input harus berupa angka bulat valid ({ve}).")
        except PoinTidakValidError as pe:
            print(f"[PoinTidakValidError] {pe}")


if __name__ == "__main__":
    print("=== PROGRAM MANAJEMEN POIN MEMBER ===")
    poin1 = input_poin("Yudha Achmad")
    poin2 = input_poin("Nasyah Dheamita")

    m1 = Member("Yudha Achmad", poin1)
    m2 = Member("Nasyah Dheamita", poin2)

    print("\n=== INFORMASI MEMBER ===")
    print(m1)
    print(m2)
    print(m1.akses())
    print(m2.akses())

    print("\n=== SPECIAL METHODS ===")
    print(f"Jumlah poin (m1 + m2) : {m1 + m2}")
    print(f"Panjang nama m1       : {len(m1)} karakter")
    print(f"Panjang nama m2       : {len(m2)} karakter")
