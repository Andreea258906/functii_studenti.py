def suma_cifrelor(n: int) -> str:
    n_abs = abs(n)
    s = 0
    while n_abs > 0:
        s += n_abs % 10
        n_abs //= 10
    return "Suma cifrelor lui " + str(n) + " este " + str(s)"."


def cmmdc(a: int, b: int) -> str:
    if a == 0 and b == 0:
        return "Eroare: CMMDC(0, 0) nu este definit."
    x = abs(a)
    y = abs(b)
    while y != 0:
        r = x % y
        x = y
        y = r
    return "CMMDC(" + str(a) + ", " + str(b) + ") = " + str(x) + "."


def cmmmc(a: int, b: int) -> str:
    if a == 0 or b == 0:
        return "Eroare: CMMMC nu este definit pentru valori zero."

    x = abs(a)
    y = abs(b)

    a1, b1 = x, y
    while b1 != 0:
        r = a1 % b1
        a1 = b1
        b1 = r

    cm = (x * y) // a1
    return "CMMMC(" + str(a) + ", " + str(b) + ") = " + str(cm) + "."


def numar_divizori(n: int) -> str:
    if n <= 0:
        return "Eroare: numărul trebuie să fie pozitiv."
    cnt = 0
    for i in range(1, n + 1):
        if n % i == 0:
            cnt += 1
    return "Numărul de divizori ai lui " + str(n) + " este " + str(cnt) + "."


def lista_prime_pana_la(n: int) -> str:
    if n < 2:
        return "Nu există numere prime."

    prime = []
    for x in range(2, n + 1):
        este_prim = True
        for d in range(2, int(x ** 0.5) + 1):
            if x % d == 0:
                este_prim = False

    if len(prime) == 0:
        return "Nu există numere prime."

    text = "Numere prime până la " + str(n) + ": "
    for i in range(len(prime)):
        if i == len(prime) - 1:
            text += str(prime[i])
        else:
            text += str(prime[i]) + ", "
    return text


def filtreaza_pare(lista: list[int]) -> str:
    pare = []
    for x in lista:
        if x % 2 == 0:

    if len(pare) == 0:
        return "Nu există numere pare."

    text = "Numere pare: "
    for i in range(len(pare)):
        if i == len(pare) - 1:
            text += str(pare[i])
        else:
            text += str(pare[i]) + ", "

    return text


def produs_scalar(v1: list[float], v2: list[float]) -> str:
    if len(v1) != len(v2):
        return "Eroare: vectorii trebuie să aibă aceeași lungime."
    s = 0
    for i in range(len(v1)):
        s += v1[i] * v2[i]
    return "Produsul scalar este " + str(s) + "."


def medie_ponderata(valori: list[float], ponderi: list[float]) -> str:
    if len(valori) != len(ponderi) or len(valori) == 0:
        return "Eroare: listele trebuie să aibă aceeași lungime și să nu fie goale."

    suma_pond = 0
    for p in ponderi
        suma_pond += p

    if suma_pond <= 0:
        return "Eroare: suma ponderilor trebuie să fie > 0."

    suma_prod = 0
    for i in range(len(valori)):
        suma_prod += valori[i] * ponderi[i]

    medie = suma_prod / suma_pond
    return "Media ponderată este " + str(medie) + "."


def rotire_dreapta(lista: list[int], k: int) -> str:
    if len(lista) == 0:
        return "Lista este goală."
   
 k = k % len(lista)
    noua = lista[-k:] + lista[:-k]

    text = "Lista rotită: "
    for i in range(len(noua)):
        if i == len(noua) - 1:
            text += str(noua[i])
        else:
            text += str(noua[i]) + ", "
    return text


def interclaseaza(l1: list[int], l2: list[int]) -> str:
    i = 0
    j = 0
    r = []

    while i < len(l1) and j < len(l2):
        if l1[i] <= l2[j]:
            r.append(l1[i])
            i += 1
        else:
            r.append(l2[j])
            j += 1

    while i < len(l1):
        r.append(l1[i])
        i += 1

    while j < len(l2):
        r.append(l2[j])
        j += 1

    text = "Interclasare: "
    for i in range(len(r)):
        if i == len(r) - 1:
            text += str(r[i])
        else:
            text += str(r[i]) + ", "
    return text


def elimina_duplicate(lista: list[int]) -> str:
    vazut = []
    rezultat = []

    for x in lista:
        if x not in vazut:
            vazut.append(x)
            rezultat.append(x)

    text = "Fără duplicate: "
    for i in range(len(rezultat)):
        if i == len(rezultat) - 1:
            text += str(rezultat[i])
        else:
            text += str(rezultat[i]) + ", "
    return text


def frecventa_litere(text: str) -> str:
    text_fara_spatii = ""
    for c in text:
        if c != " ":
            text_fara_spatii += c

    if len(text_fara_spatii) == 0:
        return "Nu există caractere de analizat."

    frecv = {}
    for c in text_fara_spatii:
        if c in frecv:
            frecv[c] += 1
        else:
            frecv[c] = 1

    rezultat = ""
    first = True
    for cheie in frecv:
        if not first:
            rezultat += ", "
        rezultat += "'" + cheie + "': " + str(frecv[cheie])
        first = False

    return rezultat


def cel_mai_frecvent_cuvant(text: str) -> str:
    cuvinte = text.lower().split()
    if len(cuvinte) == 0:
        return "Nu există cuvinte."

    frecv = {}
    for c in cuvinte:
        if c in frecv:
            frecv[c] += 1
        else:
            frecv[c] = 1

    cuv_max = ""
    apar_max = 0
    for c in frecv:
        if frecv[c] > apar_max:
            cuv_max = c
            apar_max = frecv[c]

    return "Cel mai frecvent cuvânt este '" + cuv_max + "' (apariții: " + str(apar_max) + ")."


def este_isograma(text: str) -> str:
    t = ""
    for c in text:
        if c != " ":
            t += c.lower()

    litere = []
    for c in t:
        if c in litere:
            return "'" + text + "' NU este isogramă."
        litere.append(c)

    return "'" + text + "' este isogramă."


def numere_distincte(lista: list[int]) -> str:
    if len(lista) == 0:
        return "Lista este goală."

    apar = []
    for x in lista:
        if x in apar:
            return "Lista conține elemente care se repetă."
        apar.append(x)

    return "Toate numerele din listă sunt distincte."


def timp_in_format(secunde: int) -> str:
    if secunde < 0:
        return "Eroare: numărul de secunde trebuie să fie nenegativ."

    h = secunde // 3600
    m = (secunde % 3600) // 60
    s = secunde % 60

    return str(secunde) + " secunde înseamnă " + f"{h:02d}:{m:02d}:{s:02d}."


def parola_valida(parola: str) -> str:
    if len(parola) < 8:
        return "Parola este invalidă: trebuie să aibă cel puțin 8 caractere."

    are_litera = False
    are_cifra = False

    for c in parola:
        if c.isalpha():
            are_litera = True
        if c.isdigit():
            are_cifra = True

    if not are_litera:
        return "Parola este invalidă: trebuie să conțină cel puțin o literă."
    if not are_cifra:
        return "Parola este invalidă: trebuie să conțină cel puțin o cifră."

    return "Parola este validă."


def in_binar(n: int) -> str:
    if n < 0:
        return "Eroare: numărul trebuie să fie nenegativ."

    if n == 0:
        return "Reprezentarea în baza 2 a lui 0 este 0."

    bits = ""
    nr = n
    while nr > 0:
        bits = str(nr % 2) + bits
        nr //= 2

    return "Reprezentarea în baza 2 a lui " + str(n) + " este " + bits + "."


def numar_unic(lista: list[int]) -> str:
    frecv = {}
    for x in lista:
        if x in frecv:
            frecv[x] += 1
        else:
            frecv[x] = 1

    unice = []
    for x in frecv:
        if frecv[x] == 1:
            unice.append(x)
        elif frecv[x] != 2:
            return "Eroare: lista nu respectă condiția problemei."

    if len(unice) != 1:
        return "Eroare: lista nu respectă condiția problemei."

    return "Numărul unic este " + str(unice[0]) + "."


def sunt_anagrame(a: str, b: str) -> str:
    x = ""
    for c in a:
        if c != " ":
            x += c.lower()

    y = ""
    for c in b:
        if c != " ":
            y += c.lower()

    if sorted(x) == sorted(y):
        return "'" + a + "' și '" + b + "' sunt anagrame."
    else:
        return "'" + a + "' și '" + b + "' nu sunt anagrame."
