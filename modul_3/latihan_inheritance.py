# Latihan Praktikum 1: Inheritance & super()
class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun"


class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return f"Mahasiswa: {self.nama} (NIM: {self.nim}), Umur: {self.umur} tahun"


if __name__ == "__main__":
    p = Person("Budi Santoso", 30)
    m1 = Mahasiswa("Yudha Achmad", 22, "202212056")
    m2 = Mahasiswa("Nasyah Dheamita", 21, "202212057")

    print(p.info())
    print(m1.info())
    print(m2.info())
