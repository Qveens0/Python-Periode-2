def toon_menu():
    print("\nSchoolfeest")
    print("1 - Registreer aanmeldingen")
    print("2 - Bekijk aanmeldingen")
    print("3 - Voeg een nummer toe aan de playlist")
    print("4 - Bekijk playlist")
    print("5 - Verwerk betaling")
    print("6 - Verwerk aanwezigheid")
    print("7 - Bekijk status")
    print("8 - Einde programma")


def zoek_aanmelding(aanmeldingen, invoer):
    gezochte_naam = invoer.strip().casefold()
    for naam in aanmeldingen:
        if naam.casefold() == gezochte_naam:
            return naam
    return None


def registreer_aanmeldingen(aanmeldingen, statussen):
    invoer = input("Geef de namen op, gescheiden door komma's: ")
    namen = [naam.strip() for naam in invoer.split(",") if naam.strip()]
    if not namen:
        print("Voer minstens één naam in.")
        return

    for naam in namen:
        if zoek_aanmelding(aanmeldingen, naam) is not None:
            print(f"{naam} is al aangemeld.")
            continue

        aanmeldingen.add(naam)
        statussen[naam] = (False, False)  # Betaald, aanwezig
        print(f"{naam} is aangemeld.")


def bekijk_aanmeldingen(aanmeldingen):
    if not aanmeldingen:
        print("Er zijn nog geen aanmeldingen.")
        return

    for naam in sorted(aanmeldingen, key=str.casefold):
        print(naam)


def voeg_nummer_toe(playlist):
    titel = input("Titel: ").strip()
    artiest = input("Artiest: ").strip()
    if not titel or not artiest:
        print("Vul zowel de titel als de artiest in.")
        return

    playlist.append((artiest, titel))
    print(f"{artiest} - {titel} is toegevoegd.")


def bekijk_playlist(playlist):
    if not playlist:
        print("De playlist is leeg.")
        return

    for artiest, titel in playlist:
        print(f"{artiest} - {titel}")


def verwerk_betaling(aanmeldingen, statussen):
    invoer = input("Voor wie is er betaald? ")
    naam = zoek_aanmelding(aanmeldingen, invoer)
    if naam is None:
        print("Deze persoon is niet aangemeld.")
        return

    _, aanwezig = statussen[naam]
    statussen[naam] = (True, aanwezig)
    print(f"Betaling voor {naam} geregistreerd.")


def verwerk_aanwezigheid(aanmeldingen, statussen):
    invoer = input("Wie is aangekomen? ")
    naam = zoek_aanmelding(aanmeldingen, invoer)
    if naam is None:
        print("Deze persoon is niet aangemeld.")
        return

    betaald, _ = statussen[naam]
    statussen[naam] = (betaald, True)
    print(f"{naam} is aanwezig.")


def bekijk_status(aanmeldingen, statussen):
    invoer = input("Van wie wil je de status zien? ")
    naam = zoek_aanmelding(aanmeldingen, invoer)
    if naam is None:
        print("Aangemeld: nee")
        return

    betaald, aanwezig = statussen[naam]
    print(f"Status van {naam}")
    print("Aangemeld: ja")
    print(f"Betaald: {'ja' if betaald else 'nee'}")
    print(f"Aanwezig: {'ja' if aanwezig else 'nee'}")


def einde_programma():
    print("Einde programma.")


def main():
    aanmeldingen = set()
    playlist = []
    statussen = {}

    while True:
        toon_menu()
        keuze = input("Kies een optie: ").strip()

        match keuze:
            case "1":
                registreer_aanmeldingen(aanmeldingen, statussen)
            case "2":
                bekijk_aanmeldingen(aanmeldingen)
            case "3":
                voeg_nummer_toe(playlist)
            case "4":
                bekijk_playlist(playlist)
            case "5":
                verwerk_betaling(aanmeldingen, statussen)
            case "6":
                verwerk_aanwezigheid(aanmeldingen, statussen)
            case "7":
                bekijk_status(aanmeldingen, statussen)
            case "8":
                einde_programma()
                break
            case _:
                print("Ongeldige invoer. Kies een optie van 1 tot en met 8.")


if __name__ == "__main__":
    main()
