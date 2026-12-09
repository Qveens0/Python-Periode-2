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


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen? ").strip().lower()
    if gerecht not in menu:
        print("Dit gerecht staat niet op het menu.")
        return

    prijs, minuten = menu[gerecht]
    print(f"U heeft {gerecht} besteld voor € {prijs:.2f}.")
    print(f"Bereidingstijd per portie: {minuten} minuten.")


def main():
    print("Welkom bij Nazar Restaurant!")

    while True:
        print("\nHoofdmenu")
        print("1 - Toon het menu")
        print("2 - Doe een bestelling")
        print("3 - Rond de bestelling af")
        keuze = input("Maak uw keuze: ").strip()

        if keuze == "1":
            toon_menu()
        elif keuze == "2":
            doe_bestelling()
        elif keuze == "3":
            print("Bedankt voor uw bezoek!")
            break
        else:
            print("Ongeldige invoer. Kies 1, 2 of 3.")


if __name__ == "__main__":
    main()
