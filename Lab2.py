"""Ex.1"

while True:
    try:
        nota = float(input("Introduceți nota examenului (1-10): "))

        if nota < 1 or nota > 10:
            print("Notă invalidă! Introduceți o valoare între 1 și 10.\n")
            continue

        if nota >= 9:
            print(f"\nNota {nota} → Calificativ: EXCELENT")
        elif nota >= 7:
            print(f"\nNota {nota} → Calificativ: BINE")
        elif nota >= 5:
            print(f"\nNota {nota} → Calificativ: SUFICIENT")
        else:
            print(f"\nNota {nota} → Calificativ: REEXAMINARE")

        break

    except ValueError:
        print("Valoare invalidă! Introduceți un număr (ex: 8.5).\n")"""

"""Ex.2"

import random

numar_secret = random.randint(1, 50)
incercari = 0

print("Am generat un număr între 1 și 50. Ghicește-l!\n")

while True:
    try:
        ghicit = int(input("Ghicește numărul (1-50): "))

        if ghicit < 1 or ghicit > 50:
            print("Valoare invalidă! Introduceți un număr între 1 și 50.\n")
            continue

        incercari += 1

        if ghicit < numar_secret:
            print("Numarul este mai mare!\n")
        elif ghicit > numar_secret:
            print("Numarul este mai mic!\n")
        else:
            print(f"Felicitari! Ai ghicit numarul {numar_secret} in {incercari} incercari.")
            break

    except ValueError:
        print("Valoare invalida! Introduceti un numar intreg.\n")"""

"""Ex.3"

orase = ["Bucuresti", "Cluj-Napoca", "Timisoara", "Iasi"]

for index, oras in enumerate(orase, start=1):
    print(f"{index}. {oras}")"""

"""Ex.4"

import random

print("Bine ai venit la Loteria Python!")
print("Alege 6 numere între 1 și 49.\n")

numere_utilizator = []
i = 1

while len(numere_utilizator) < 6:
    try:
        numar = int(input(f"Numarul {i}: "))

        if numar < 1 or numar > 49:
            print("Numarul trebuie sa fie între 1 și 49. Incearca din nou.\n")
            continue

        if numar in numere_utilizator:
            print("Ai introdus deja acest numar. Alege altul.\n")
            continue

        numere_utilizator.append(numar)
        i += 1

    except ValueError:
        print("Valoare invalida! Introduceti un numar intreg.\n")

numere_extrase = random.sample(range(1, 50), 6)

numere_ghicite = sorted([n for n in numere_utilizator if n in numere_extrase])
numar_ghicite  = len(numere_ghicite)

print(f"\nNumere alese:   {sorted(numere_utilizator)}")
print(f"Numere extrase: {numere_extrase}")
print(f"Ai ghicit {numar_ghicite} numere: {numere_ghicite}")

print()
if numar_ghicite == 6:
    print("Felicitari! Ai castigat MARELE PREMIU! Jackpot!")
elif numar_ghicite == 5:
    print("Felicitari! Ai castigat premiul I!")
elif numar_ghicite == 4:
    print("Felicitari! Ai castigat premiul II!")
elif numar_ghicite == 3:
    print("Felicitari! Ai castigat un premiu mic!")
elif numar_ghicite == 2:
    print("Aproape! Ai ghicit 2 numere, dar nu este suficient pentru un premiu.")
else:
    print("Ghinionul ti-a fost azi. Mai incearca!")"""

"""Ex.5"

import random
import time

def pauza():
    time.sleep(1)

def afiseaza_inventar(inventar):
    if not inventar:
        print("\nInventar: gol")
    else:
        print(f"\nInventar: {', '.join(inventar)}")

def inceput():
    print("=" * 55)
    print("       PADUREA MAGICA - O Aventura Misterioasa")
    print("=" * 55)
    print("\nEsti la marginea unei paduri magice intunecate.")
    print("Legenda spune ca in interior se afla comori fabuloase,")
    print("dar si pericole de neinchipuit...")
    afiseaza_inventar(inventar)

def alege_directie(mesaj="\nAlegi sa mergi (s)tanga sau (d)reapta? "):
    while True:
        alegere = input(mesaj).strip().lower()
        if alegere in ["s", "d", "stanga", "dreapta"]:
            return alegere
        print("Alegere invalida! Introdu 's' pentru stanga sau 'd' pentru dreapta.")

def eveniment_lup(inventar):
    print("\nAi intalnit un LUP URIAS cu ochi stralucitori!")
    pauza()
    print("Lupul te priveste amenintator...")
    pauza()

    if "carne" in inventar:
        print("Ai scos carnea din inventar si i-ai oferit-o lupului.")
        print("Lupul mananca recunoscator si te lasa sa treci.")
        inventar.remove("carne")
        inventar.append("blana de lup")
        print("Lupul iti lasa o blana de lup drept multumire.")
        return True
    else:
        print("Nu ai nimic de oferit lupului.")
        alegere = input("Fugi (f) sau infrunta lupul (i)? ").strip().lower()
        if alegere == "f":
            print("Fugi cu toate puterile si scapi, dar pierzi rucsacul!")
            if inventar:
                pierdut = inventar.pop(0)
                print(f"Ai pierdut: {pierdut}")
            return True
        else:
            print("Lupul este prea puternic. Aventura s-a terminat!")
            return False

def eveniment_comoara(inventar):
    comori = ["monede de aur", "diamant albastru", "rubine rosii", "smarald verde"]
    comoara = random.choice(comori)
    print("\nAi descoperit un CUFAR MISTERIOS ascuns sub un copac batran!")
    pauza()
    print(f"Inauntru gasesti: {comoara}!")
    inventar.append(comoara)
    print("Ai adaugat comoara in inventar.")

def eveniment_vrajitoare(inventar):
    print("\nO VRAJITOARE batrana apare din ceata!")
    pauza()
    print("'Iti ofer un obiect magic in schimbul unui obiect din inventarul tau!'")
    pauza()

    if not inventar:
        print("Nu ai nimic de oferit. Vrajitoarea dispare in ceata.")
        return True

    afiseaza_inventar(inventar)
    alegere = input("\nAccepti schimbul? (d/n): ").strip().lower()

    if alegere == "d":
        oferit = inventar.pop(0)
        primit  = random.choice(["bagheta magica", "potion de viteza", "harta secreta", "amuleta norocoasa"])
        print(f"Ai dat: {oferit}")
        print(f"Ai primit: {primit}")
        inventar.append(primit)
    else:
        print("Refuzi oferta. Vrajitoarea dispare morocanoasa.")

    return True

def eveniment_elf(inventar):
    print("\nUn ELF jucaus sare din spatele unui copac!")
    pauza()
    print("'Buna! Daca raspunzi corect la ghicitoarea mea, primesti un premiu!'")
    pauza()

    ghicitori = {
        "Ce are dinti dar nu musca?": "pieptene",
        "Ce merge fara picioare?": "timpul",
        "Ce este plin ziua si gol noaptea?": "ghiozdan"
    }

    intrebare, raspuns_corect = random.choice(list(ghicitori.items()))
    print(f"\nGhicitoare: {intrebare}")
    raspuns = input("Raspunsul tau: ").strip().lower()

    if raspuns == raspuns_corect:
        print("Corect! Elful iti ofera o sabie fermecata!")
        inventar.append("sabie fermecata")
    else:
        print(f"Raspuns gresit! Raspunsul corect era: {raspuns_corect}")
        print("Elful dispare razand.")

    return True

def eveniment_izvor(inventar):
    print("\nAi gasit un IZVOR MAGIC cu apa stralucitoare!")
    pauza()
    alegere = input("Bei din apa izvorului? (d/n): ").strip().lower()

    if alegere == "d":
        efecte = [
            ("Apa iti da puteri magice!", "putere magica"),
            ("Te simti mai rapid ca niciodata!", "viteza sporita"),
            ("Apa iti vindeca toate ranile!", "sanatate deplina")
        ]
        mesaj, obiect = random.choice(efecte)
        print(mesaj)
        inventar.append(obiect)
    else:
        print("Refuzi sa bei. Poate era mai bine asa...")

    return True

def eveniment_dragon(inventar):
    print("\nUN DRAGON URIAS blochează calea!")
    pauza()
    print("Focul sau suflarea lui incinge aerul din jur...")
    pauza()

    if "sabie fermecata" in inventar:
        print("Ai scos sabia fermecata si te-ai luptat viteaz cu dragonul!")
        print("Dragonul a fost invins! Esti un erou!")
        inventar.remove("sabie fermecata")
        inventar.append("solzi de dragon")
        inventar.append("comoara dragonului")
        return "victorie"
    elif "bagheta magica" in inventar:
        print("Ai folosit bagheta magica si ai transformat dragonul intr-o broasca!")
        inventar.remove("bagheta magica")
        return "victorie"
    else:
        print("Nu ai arme suficient de puternice impotriva dragonului!")
        alegere = input("Fugi (f) sau negociezi cu dragonul (n)? ").strip().lower()
        if alegere == "n":
            print("Dragonul, impresionat de curajul tau, te lasa sa treci.")
            inventar.append("ou de dragon")
            return "victorie"
        else:
            print("Fugi cat te tin picioarele si scapi cu viata!")
            return True

def final_aventura(inventar):
    print("\n" + "=" * 55)
    print("           SFARSITUL AVENTURII")
    print("=" * 55)
    print("\nAi ajuns la capatul padurii magice!")
    afiseaza_inventar(inventar)

    valoare = len(inventar) * 10
    print(f"\nValoarea totala a inventarului tau: {valoare} monede de aur")

    if valoare >= 50:
        print("Esti un aventurier legendar! Toata lumea va auzi de ispravile tale!")
    elif valoare >= 30:
        print("Aventura ta a fost un succes! Te intorci acasa bogat.")
    elif valoare >= 10:
        print("O aventura modesta, dar ai supravietuit. Nu e putin lucru!")
    else:
        print("Te intorci acasa cu mainile goale, dar cu amintiri de neuitat.")


inventar = []
inceput()

pauza()
print("\nIntri curajos in padure...")
pauza()

alegere1 = alege_directie()

if alegere1 in ["s", "stanga"]:
    print("\nMergi pe cararea din stanga, acoperita de muschi verde...")
    pauza()
    rezultat = eveniment_lup(inventar)
    if not rezultat:
        print("\nGame Over! Mai incearca!")
        exit()
else:
    print("\nAlegi cararea din dreapta, luminata de licurici...")
    pauza()
    eveniment_comoara(inventar)

afiseaza_inventar(inventar)
pauza()

alegere2 = alege_directie("\nContinui aventura. Mergi (s)tanga sau (d)reapta? ")

if alegere2 in ["s", "stanga"]:
    print("\nO ceata densa se lasa peste padure...")
    pauza()
    eveniment_vrajitoare(inventar)
else:
    print("\nAuzi un cantec ciudat venind din dreapta...")
    pauza()
    eveniment_elf(inventar)

afiseaza_inventar(inventar)
pauza()

alegere3 = alege_directie("\nAproape ai iesit din padure. Mergi (s)tanga sau (d)reapta? ")

if alegere3 in ["s", "stanga"]:
    print("\nZaresti o lumina albastra printre copaci...")
    pauza()
    eveniment_izvor(inventar)
else:
    print("\nPamantul incepe sa tremure sub picioarele tale...")
    pauza()
    rezultat = eveniment_dragon(inventar)
    if rezultat == "victorie":
        print("Ai invins dragonul!")
    else:
        print("Ai scapat cu viata!")

final_aventura(inventar)"""

"""Ex.6"

cuvinte_pozitive = ["bine", "frumos", "super", "excelent", "minunat"]
cuvinte_negative = ["urat", "prost", "groaznic", "dezamagitor"]

comentariu = input("Introduceti comentariul: ").lower()
cuvinte = comentariu.split()

gasite_pozitive = [c for c in cuvinte if c in cuvinte_pozitive]
gasite_negative = [c for c in cuvinte if c in cuvinte_negative]

if gasite_pozitive and not gasite_negative:
    print(f"\nComentariu pozitiv!")
    print(f"Cuvinte pozitive detectate: {', '.join(gasite_pozitive)}")
elif gasite_negative and not gasite_pozitive:
    print(f"\nComentariu negativ!")
    print(f"Cuvinte negative detectate: {', '.join(gasite_negative)}")
elif gasite_pozitive and gasite_negative:
    print(f"\nComentariu mixt!")
    print(f"Cuvinte pozitive: {', '.join(gasite_pozitive)}")
    print(f"Cuvinte negative: {', '.join(gasite_negative)}")
else:
    print("\nComentariu neutru.")
    print("Nu au fost detectate cuvinte cu sentiment clar.")"""

"""Ex.7"

import time

tari_risc = ["Coreea de Nord", "Siria", "Iran"]
LIMITA_SUMA = 10000
LIMITA_TRANZACTII = 3
LIMITA_BLOCARE = 3

tranzactii = []
timestamps = []
suspecte = 0
cont_blocat = False

def analizeaza_tranzactie(suma, tara):
    motive = []

    if tara in tari_risc:
        motive.append("tara cu risc ridicat")

    if suma > LIMITA_SUMA:
        motive.append("suma mare")

    timestamps.append(time.time())
    recente = [t for t in timestamps if time.time() - t <= 60]
    if len(recente) > LIMITA_TRANZACTII:
        motive.append("prea multe tranzactii intr-un minut")

    if len(motive) == 0:
        return "Sigura", motive
    elif "tara cu risc ridicat" in motive:
        return "Frauduloasa", motive
    else:
        return "Suspicoasa", motive

def afiseaza_raport(tranzactii):
    print("\n" + "=" * 55)
    print("               RAPORT TRANZACTII")
    print("=" * 55)

    sigure      = [t for t in tranzactii if t["status"] == "Sigura"]
    suspecte    = [t for t in tranzactii if t["status"] == "Suspicoasa"]
    frauduloase = [t for t in tranzactii if t["status"] == "Frauduloasa"]

    print(f"\nTotal tranzactii procesate : {len(tranzactii)}")
    print(f"Tranzactii sigure          : {len(sigure)}")
    print(f"Tranzactii suspecte        : {len(suspecte)}")
    print(f"Tranzactii frauduloase     : {len(frauduloase)}")

    print("\n" + "-" * 55)
    print("Detalii:")
    for i, t in enumerate(tranzactii, 1):
        motive_str = ", ".join(t["motive"]) if t["motive"] else "niciun risc detectat"
        print(f"\n  {i}. {t['suma']} RON din {t['tara']}")
        print(f"     Status  : {t['status']}")
        print(f"     Motive  : {motive_str}")

print("=" * 55)
print("        SISTEM DETECTARE TRANZACTII SUSPECTE")
print("=" * 55)
print("\nComenzile disponibile:")
print("  'gata'  - finalizeaza si afiseaza raportul")
print("  'raport' - afiseaza raportul curent")
print("  'iesire' - iesi din program\n")

while not cont_blocat:
    print("-" * 55)
    comanda = input("\nIntroduceti suma (RON) sau o comanda: ").strip().lower()

    if comanda == "iesire":
        print("Iesire din program.")
        break

    if comanda == "raport":
        afiseaza_raport(tranzactii)
        continue

    if comanda == "gata":
        afiseaza_raport(tranzactii)
        break

    try:
        suma = float(comanda)
        if suma <= 0:
            print("Suma trebuie sa fie un numar pozitiv.")
            continue
    except ValueError:
        print("Comanda invalida! Introduceti o suma numerica sau o comanda valida.")
        continue

    tara = input("Introduceti tara de origine: ").strip()
    if not tara:
        print("Tara nu poate fi goala.")
        continue

    status, motive = analizeaza_tranzactie(suma, tara)
    motive_str = ", ".join(motive) if motive else "niciun risc detectat"

    tranzactii.append({
        "suma"   : suma,
        "tara"   : tara,
        "status" : status,
        "motive" : motive
    })

    print(f"\n  Tranzactie: {suma} RON din {tara}")
    print(f"  Status    : {status}")
    print(f"  Motive    : {motive_str}")

    if status in ["Suspicoasa", "Frauduloasa"]:
        suspecte += 1
        print(f"  Avertisment: {suspecte}/{LIMITA_BLOCARE} alerte acumulate!")

    if suspecte >= LIMITA_BLOCARE:
        print("\n" + "=" * 55)
        print("  ATENTIE: 3 tranzactii suspecte detectate!")
        print("  CONTUL A FOST BLOCAT AUTOMAT!")
        print("=" * 55)
        cont_blocat = True
        afiseaza_raport(tranzactii)"""
