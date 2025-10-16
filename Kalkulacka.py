print("Kalkulacka")

pokracovat=("ano")

while pokracovat=="ano":
    a=float(input("Zadej prvni cislo: "))
    b=float(input("Zadej druhe cislo: "))

    print("Zvol operaci:+,-,*,/")
    operace=input("Zadej operaci: ")

    if operace=="+":
        vysledek=a+b
    elif operace=="-":
        vysledek=a-b
    elif operace=="*":
        vysledek=a*b
    elif operace=="/":
        if b != 0:
            vysledek=a/b
        else:
            vysledek="chyba, deleni 0"
    else:
        vysledek="neznama operace"

    print("vysledek:",vysledek)
    print(str(a)+operace+str(b)+"="+str(vysledek))
    print("__________________________________________________")

    pokracovat=input("Chces pokracovat znovu? (ano/ne): ").lower()
print("Diky, ze jsi pouzil kalkulacku")