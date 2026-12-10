kal="ja"#definerer ka kal er
while kal == "ja":#
    kal=str(input("vil du kalkulere? ja/nei "))#
    if kal == "nei":#
        print("hade din unike person")#
        break
    nummer1=float(input("skriv et tall "))#definerer ka det første tallet er
    opperasjon=str(input("ka du skal:,+,-,*,**,/,% "))#definere operasjonene som du skal bruke
    nummer2=float(input("skriv mæ enda et tall "))#definerer ka det andre tallet er
    

    if opperasjon == "+":#
        resultat= nummer1+nummer2#
    elif opperasjon == "-":#
        resultat = nummer1 - nummer2#
    elif opperasjon == "*":#
        resultat = nummer1 * nummer2#
    elif opperasjon == "**":
        resultat = nummer1 ** nummer2
    elif opperasjon == "/":
        resultat = nummer1 / nummer2
    elif opperasjon == "%":
        resultat = nummer1 *  nummer2 / 100
    else:
        print("she busy lil bro try again")
    print(nummer1, opperasjon, nummer2,"=", resultat)
    