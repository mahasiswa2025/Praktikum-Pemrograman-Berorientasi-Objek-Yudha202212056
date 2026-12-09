# ==============================================================================
# SEKOLAH TINGGI TEKNOLOGI BONTANG (STITEK)
# PROGRAM STUDI TEKNIK INFORMATIKA
# Praktikum : Pemrograman Berorientasi Objek (PBO)
# Modul 3   : Inheritance & Polymorphism
# File      : tugas_praktikum.py
# ==============================================================================

class Karyawan:
    """Parent class untuk seluruh entitas karyawan."""
    def __init__(self, nama: str, gaji_pokok: int):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return f"Karyawan {self.nama} | Gaji Pokok: Rp{self.gaji_pokok:,.0f}"


class Manager(Karyawan):
    """Child class Manager mewarisi Karyawan dengan tambahan tunjangan."""
    def __init__(self, nama: str, gaji_pokok: int, tunjangan: int):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    def info_gaji(self):
        gaji_total = self.gaji_pokok + self.tunjangan
        return (
            f"[Manager] {self.nama} | Gaji Pokok: Rp{self.gaji_pokok:,.0f} + "
            f"Tunjangan: Rp{self.tunjangan:,.0f} = Total: Rp{gaji_total:,.0f}"
        )


class Programmer(Karyawan):
    """Child class Programmer mewarisi Karyawan dengan tambahan bonus."""
    def __init__(self, nama: str, gaji_pokok: int, bonus: int):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    def info_gaji(self):
        gaji_total = self.gaji_pokok + self.bonus
        return (
            f"[Programmer] {self.nama} | Gaji Pokok: Rp{self.gaji_pokok:,.0f} + "
            f"Bonus: Rp{self.bonus:,.0f} = Total: Rp{gaji_total:,.0f}"
        )


class Departemen:
    """Class Departemen menggunakan Composition terhadap daftar objek Karyawan."""
    def __init__(self, nama_departemen: str):
        self.nama_departemen = nama_departemen
        self.daftar_karyawan = []  # Composition (list of objects)

    def tambah_karyawan(self, karyawan: Karyawan):
        self.daftar_karyawan.append(karyawan)

    def tampilkan_karyawan(self):
        print(f"=== DAFTAR GAJI KARYAWAN DEPARTEMEN {self.nama_departemen.upper()} ===")
        for idx, k in enumerate(self.daftar_karyawan, 1):
            # Polymorphism: memanggil info_gaji() sesuai tipe class masing-masing
            print(f"{idx}. {k.info_gaji()}")


# Contoh Duck Typing: fungsi dapat menerima objek apa pun yang memiliki method info_gaji()
class KonsultanLepas:
    def __init__(self, nama: str, honor: int):
        self.nama = nama
        self.honor = honor

    def info_gaji(self):
        return f"[Konsultan] {self.nama} | Honor Proyek: Rp{self.honor:,.0f}"


def cetak_info_gaji(obj):
    print(obj.info_gaji())


if __name__ == "__main__":
    # Membuat objek Departemen
    dept_it = Departemen("Teknologi Informasi")

    # Membuat 2 Manager dan 2 Programmer
    mgr1 = Manager("Yudha Achmad", 10000000, 3500000)
    mgr2 = Manager("Nasyah Dheamita", 9500000, 3000000)
    prog1 = Programmer("Rizky Pratama", 7500000, 2000000)
    prog2 = Programmer("Andi Wijaya", 7000000, 1500000)

    # Menambahkan ke dalam departemen
    for k in [mgr1, mgr2, prog1, prog2]:
        dept_it.tambah_karyawan(k)

    # Menampilkan info gaji semua karyawan (Polymorphism via Overriding)
    dept_it.tampilkan_karyawan()

    # Demonstrasi Duck Typing tambahan
    print("\n=== DEMONSTRASI DUCK TYPING (cetak_info_gaji) ===")
    konsultan = KonsultanLepas("Budi Santoso", 5000000)
    cetak_info_gaji(mgr1)
    cetak_info_gaji(prog1)
    cetak_info_gaji(konsultan)
