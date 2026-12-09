# Latihan Praktikum 2: Konsep Parameter self
class MataKuliah:
    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama
        self.mahasiswa = []

    def tambah_mahasiswa(self, mhs):
        self.mahasiswa.append(mhs)

    def daftar_mahasiswa(self):
        return [m.nama for m in self.mahasiswa]

    def jumlah_mahasiswa(self):
        return len(self.mahasiswa)


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama


if __name__ == "__main__":
    # Membuat 2 mata kuliah
    mk1 = MataKuliah("TI201", "Pemrograman Berorientasi Objek")
    mk2 = MataKuliah("TI202", "Basis Data")

    # Membuat 3 mahasiswa
    m1 = Mahasiswa("202212056", "Yudha Achmad")
    m2 = Mahasiswa("202212057", "Nasyah Dheamita")
    m3 = Mahasiswa("202212058", "Andi Pratama")

    # Mendaftarkan mahasiswa ke masing-masing mata kuliah
    mk1.tambah_mahasiswa(m1)
    mk1.tambah_mahasiswa(m2)
    mk1.tambah_mahasiswa(m3)

    mk2.tambah_mahasiswa(m1)
    mk2.tambah_mahasiswa(m3)

    # Menampilkan daftar mahasiswa dan jumlah mahasiswanya
    for mk in [mk1, mk2]:
        print(f"Mata Kuliah : {mk.kode} - {mk.nama}")
        print(f"Daftar Mhs  : {mk.daftar_mahasiswa()}")
        print(f"Jumlah Mhs  : {mk.jumlah_mahasiswa()} mahasiswa\n")
