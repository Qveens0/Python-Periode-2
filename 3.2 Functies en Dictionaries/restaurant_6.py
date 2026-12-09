menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 5),
    "pasta": (11.00, 12),
    "salade": (8.50, 7),
    "ijs": (4.50, 3),
}

uitverkocht = {"soep", "ijs"}


def toon_menu():
    print("\nMenukaart")
    for gerecht, (prijs, minuten) in menu.items():
        melding = " - Uitverkocht" if gerecht in uitverkocht else ""
        print(f"{gerecht.capitalize():<10} € {prijs:>5.2f}{melding}")


def doe_bestelling(bestelling):
    gerecht = input("Wat wilt u bestellen? ").strip().lower()
    if gerecht not in menu:
        print("Dit gerecht staat niet op het menu.")
        return

    if gerecht in uitverkocht:
        print("Dit gerecht is uitverkocht.")
        return

    prijs, minuten = menu[gerecht]
    try:
        porties = int(input("Hoeveel porties wilt u? "))
    except ValueError:
        print("Voer een positief geheel getal in.")
        return

    if porties < 1:
        print("Voer een positief geheel getal in.")
        return

    bestelling[gerecht] = bestelling.get(gerecht, 0) + porties
    print(f"U heeft {porties} x {gerecht} besteld voor € {prijs * porties:.2f}.")
    print(f"Bereidingstijd per portie: {minuten} minuten.")


def toon_bestelling(bestelling):
    if not bestelling:
        print("U heeft nog niets besteld.")
        return

    totaal = 0
    for gerecht, porties in bestelling.items():
        prijs, minuten = menu[gerecht]
        subtotaal = prijs * porties
        print(f"{porties} x {gerecht} - € {subtotaal:.2f}")
        totaal += subtotaal
    print(f"Totaal: € {totaal:.2f}.")


def main():
    print("Welkom bij Nazar Restaurant!")
    bestelling = {}

    while True:
        print("\nHoofdmenu")
        print("1 - Toon het menu")
        print("2 - Doe een bestelling")
        print("3 - Rond de bestelling af")
        print("4 - Toon bestelling tot nu toe")
        keuze = input("Maak uw keuze: ").strip()

        if keuze == "1":
            toon_menu()
        elif keuze == "2":
            doe_bestelling(bestelling)
        elif keuze == "3":
            toon_bestelling(bestelling)
            print("Bedankt voor uw bezoek!")
            break
        elif keuze == "4":
            toon_bestelling(bestelling)
        else:
            print("Ongeldige invoer. Kies 1, 2, 3 of 4.")


if __name__ == "__main__":
    main()
