# Latihan Praktikum 3: Polymorphism & Duck Typing
class Laptop:
    def __init__(self, merk):
        self.merk = merk

    def nyalakan(self):
        return f"Laptop {self.merk} melakukan booting sistem operasi..."


class Smartphone:
    def __init__(self, merk):
        self.merk = merk

    def nyalakan(self):
        return f"Smartphone {self.merk} menyalakan layar dan memuat antarmuka..."


def tes_nyala(obj):
    print(obj.nyalakan())


if __name__ == "__main__":
    laptop = Laptop("ASUS TUF Gaming")
    hp = Smartphone("Samsung Galaxy")

    tes_nyala(laptop)
    tes_nyala(hp)
