kal="ja"
while kal == "ja":
    kal=str(input("vil du kalkulere? ja/nei "))
    if kal == "nei":
        print("hade din jævela trygdesnylter")
        break
    nummer1=float(input("skriv et tall "))
    opperasjon=str(input("ka du skal:,+,-,*,**,/,% "))
    nummer2=float(input("skriv mæ enda et tall "))
    

    if opperasjon == "+":
        resultat= nummer1+nummer2
    elif opperasjon == "-":
        resultat = nummer1 - nummer2
    elif opperasjon == "*":
        resultat = nummer1 * nummer2
    elif opperasjon == "**":
        resultat = nummer1 ** nummer2
    elif opperasjon == "/":
        resultat = nummer1 / nummer2
    elif opperasjon == "%":
        resultat = nummer1 * 100 / nummer2 
    else:
        print("feil variabel")
    print(nummer1, opperasjon, nummer2,"=", resultat)
    
