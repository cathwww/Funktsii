# import Minu_Oma_Module
from Minu_Oma_Module import *

#tervita() funktsiooni kasutamine
tervita("Kasutaja")
nimi1=input("Sisesta oma nimi: ")
tervita(nimi1)

#summa() funtksiooni kasutamine
a=int(input("Sisesta esimene arv: "))
b=int(input("Sisesta teine arv: "))
tulemus=summa(a, b)
print(f"Kahe arvu summa on: {tulemus}")

tulemus=summa(5, 10)
print(f"Kahe arvu summa on: {tulemus}")

hind_kaibemaksuga=arvuta_käibemaks()
print(f"Hind käibemaksuga on: {hind_kaibemaksuga}")

hind = float(input("Sisesta hind: "))
hind_k_l = arvuta_käibemaks_lambda(hind)
print(f"Hind käibemaksuga (lambda) on: {hind_k_l}")

opilased = [("Mari", 17)], ("Juku", 15), ("Anu", 16)]
print(sorted(opilased, key=lambda o: o[1]))  #vanuse järgi
print(max(opilased, key=lambda o: o[1]))   # vanim