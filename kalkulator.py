nummber1=int(input("skriv et tall"))
nummber2=int(input("skriv mæ enda et tall"))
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
