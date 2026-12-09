# Latihan Praktikum 3: Access Modifier (Public, Protected, Private)
class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim              # public
        self.nama = nama            # public
        self._semester = semester   # protected
        self.__ipk = ipk            # private

    # Getter dan Setter untuk protected (_semester)
    def get_semester(self):
        return self._semester

    def set_semester(self, semester_baru):
        if not (1 <= semester_baru <= 14):
            raise ValueError("Semester harus berada di antara 1 sampai 14.")
        self._semester = semester_baru

    # Getter dan Setter untuk private (__ipk)
    def get_ipk(self):
        return self.__ipk

    def set_ipk(self, ipk_baru):
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus berada di antara 0.0 dan 4.0.")
        self.__ipk = round(ipk_baru, 2)


if __name__ == "__main__":
    # Membuat 2 objek Mahasiswa
    mhs1 = Mahasiswa("202212056", "Yudha Achmad", 9, 3.72)
    mhs2 = Mahasiswa("202212057", "Nasyah Dheamita", 5, 3.55)

    print("=== Data Awal Mahasiswa ===")
    for m in [mhs1, mhs2]:
        print(f"NIM: {m.nim} | Nama: {m.nama} | Semester: {m.get_semester()} | IPK: {m.get_ipk()}")

    # Mengganti semester dan IPK menggunakan setter
    mhs1.set_semester(10)
    mhs1.set_ipk(3.85)

    mhs2.set_semester(6)
    mhs2.set_ipk(3.70)

    print("\n=== Data Setelah Perubahan Semester dan IPK ===")
    for m in [mhs1, mhs2]:
        print(f"NIM: {m.nim} | Nama: {m.nama} | Semester: {m.get_semester()} | IPK: {m.get_ipk()}")
