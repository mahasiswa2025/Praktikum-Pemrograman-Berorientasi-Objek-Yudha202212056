# Latihan Praktikum 4: Custom Exception
class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass


class UmurTerlaluMudaError(Exception):
    """Kesalahan jika umur kurang dari 5 tahun."""
    pass


class UmurTerlaluTuaError(Exception):
    """Kesalahan jika umur lebih dari 100 tahun."""
    pass


class AkunTidakDiizinkanError(Exception):
    """Kesalahan jika pendaftar berusia di bawah 18 tahun."""
    pass


def set_umur(umur):
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur < 5:
        raise UmurTerlaluMudaError("Umur terlalu muda (minimal 5 tahun)!")
    if umur > 100:
        raise UmurTerlaluTuaError("Umur terlalu tua (maksimal 100 tahun)!")
    return umur


def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError("Pendaftaran ditolak: umur minimal 18 tahun untuk membuat akun.")
    return f"Akun berhasil didaftarkan untuk pengguna berusia {umur} tahun."


if __name__ == "__main__":
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur = set_umur(u)
        except ValueError:
            print("Input harus berupa bilangan bulat!")
        except (UmurTidakValidError, UmurTerlaluMudaError, UmurTerlaluTuaError) as e:
            print(e)
        else:
            print("Umur berhasil disimpan:", umur)
            break

    try:
        print(daftar_akun(umur))
    except AkunTidakDiizinkanError as e:
        print(e)
