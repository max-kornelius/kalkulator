nummber1=int(input("skriv et tall"))
nummber2=int(input("skriv mæ enda et tall"))
opperasjon=str(input("ka du skal:,+,-,*,**,/"))

if opperasjon == "+":
    resultat= nummber1+nummber2
    print(round(resultat,3))
elif opperasjon == "-":
    resultat = nummber1 - nummber2
    print(round(resultat,3))
elif opperasjon == "*":
    resultat = nummber1 * nummber2
    print(round(resultat,3))
elif opperasjon == "**":
    resultat = nummber1 ** nummber2
    print(round(resultat,3))
elif opperasjon == "/":
    resultat = nummber1 / nummber2
    print(round(resultat,3))
else:
    print("feil variabel")

