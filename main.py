import silnik_gry

def menu_glowne():
    while True:
        print("\n=======================")
        print("      MENU GLOWNE        ")
        print("=======================")
        print("1. Gra solo ")
        print("2. Pojedynek 1vs1")
        print("3. Zakończ program")
        print("=======================")
        
        wybor = input("Wybierz opcję (1-3): ").strip()
        
        if wybor == '1':
            silnik_gry.GraSolo()
        elif wybor == '2':
            silnik_gry.GraZGraczem()
        elif wybor == '3':
            print("\nDzięki za grę!")
            break
        else:
            print("Niepoprawny wybór. Wpisz 1, 2 lub 3.")

if __name__ == "__main__":
    menu_glowne()