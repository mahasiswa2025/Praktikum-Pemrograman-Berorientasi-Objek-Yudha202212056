# Latihan Praktikum 2: Method Overriding
import math


class Bentuk:
    def luas(self):
        return 0


class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi


class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return round(math.pi * (self.jari_jari ** 2), 2)


if __name__ == "__main__":
    bentuk_umum = Bentuk()
    persegi = Persegi(6)
    lingkaran = Lingkaran(7)

    daftar_bentuk = [
        ("Bentuk Umum", bentuk_umum),
        ("Persegi (sisi=6)", persegi),
        ("Lingkaran (r=7)", lingkaran),
    ]

    for nama, objek in daftar_bentuk:
        print(f"Luas {nama}: {objek.luas()}")
