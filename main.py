# Sukurkite Funkciją kuri priima du kintamuosius, skaičius. Juos susumuoja ir atspausdina.
def skaiciu_suma(a, b):
    return a + b
rez = skaiciu_suma(7, 4)
print("Suma:", rez)
# Sukurkite Funkciją kuri vadinasi PISq. Funkcija gražina reikšmę.
# Reikšmė yra : 9.8596;
# Gautą reikšmę atspausdinkite.
def PISq():
    return 9.8596
reiksme =PISq()
print("PISq:" , reiksme)
def daugyba (a,b):
    return a * b
g_rezultatas = daugyba (9, 10)
print("rezultatas", g_rezultatas)


def spausdink_masyva(masyvas):
    for narys in masyvas:
        print(narys)

    skaiciai = [4, 7, 10, 13, 16]
    spausdink_masyva(skaiciai)
# Sukurkite Funkciją kuri priima du kintamuosius, min ir max reikšmėms nustatyti
# ir sugeneruoja random int skaičių ir jį gražintų.
import random

def atsitiktinis_skaicius(min_reiksme, max_reiksme):
    skaicius = random.randint(min_reiksme, max_reiksme)
    return skaicius
rezultatas = atsitiktinis_skaicius(15, 96)
print("Sugeneruotas atsitiktinis skaičius nuo 15 iki 96:", rezultatas)
# Sukurkite Funkciją kuri sugeneruotų random skaičių masyvą ir jį gražintų.
#import random

# Sukurkite Funkciją kuri sugeneruotų random skaičių
# masyvą ir jį gražintų. Funkcija priima tris kintamuosius, min, max ir length
# reikšmėms nustatyti.


def generuok_random_masyva(min_reiksme, max_reiksme, length):
    masyvas = []
    for _ in range(length):
        skaicius = random.randint(min_reiksme, max_reiksme)
        masyvas.append(skaicius)
    return masyvas
rezultatas = generuok_random_masyva(1, 3, 5)
print("Sugeneruotas masyvas:", rezultatas)
import random
def g_random_mas(min_reiksme, max_reiksme, length):
    masyvas = []
    for _ in range(length):
        skaicius = random.randint(min_reiksme, max_reiksme)
        masyvas.append(skaicius)
    return masyvas
def suma_masyvo(masyvas):
    return sum(masyvas)
rezultatas = generuok_random_masyva(1, 3, 5)
print("Sugeneruotas masyvas:", rezultatas)
suma = suma_masyvo(rezultatas)
print("Masyvo elementų suma:", suma)
import random
def g_random_mas(min_reiksme, max_reiksme, length):
    masyvas = []
    for _ in range(length):
        skaicius = random.randint(min_reiksme, max_reiksme)
        masyvas.append(skaicius)
    return masyvas
def vidurkis_masyvo(masyvas):
    if len(masyvas) == 0:
        return 0
    return sum(masyvas) / len(masyvas)
masyvas = generuok_random_masyva(1, 3, 5)
print("Sugeneruotas masyvas:", masyvas)
vid = vidurkis_masyvo(masyvas)
print("Masyvo elementų vidurkis:", round(vid, 2))
# Sukurkite Funkciją kuri priimtų du skaičius ir
# atspausdintų stačiakampį užpildytą žvaigždutėmis.
# Pirmas skaičius- išoriniam ciklui, antras vidiniam.


def skaiciuoti_sakini(sakinys):
    simboliu = len(sakinys)
    tarpu = sakinys.count(" ")
    print(f"Sakinyje yra {simboliu} simbolių ir {tarpu} tarpų.")
sak = "Šiandien labai graži diena"
skaiciuoti_sakini(sak)
def uzk_sakinis(sakinys):
    kodavimas = sakinys[::-1]
    return kodavimas
rezultatas = uzk_sakinis("Naglis")
print(rezultatas)
def spausdinti_sveikus(masyvas):
    for x in masyvas:
        if type(x) == int:
            print(x)
duomenys = [10, 2.5, "Labas", 7, 3.14, 42]
spausdinti_sveikus(duomenys)
def word_count(tekstas):
    zodziai = tekstas.split()   # padalina tekstą pagal tarpus
    return len(zodziai)
sakinys = "Šiandien labai graži diena"
kiek = word_count(sakinys)
print("Žodžių skaičius:", kiek)
def filtruoti_masyva(masyvas, poriniai=True):
    if poriniai:
        return [x for x in masyvas if x % 2 == 0]  # paliekam tik porinius
    else:
        return [x for x in masyvas if x % 2 != 0]
    skaiciai = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
skaiciai = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Poriniai:", filtruoti_masyva(skaiciai, True))
print("Neporiniai:", filtruoti_masyva(skaiciai, False))
def number_is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
print(number_is_prime(2))
print(number_is_prime(4))
print(number_is_prime(17))
print(number_is_prime(1))







