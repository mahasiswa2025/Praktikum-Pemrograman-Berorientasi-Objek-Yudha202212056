# Latihan Praktikum 2: Special Methods (__len__, __eq__, sorted)
class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __len__(self):
        return len(self.nama)

    def __eq__(self, other):
        if isinstance(other, Mahasiswa):
            return self.nilai == other.nilai
        return False

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor


if __name__ == "__main__":
    m1 = Mahasiswa("Yudha Achmad", 85)
    m2 = Mahasiswa("Nasyah Dheamita", 92)
    m3 = Mahasiswa("Rizky Pratama", 85)

    print("=== Representasi String ===")
    print(m1)
    print(m2)
    print(m3)

    print("\n=== Panjang Nama (__len__) ===")
    print(f"Panjang nama {m1.nama}: {len(m1)} karakter")
    print(f"Panjang nama {m2.nama}: {len(m2)} karakter")

    print("\n=== Perbandingan Kesetaraan Nilai (==) ===")
    print(f"m1 == m2 ({m1.nilai} == {m2.nilai}): {m1 == m2}")
    print(f"m1 == m3 ({m1.nilai} == {m3.nilai}): {m1 == m3}")

    print("\n=== Operasi Matematika ===")
    print("m1 + m2 =", m1 + m2)
    print("m1 * 2  =", m1 * 2)

    print("\n=== Pengurutan dengan sorted() ===")
    list_mahasiswa = [m2, m1, m3]
    for m in sorted(list_mahasiswa, key=lambda x: x.nilai):
        print(m)
