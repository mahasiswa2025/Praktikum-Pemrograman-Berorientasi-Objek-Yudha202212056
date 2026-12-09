# Latihan Praktikum 4: Relasi Antar Class
class Nilai:
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []  # agregasi

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)

    def rata_rata(self):
        if not self.daftar_nilai:
            return 0.0
        return sum(n.skor for n in self.daftar_nilai) / len(self.daftar_nilai)


class MataKuliah:
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama


class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = []  # agregasi

    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)


class Universitas:
    def __init__(self, nama):
        self.nama = nama
        self.programs = []  # composition

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


def report_program(prodi: ProgramStudi, semua_mahasiswa: list[Mahasiswa]):
    print(f"Program Studi: {prodi.nama}")
    print("Matakuliah:", ", ".join([mk.kode for mk in prodi.daftar_matakuliah]) or "-")
    print("Mahasiswa dan rata-rata nilai:")
    for m in semua_mahasiswa:
        relevan = [n for n in m.daftar_nilai if any(n.kode_mk == mk.kode for mk in prodi.daftar_matakuliah)]
        if relevan:
            avg = sum(n.skor for n in relevan) / len(relevan)
            print(f"  {m.nim} - {m.nama}: {round(avg, 2)}")
    print("-" * 45)


if __name__ == "__main__":
    uni = Universitas("STITEK Bontang")

    # a. Program Studi awal + 2 Program Studi baru
    prodi_ti = uni.buat_program("Teknik Informatika")
    prodi_si = uni.buat_program("Sistem Informasi")
    prodi_te = uni.buat_program("Teknik Elektro")

    # b. Tambahkan minimal 2 Mata Kuliah pada masing-masing Program Studi
    prodi_ti.tambah_matakuliah(MataKuliah("TI101", "Pemrograman Dasar"))
    prodi_ti.tambah_matakuliah(MataKuliah("TI102", "Struktur Data"))

    prodi_si.tambah_matakuliah(MataKuliah("SI201", "Sistem Informasi Manajemen"))
    prodi_si.tambah_matakuliah(MataKuliah("SI202", "Analisis Desain Sistem"))

    prodi_te.tambah_matakuliah(MataKuliah("TE301", "Rangkaian Listrik"))
    prodi_te.tambah_matakuliah(MataKuliah("TE302", "Mikrokontroler"))

    # c. Buat 3 Mahasiswa dan tambahkan objek Nilai
    m1 = Mahasiswa("202212056", "Yudha Achmad")
    m2 = Mahasiswa("202212057", "Nasyah Dheamita")
    m3 = Mahasiswa("202212058", "Rizky Pratama")

    m1.tambah_nilai(Nilai("TI101", 88))
    m1.tambah_nilai(Nilai("TI102", 84))
    m1.tambah_nilai(Nilai("SI201", 80))

    m2.tambah_nilai(Nilai("TI101", 92))
    m2.tambah_nilai(Nilai("SI201", 86))
    m2.tambah_nilai(Nilai("SI202", 90))

    m3.tambah_nilai(Nilai("TE301", 79))
    m3.tambah_nilai(Nilai("TE302", 85))

    daftar_mhs = [m1, m2, m3]

    # d. Tampilkan daftar mata kuliah dari setiap Program Studi
    print("=== DAFTAR MATA KULIAH PER PROGRAM STUDI ===")
    for prodi in uni.programs:
        mk_str = ", ".join(f"{mk.kode} ({mk.nama})" for mk in prodi.daftar_matakuliah)
        print(f"- {prodi.nama}: {mk_str}")

    # e & f. Tampilkan daftar nilai dan rata-rata nilai setiap mahasiswa
    print("\n=== DAFTAR NILAI & RATA-RATA MAHASISWA ===")
    for m in daftar_mhs:
        nilai_str = ", ".join(f"{n.kode_mk}: {n.skor}" for n in m.daftar_nilai)
        print(f"- {m.nim} | {m.nama} -> [{nilai_str}] | Rata-rata: {m.rata_rata():.2f}")

    # g. Panggil report_program untuk setiap Program Studi
    print("\n=== REPORT PROGRAM STUDI ===")
    for prodi in uni.programs:
        report_program(prodi, daftar_mhs)
