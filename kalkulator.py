o=int(input("skriv et tall"))
u=int(input("skriv mæ enda et tall"))
h=str(input("ka du skal:,+,-,*,**,/"))

if h == "+":
    resultat= o+u
    print(round(resultat,3))
elif h == "-":
    resultat = o - u
    print(round(resultat,3))
elif h == "*":
    resultat = o * u
    print(round(resultat,3))
elif h == "**":
    resultat = o ** u
    print(round(resultat,3))
elif h == "/":
    resultat = o / u
    print(round(resultat,3))
else:
    print("feil variabel")

