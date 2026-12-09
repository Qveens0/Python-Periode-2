restaurant_naam = "Nazar Restaurant"

menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50,
}


def toon_menu():
    print("\nMenukaart")
    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():<10} € {prijs:>5.2f}")


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen? ").strip().lower()

    if gerecht in menu:
        prijs = menu[gerecht]
        print(f"U heeft {gerecht} besteld voor € {prijs:.2f}.")
    else:
        print("Dit gerecht staat niet op het menu.")


def main():
    print(f"Welkom bij {restaurant_naam}!")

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