# Latihan Praktikum 1: Abstraction (Menambahkan Persegi dan parameter warna pada PersegiPanjang)
from abc import ABC, abstractmethod
import math


class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        pass

    @abstractmethod
    def keliling(self):
        pass


class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

    def keliling(self):
        return 2 * math.pi * self.jari_jari


class PersegiPanjang(Bentuk):
    def __init__(self, panjang, lebar, warna="Putih"):
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna

    def luas(self):
        return self.panjang * self.lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)

    def info(self):
        return (
            f"Persegi Panjang (Warna: {self.warna}, "
            f"Panjang: {self.panjang}, Lebar: {self.lebar})"
        )


class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi

    def keliling(self):
        return 4 * self.sisi


if __name__ == "__main__":
    l = Lingkaran(5)
    pp = PersegiPanjang(4, 3, warna="Biru")
    psg = Persegi(6)

    print(f"Luas Lingkaran: {l.luas():.2f}")
    print(f"Keliling Lingkaran: {l.keliling():.2f}")

    print(f"\n{pp.info()}")
    print(f"Luas Persegi Panjang: {pp.luas()}")
    print(f"Keliling Persegi Panjang: {pp.keliling()}")

    print(f"\nPersegi (sisi={psg.sisi}):")
    print(f"Luas Persegi: {psg.luas()}")
    print(f"Keliling Persegi: {psg.keliling()}")
