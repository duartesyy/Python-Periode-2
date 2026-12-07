menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

def toon_menu():
    print()
    print("--- MENU ---")
    for key, value in menu.items():
        print(key, ": €", value)
    print("------------")

def doe_bestelling():
    bestelling = input("Wat wilt u bestellen?")
    
    if bestelling in menu:
        prijs = menu[bestelling]
        print("Bedankt! Uw bestelling", bestelling, "van €", prijs, "is geplaatst.")
    else:
        print("Sorry, dit gerecht staat niet op het menu.")

print("Welkom bij Restaurant Duarte's!")

while True:
    print("Hoofdmenu:")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")
    
    keuze = input("Maak uw keuze (1, 2 of 3): ")
    
    match keuze:
        case "1":
            toon_menu()
        case "2":
            doe_bestelling()
        case "3":
            print("Bedankt voor uw bestelling! Tot ziens.")
            break
        case _:
            print("Ongeldige invoer. Kies alstublieft 1, 2 of 3.")