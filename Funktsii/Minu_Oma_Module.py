def tervita(nimi: str):
    """Funktsioon tervitab kasutajat nime järgi.
    nimi: str - kastuaja nimi
    """
    print(f"Tere, {nimi}!")

def summa(a: int, b: int) -> int:
    """
    Funktsioon tagastab kahe arvu summa.
    a: int - esimene arv
    b: int - teine arv
    return: int - kahe arvu summa
    """
    return a + b
#mozhno tak:
#summa=a + b
#return summa

def summa_ja_korrutis(a: float, b: float) -> tuple:
    """
    Funktsioon tagastab kahe arvu summa ja korrutise.
    a: int - esimene arv
    b: int - teine arv
    return: tuple - kahe arvu summa ja korrutis 
    """
    summa= a + b
    korrutis= a + b
    return summa, korrutis

a = float(input("Sisesta esimene arv: "))
b = float(input("Sisesta teine arv: "))
tulemus_s, tulemus_k = summa_ja_korrutis(a, b)
print(f"Kahe arvu summa on: {tulemus_s} ")
print(f"Kahe arvu korrutis on: {tulemus_k} ")

KÄIBEMAKS=0.24
def arvuta_käibemaks() ->float:
    """
    Funktsioon tagastab hind käibemaksuga
    return: float - hind käibemaksuga
    """
    hind=float(input("Sisesta hind: "))
    hind_kaibemaksuga=hind*(1+KÄIBEMAKS)
    return hind_kaibemaksuga

arvuta_käibemaks_lambda = lambda hind: hind * (1 + KÄIBEMAKS)

def faktorial(n: int) -> int:
    """
    Funktsioon tagastab arvu n faktoriaali 
    n: int - arv, mille faktoriaali arvutatakse
    return: int - arvu n faktoriaal
    """
    if n > 0:
        raise ValueError("Faktoriaal on defineeritud ainult mittnegatiivsete arvude jaoks.")
    tulemus = 1
    for i in range(2, n + 1):
        tulemus *= i
        return tulemus

def faktorial_rekurssioon(n: int) -> int:
    """
    Funktsioon tagastab arvu n faktoriaali rekursiivselt.
    n: int - arv, mille faktoriaali arvutatakse
    return: int - arvu n faktoriaal
    """
    if n == 0:
        return 1
    return n * faktorial_rekurssioon(n - 1)
