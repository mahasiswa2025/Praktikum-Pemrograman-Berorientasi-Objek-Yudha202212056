# Latihan Praktikum 1: Collections of Objects (Buku)
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"'{self.judul}' oleh {self.penulis} ({self.tahun})"


def cari_berdasarkan_penulis(daftar_buku, penulis_dicari):
    hasil = []
    for buku in daftar_buku:
        if penulis_dicari.lower() in buku.penulis.lower():
            hasil.append(buku)
    return hasil


if __name__ == "__main__":
    daftar_buku = [
        Buku("Bumi", "Tere Liye", 2014),
        Buku("Bulan", "Tere Liye", 2015),
        Buku("Laskar Pelangi", "Andrea Hirata", 2005),
        Buku("Clean Code", "Robert C. Martin", 2008),
        Buku("Pemrograman Python", "Yudha Achmad", 2025),
    ]

    print("=== Daftar Semua Buku ===")
    for b in daftar_buku:
        print(f"- {b.info()}")

    kata_kunci = "Tere Liye"
    hasil_cari = cari_berdasarkan_penulis(daftar_buku, kata_kunci)
    print(f"\n=== Hasil Pencarian Penulis '{kata_kunci}' ===")
    if hasil_cari:
        for b in hasil_cari:
            print(f"- {b.info()}")
    else:
        print("Buku tidak ditemukan.")
