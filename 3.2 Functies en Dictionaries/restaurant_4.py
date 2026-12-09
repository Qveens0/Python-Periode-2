menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 5),
    "pasta": (11.00, 12),
    "salade": (8.50, 7),
    "ijs": (4.50, 3),
}


def toon_menu():
    print("\nMenukaart")
    for gerecht, (prijs, minuten) in menu.items():
        print(f"{gerecht.capitalize():<10} € {prijs:>5.2f}")


def doe_bestelling(bestelling):
    gerecht = input("Wat wilt u bestellen? ").strip().lower()
    if gerecht not in menu:
        print("Dit gerecht staat niet op het menu.")
        return

    prijs, minuten = menu[gerecht]
    bestelling.append(gerecht)
    print(f"U heeft {gerecht} besteld voor € {prijs:.2f}.")
    print(f"Bereidingstijd per portie: {minuten} minuten.")


def toon_bestelling(bestelling):
    if not bestelling:
        print("U heeft nog niets besteld.")
        return

    totaal = 0
    for gerecht in bestelling:
        prijs, minuten = menu[gerecht]
        print(f"{gerecht} - € {prijs:.2f}")
        totaal += prijs
    print(f"Totaal: € {totaal:.2f}.")


def main():
    print("Welkom bij Nazar Restaurant!")
    bestelling = []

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
