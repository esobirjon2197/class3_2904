# 3-m
class Avtomabil:
    def __init__(self, madel, yil, tezlik):
        self.madel = madel
        self.yil = yil
        self.tezlik = tezlik

    def malumot(self):
        print(f"Madeli: {self.madel}")
        print(f"Yili: {self.yil}")
        print(f"Tezliki: {self.tezlik}")

    def tezlikni_oshir(self):
        if self.tezlik <= 50:
            print("Tezlikni oshir")
        else:
            print("Tezlikni kamaytir")

a1 = Avtomabil("BMW", 2017, 200)
a1.malumot()
a1.tezlikni_oshir()

# 4-m
class Bank:
    def __init__(self, egasi, balnce):
        self.egasi =  egasi
        self.balance = balnce

    def blancni_kor(self):
        print(f"Egasi: {self.egasi}")
        print(f"Balnce: {self.balance}")

    def pul_qosh(self, qosh):
        self.balance += qosh

b1 = Bank("Ali", 1000)
b1.blancni_kor()

b1.pul_qosh(1000)
b1.blancni_kor()
