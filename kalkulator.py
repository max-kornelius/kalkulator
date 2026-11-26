kal=str(input("vil du kalkulere? ja/nei"))
while kal == "ja":
    nummber1=float(input("skriv et tall"))
    nummber2=float(input("skriv mæ enda et tall"))
    opperasjon=str(input("ka du skal:,+,-,*,**,/"))

    if opperasjon == "+":
        resultat= nummber1+nummber2
    elif opperasjon == "-":
        resultat = nummber1 - nummber2
    elif opperasjon == "*":
        resultat = nummber1 * nummber2
    elif opperasjon == "**":
        resultat = nummber1 ** nummber2
    elif opperasjon == "/":
        resultat = nummber1 / nummber2
    else:
        print("feil variabel")
    print(nummber1, opperasjon, nummber2,"=", resultat)
    
