# Latihan Praktikum 4: Composition
class Penulis:
    def __init__(self, nama):
        self.nama = nama


class Buku:
    def __init__(self, judul, tahun, penulis: Penulis):
        self.judul = judul
        self.tahun = tahun
        self.penulis = penulis  # Composition

    def info(self):
        return f"Buku '{self.judul}' ({self.tahun}) ditulis oleh {self.penulis.nama}"


if __name__ == "__main__":
    penulis1 = Penulis("Tere Liye")
    buku1 = Buku("Bumi", 2014, penulis1)

    # Mengakses data penulis dari objek buku
    print(buku1.info())
    print(f"Nama Penulis (akses langsung via buku1.penulis.nama): {buku1.penulis.nama}")
