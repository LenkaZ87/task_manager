
ukoly = []

def hlavni_menu():
    while True:
        print()
        print("Správce úkolů - Hlavní menu")
        print("1. Přidat nový úkol")
        print("2. Zobrazit všechny úkoly")
        print("3. Odstranit úkol")
        print("4. Konec programu")
        moznost = input("Vyberte možnost (1-4):")

        if moznost == "1":
            pridat_ukol()
        elif moznost == "2":
            zobrazit_ukoly()
        elif moznost == "3":
            odstranit_ukol()
        elif moznost == "4":
            print("Pápá")
            break
        else:
            print("Neplatná volba. Opakujte volbu.")

def pridat_ukol():
    while True:
        nazev = input("Zadejte název úkolu:")
        if nazev == "":
            print("Zadán prázdný název úkolu. Opakujte zadání.")
            continue
        popis = input("Zadejte popis úkolu:")
        if popis == "":
            print("Zadán prázdný popis úkolu. Opakujte zadání.")
            continue
        
        ukoly.append((nazev, popis))
        print(f"Úkol '{nazev}' byl přidán.")
        break

def zobrazit_ukoly():
    print("Seznam úkolů:")
    for cislo, ukol in enumerate(ukoly):
        print(f"{cislo}. {ukol[0]} - {ukol[1]}")

def odstranit_ukol():
    zobrazit_ukoly()
    povolena_cisla = [cislo for cislo, _ in enumerate(ukoly)]
    while True:
        odstran_ukol = int(input("Zadejte číslo úkolu, který chcete odstranit:"))

        if odstran_ukol in povolena_cisla:
            ukoly.pop(odstran_ukol)
            break
        else:
            print("Vybrán neplatný úkol. Opakujte zadání")

hlavni_menu()
