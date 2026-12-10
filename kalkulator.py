kal="ja"#definerer ka kal er
while kal == "ja":# definerer kal i while løkka
    kal=str(input("vil du kalkulere? ja/nei "))#inputet til while løkka
    if kal == "nei":#anna definisjon for kal i while løkka
        print("hade din unike person")#printen
        break#stopper koden med å break while løkka
    nummer1=float(input("skriv et tall "))#definerer ka det første tallet er
    opperasjon=str(input("ka du skal:,+,-,*,**,/,% "))#definere operasjonene som du skal bruke
    nummer2=float(input("skriv mæ enda et tall "))#definerer ka det andre tallet er
    

    if opperasjon == "+":# definerer plus som en opperasjon
        resultat= nummer1+nummer2#regner ut nomeran tel derres aderte form
    elif opperasjon == "-":
        resultat = nummer1 - nummer2
    elif opperasjon == "*":
        resultat = nummer1 * nummer2
    elif opperasjon == "**":
        resultat = nummer1 ** nummer2
    elif opperasjon == "/":
        resultat = nummer1 / nummer2
    elif opperasjon == "%":#
        resultat = nummer1 *  nummer2 / 100#rægner ut nummeran tel prosent
    else:
        print("its busy lil bro not akseptabel opperasjon try again")#feil melding om det er skrevet en uakseptabell opperasjon
    print(nummer1, opperasjon, nummer2,"=", resultat)#printer ut resultatet av kalkuleringa
    #æ håper at dok lik koden min
    