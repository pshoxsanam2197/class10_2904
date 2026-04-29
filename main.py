# 3-m
class Avtomobil:
    def __init__(self, model, yil, tezlik):
        self.model = model
        self.yil = yil
        self.tezlik =tezlik
    def malumot(self):
        print(f"Model: {self.model}")
        print(f"Yil: {self.yil}")
        print(f"Tezlik: {self.tezlik}")

    def tezlik_oshir(self,tezlik):
        if tezlik > 100:
            print("...")
        else:
            print("Tezlik oshdi")

a1 = Avtomobil("Malibu", 2022, 280)
a1.malumot()
print()
a1.tezlik_oshir(110)
a1.malumot()
4. Bank Hisobi

# 4-m
class BankHisob:
    def __init__(self, egasi, balans):
        self.egasi = egasi
        self.balans = balans

    def balansni_kor(self):
       print( f"Balans: {self.balans} so'm")

    def pul_qosh(self, summa):
        self.balans += summa

b1 = BankHisob("Ali", 100000)
b1.pul_qosh(50000)

print(b1.balansni_kor())
