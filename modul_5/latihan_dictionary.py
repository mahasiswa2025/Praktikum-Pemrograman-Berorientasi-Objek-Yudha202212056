# Latihan Praktikum 2: Dictionary of Objects (Pelanggan)
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"[{self.id_pelanggan}] {self.nama} ({self.email})"


def tambah_pelanggan(data_pelanggan, pelanggan):
    if pelanggan.id_pelanggan in data_pelanggan:
        print(f"[GAGAL] ID {pelanggan.id_pelanggan} sudah terdaftar.")
    else:
        data_pelanggan[pelanggan.id_pelanggan] = pelanggan
        print(f"[SUKSES] Pelanggan {pelanggan.nama} ditambahkan.")


def hapus_pelanggan(data_pelanggan, id_pelanggan):
    if id_pelanggan in data_pelanggan:
        terhapus = data_pelanggan.pop(id_pelanggan)
        print(f"[SUKSES] Pelanggan {terhapus.nama} ({id_pelanggan}) dihapus.")
    else:
        print(f"[GAGAL] Pelanggan dengan ID {id_pelanggan} tidak ditemukan.")


def cari_pelanggan(data_pelanggan, id_pelanggan):
    return data_pelanggan.get(id_pelanggan)


def tampilkan_pelanggan(data_pelanggan):
    print("\n=== Daftar Pelanggan ===")
    if not data_pelanggan:
        print("Belum ada data pelanggan.")
    else:
        for p in data_pelanggan.values():
            print(f"- {p.info()}")


if __name__ == "__main__":
    daftar_pelanggan = {}

    tambah_pelanggan(daftar_pelanggan, Pelanggan("PLG01", "Yudha Achmad", "yudha@stitek.ac.id"))
    tambah_pelanggan(daftar_pelanggan, Pelanggan("PLG02", "Nasyah Dheamita", "nasyah@stitek.ac.id"))
    tambah_pelanggan(daftar_pelanggan, Pelanggan("PLG03", "Rizky Pratama", "rizky@stitek.ac.id"))

    tampilkan_pelanggan(daftar_pelanggan)

    print("\n=== Cari Pelanggan PLG02 ===")
    hasil = cari_pelanggan(daftar_pelanggan, "PLG02")
    print(hasil.info() if hasil else "Tidak ditemukan.")

    print("\n=== Hapus Pelanggan PLG03 ===")
    hapus_pelanggan(daftar_pelanggan, "PLG03")

    tampilkan_pelanggan(daftar_pelanggan)
