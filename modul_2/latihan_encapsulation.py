# Latihan Praktikum 1: Encapsulation & Method classify()
class Student:
    def __init__(self, sid, name, gpa=0.0):
        self.sid = sid          # public
        self.name = name        # public
        self._credits = 0       # protected
        self.__gpa = gpa        # private

    def get_gpa(self):
        return self.__gpa

    def set_gpa(self, value):
        if not (0.0 <= value <= 4.0):
            raise ValueError("GPA harus antara 0.0 dan 4.0")
        self.__gpa = round(value, 2)

    def add_credits(self, n):
        if n < 0:
            raise ValueError("credits tidak boleh negatif")
        self._credits += n

    def classify(self):
        if self.__gpa >= 3.5:
            return "Cum Laude"
        elif self.__gpa >= 2.5:
            return "Good"
        else:
            return "Remedial"


if __name__ == "__main__":
    s1 = Student("202212056", "Yudha Achmad", 3.75)
    s2 = Student("202212057", "Nasyah Dheamita", 3.10)
    s3 = Student("202212058", "Rizky Pratama", 2.25)

    for s in [s1, s2, s3]:
        s.add_credits(20)
        print(f"NIM: {s.sid} | Nama: {s.name} | GPA: {s.get_gpa():.2f} | SKS: {s._credits} | Klasifikasi: {s.classify()}")

    print("\n--- Update GPA Mahasiswa 3 ---")
    s3.set_gpa(3.55)
    print(f"NIM: {s3.sid} | Nama: {s3.name} | GPA Baru: {s3.get_gpa():.2f} | Klasifikasi Baru: {s3.classify()}")
