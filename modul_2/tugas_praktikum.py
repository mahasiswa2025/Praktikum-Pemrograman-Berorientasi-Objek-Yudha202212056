# ==============================================================================
# SEKOLAH TINGGI TEKNOLOGI BONTANG (STITEK)
# PROGRAM STUDI TEKNIK INFORMATIKA
# Praktikum : Pemrograman Berorientasi Objek (PBO)
# Modul 2   : Encapsulation & Access Modifier
# File      : tugas_praktikum.py (Sistem Perpustakaan Sederhana)
# ==============================================================================

class Buku:
    def __init__(self, judul: str, penulis: str, kode_buku: str, stok: int, lokasi_rak: str):
        # Atribut Public
        self.judul = judul
        self.penulis = penulis
        self.kode_buku = kode_buku
        # Atribut Protected
        self._stok = stok
        # Atribut Private
        self.__lokasi_rak = lokasi_rak

    # Getter dan Setter Private (__lokasi_rak)
    def get_lokasi_rak(self):
        return self.__lokasi_rak

    def set_lokasi_rak(self, lokasi_baru: str):
        if not lokasi_baru or not lokasi_baru.strip():
            raise ValueError("Lokasi rak tidak boleh kosong.")
        self.__lokasi_rak = lokasi_baru

    # Method pengelolaan stok
    def tambah_stok(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah penambahan stok harus positif.")
        self._stok += jumlah
        return self._stok

    def kurangi_stok(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah pengurangan stok harus positif.")
        if jumlah > self._stok:
            raise ValueError(f"Stok buku '{self.judul}' tidak mencukupi (tersedia: {self._stok}).")
        self._stok -= jumlah
        return self._stok

    def get_stok(self):
        return self._stok


class Perpustakaan:
    """Class induk dengan relasi Composition terhadap Buku (Perpustakaan memiliki/membuat Buku)."""
    def __init__(self, nama: str):
        self.nama = nama
        self.koleksi_buku = []  # Composition

    def tambah_buku(self, judul: str, penulis: str, kode_buku: str, stok: int, lokasi_rak: str) -> Buku:
        buku = Buku(judul, penulis, kode_buku, stok, lokasi_rak)
        self.koleksi_buku.append(buku)
        return buku

    def info_koleksi(self):
        print(f"=== DAFTAR BUKU {self.nama.upper()} ===")
        for b in self.koleksi_buku:
            print(
                f"[{b.kode_buku}] {b.judul} - {b.penulis} | "
                f"Stok: {b.get_stok()} | Rak: {b.get_lokasi_rak()}"
            )


class Peminjaman:
    """Class Peminjaman memiliki relasi Association dengan Buku."""
    def __init__(self, buku: Buku, tanggal_pinjam: str, tanggal_kembali: str = "-", status: str = "Dipinjam"):
        self.buku = buku                 # Association ke objek Buku
        self.kode_buku = buku.kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.status = status

    def info_peminjaman(self):
        return (
            f"Kode: {self.kode_buku} ({self.buku.judul}) | "
            f"Tgl Pinjam: {self.tanggal_pinjam} | "
            f"Tgl Kembali: {self.tanggal_kembali} | "
            f"Status: {self.status}"
        )


class Anggota:
    """Class Anggota memiliki relasi Aggregation terhadap Peminjaman."""
    def __init__(self, id_anggota: str, nama: str, maks_pinjam: int = 3, status_aktif: bool = True):
        # Atribut Public
        self.id_anggota = id_anggota
        self.nama = nama
        # Atribut Protected
        self._maks_pinjam = maks_pinjam
        # Atribut Private
        self.__status_aktif = status_aktif
        # Aggregation
        self.daftar_peminjaman = []

    # Getter dan Setter Private (__status_aktif)
    def get_status(self):
        return "Aktif" if self.__status_aktif else "Non-Aktif"

    def set_status(self, status_baru: bool):
        if not isinstance(status_baru, bool):
            raise ValueError("Status aktif harus berupa nilai boolean (True/False).")
        self.__status_aktif = status_baru

    def pinjam_buku(self, buku: Buku, tanggal_pinjam: str):
        if not self.__status_aktif:
            print(f"[GAGAL] Anggota {self.nama} berstatus Non-Aktif.")
            return None

        sedang_dipinjam = [p for p in self.daftar_peminjaman if p.status == "Dipinjam"]
        if len(sedang_dipinjam) >= self._maks_pinjam:
            print(f"[GAGAL] {self.nama} telah mencapai batas maksimal peminjaman ({self._maks_pinjam} buku).")
            return None

        buku.kurangi_stok(1)
        peminjaman = Peminjaman(buku, tanggal_pinjam)
        self.daftar_peminjaman.append(peminjaman)
        print(f"[SUKSES] {self.nama} meminjam '{buku.judul}' pada {tanggal_pinjam}.")
        return peminjaman

    def kembalikan_buku(self, kode_buku: str, tanggal_kembali: str):
        for p in self.daftar_peminjaman:
            if p.kode_buku == kode_buku and p.status == "Dipinjam":
                p.status = "Dikembalikan"
                p.tanggal_kembali = tanggal_kembali
                p.buku.tambah_stok(1)
                print(f"[SUKSES] {self.nama} mengembalikan '{p.buku.judul}' pada {tanggal_kembali}.")
                return True
        print(f"[GAGAL] Tidak ada peminjaman aktif untuk kode buku {kode_buku} atas nama {self.nama}.")
        return False

    def info_anggota(self):
        return (
            f"ID: {self.id_anggota} | Nama: {self.nama} | "
            f"Maks Pinjam: {self._maks_pinjam} | Status: {self.get_status()}"
        )


# ==============================================================================
# DEMONSTRASI PROGRAM PERPUSTAKAAN
# ==============================================================================
if __name__ == "__main__":
    perpus = Perpustakaan("Perpustakaan STITEK Bontang")

    # 1. Buat 3 buku (Composition: dibuat melalui Perpustakaan)
    b1 = perpus.tambah_buku("Pemrograman Python", "Guido van Rossum", "BK001", 4, "Rak A1")
    b2 = perpus.tambah_buku("Clean Code", "Robert C. Martin", "BK002", 3, "Rak B2")
    b3 = perpus.tambah_buku("Struktur Data", "Mark Allen Weiss", "BK003", 2, "Rak C1")

    # 2. Buat 2 anggota
    a1 = Anggota("A001", "Yudha Achmad", maks_pinjam=3, status_aktif=True)
    a2 = Anggota("A002", "Nasyah Dheamita", maks_pinjam=2, status_aktif=True)

    print("=== 1. KONDISI AWAL BUKU & ANGGOTA ===")
    perpus.info_koleksi()
    print("\n=== INFORMASI ANGGOTA ===")
    print(a1.info_anggota())
    print(a2.info_anggota())

    # 3. Anggota 1 pinjam 2 buku
    print("\n=== 2. PROSES PEMINJAMAN ===")
    a1.pinjam_buku(b1, "2026-12-01")
    a1.pinjam_buku(b2, "2026-12-01")

    # 4. Anggota 2 pinjam 1 buku
    a2.pinjam_buku(b3, "2026-12-02")

    # 5. Pengembalian buku oleh Anggota 1
    print("\n=== 3. PROSES PENGEMBALIAN BUKU ===")
    a1.kembalikan_buku("BK001", "2026-12-05")

    # Demonstrasi output akhir sesuai ketentuan modul
    print("\n=== 4. LAPORAN AKHIR PERPUSTAKAAN ===")
    perpus.info_koleksi()

    print("\n=== INFORMASI ANGGOTA ===")
    print(a1.info_anggota())
    print(a2.info_anggota())

    print("\n=== DAFTAR PEMINJAMAN MASING-MASING ANGGOTA ===")
    for anggota in [a1, a2]:
        print(f"Anggota: {anggota.nama} ({anggota.id_anggota})")
        for p in anggota.daftar_peminjaman:
            print(f"  - {p.info_peminjaman()}")
