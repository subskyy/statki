import random

Rozmiar = 5
LiczbaStatkow = 3
Puste = '.'
Pudlo = 'O'
TrafionyZatopiony = 'X'

def TworzPlansze(Plansza, NazwaPlanszy):
    print(f"\n--- {NazwaPlanszy} ---")
    print("  1 2 3 4 5")
    for i in range(Rozmiar):
        print(f"{i + 1} " + " ".join(Plansza[i]))
    print()

def PobierzPlansze(Plansza):
    while True:
        print("(Wpisz 9 w dowolnym polu, aby wrócić do menu)")
        try:
            LiczbaWierszy = int(input("Podaj wiersz (1-5): "))
            if LiczbaWierszy == 9:
                return 9, 9
                
            LiczbaKolumn = int(input("Podaj kolumnę (1-5): "))
            if LiczbaKolumn == 9:
                return 9, 9
        except ValueError:
            print("Wpisz poprawną liczbę!")
            continue

        Wiersz = LiczbaWierszy - 1
        Kolumna = LiczbaKolumn - 1

        if Wiersz < 0 or Wiersz >= Rozmiar or Kolumna < 0 or Kolumna >= Rozmiar:
            print("Niepoprawne współrzędne!")
            continue

        if Plansza[Wiersz][Kolumna] in (TrafionyZatopiony, Pudlo):
            print("Już strzelałeś w to miejsce!")
            continue

        return Wiersz, Kolumna

def GeneracjaStatkow():
    Statki = [[False for _ in range(Rozmiar)] for _ in range(Rozmiar)]
    Rozstawione = 0
    while Rozstawione < LiczbaStatkow:
        Rzad = random.randint(0, Rozmiar - 1)
        Kolumna = random.randint(0, Rozmiar - 1)
        if not Statki[Rzad][Kolumna]:
            Statki[Rzad][Kolumna] = True
            Rozstawione += 1
    return Statki

def GraSolo():
    Plansza = [[Puste for _ in range(Rozmiar)] for _ in range(Rozmiar)]
    Statki = GeneracjaStatkow()
    ZatopioneStatki = 0
    Proby = 0

    print("\n=== TRYB SOLO ===")
    
    while ZatopioneStatki < LiczbaStatkow:
        TworzPlansze(Plansza, "TWOJE STRZAŁY")
        Wiersz, Kolumna = PobierzPlansze(Plansza)
        
        if Wiersz == 9 or Kolumna == 9:
            print("\nPowrót do menu głównego...")
            return

        Proby += 1

        if Statki[Wiersz][Kolumna]:
            print("TRAFIONY!")
            Plansza[Wiersz][Kolumna] = TrafionyZatopiony
            ZatopioneStatki += 1
        else:
            print("Pudło!")
            Plansza[Wiersz][Kolumna] = Pudlo

    print(f"\nGratulacje! Zatopiłeś wszystkie statki w {Proby} próbach!")
    TworzPlansze(Plansza, "KONIEC GRY")
    input("\nNaciśnij Enter, aby wrócić do menu...")

def GraZGraczem():
    WidokG1 = [[Puste for _ in range(Rozmiar)] for _ in range(Rozmiar)]
    WidokG2 = [[Puste for _ in range(Rozmiar)] for _ in range(Rozmiar)]
    
    StatkiG1 = GeneracjaStatkow()
    StatkiG2 = GeneracjaStatkow()
    
    ZatopioneG1 = 0
    ZatopioneG2 = 0
    
    TuraGracza1 = True

    print("\n=== TRYB DLA 2 GRACZY ===")

    while ZatopioneG1 < LiczbaStatkow and ZatopioneG2 < LiczbaStatkow:
        if TuraGracza1:
            print("\n=========================")
            print(">>> TURA: GRACZ 1 <<<")
            TworzPlansze(WidokG1, "Strzały Gracza 1 w flotę Gracza 2")
            Wiersz, Kolumna = PobierzPlansze(WidokG1)
            
            if Wiersz == 9 or Kolumna == 9:
                print("\nPowrót do menu głównego...")
                return

            if StatkiG2[Wiersz][Kolumna]:
                print("TRAFIONY!  (Gracz 1 trafia statek Gracza 2)")
                WidokG1[Wiersz][Kolumna] = TrafionyZatopiony
                ZatopioneG2 += 1
            else:
                print("Pudło!")
                WidokG1[Wiersz][Kolumna] = Pudlo
        else:
            print("\n=========================")
            print(">>> TURA: GRACZ 2 <<<")
            TworzPlansze(WidokG2, "Strzały Gracza 2 w flotę Gracza 1")
            Wiersz, Kolumna = PobierzPlansze(WidokG2)
            
            if Wiersz == 9 or Kolumna == 9:
                print("\nPowrót do menu głównego...")
                return

            if StatkiG1[Wiersz][Kolumna]:
                print("TRAFIONY!  (Gracz 2 trafia statek Gracza 1)")
                WidokG2[Wiersz][Kolumna] = TrafionyZatopiony
                ZatopioneG1 += 1
            else:
                print("Pudło!")
                WidokG2[Wiersz][Kolumna] = Pudlo

        TuraGracza1 = not TuraGracza1

    print("\n=== KONIEC GRY ===")
    if ZatopioneG2 == LiczbaStatkow:
        print("Wygrywa Gracz 1! Zniszczył całą flotę przeciwnika!")
    else:
        print("Wygrywa Gracz 2! Zniszczył całą flotę przeciwnika!")
        
    input("\nNaciśnij Enter, aby wrócić do menu...")
