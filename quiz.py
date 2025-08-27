from json import load, dump
from uzytkownik import Uzytkownik
from random import sample

class Quiz:
    def __init__(self, plik_pytan='quiz.json', plik_wynikow='wyniki.json'):
        self.plik_pytan = plik_pytan
        self.plik_wynikow = plik_wynikow
        self.pytania = {}
        self.wyniki = {}
        self.uzytkownik = None

    def wczytaj_pytania(self):
        with open(self.plik_pytan, 'r', encoding='utf-8') as f:
            self.pytania = load(f)

    def wczytaj_wyniki(self):
        try:
            with open(self.plik_wynikow, 'r', encoding = 'utf-8') as f:
                self.wyniki = load(f)
        except FileNotFoundError:
            self.wyniki = {}

    def zapisz_wyniki(self):
        with open(self.plik_wynikow, 'w', encoding='utf-8') as f:
            dump(self.wyniki, f, ensure_ascii=False)

    def zobacz_wyniki(self):
        self.wczytaj_wyniki()
        if not self.wyniki:
            print("Brak zapisanych wyników.")
            return

        print("\n" + "=" * 80)
        print("ZAPISANE WYNIKI:")
        print("=" * 80)
        for imie, wynik in self.wyniki.items():
            print(f"{imie}: {wynik} / 10")
        print("=" * 80 + "\n")

    def rozpocznij(self):
        imie = input("Podaj swoje imię: ")
        self.uzytkownik = Uzytkownik(imie)
        self.wczytaj_wyniki()


        if self.uzytkownik.imie in self.wyniki:
            print(f"{self.uzytkownik.imie}, już rozwiązałeś quiz. Twój wynik: {self.wyniki[self.uzytkownik.imie]} / 10.")
            print("Uruchom program ponownie i podaj inne imię, aby rozwiązać quiz jako inna osoba.")
            return

        self.wczytaj_pytania()
        self.pytania_zamkniete()
        self.pytania_otwarte()
        self.wyniki[self.uzytkownik.imie] = self.uzytkownik.wynik
        self.zapisz_wyniki()
        self.wczytaj_wyniki()
        self.zobacz_wyniki()

        print("\n" + "=" * 80)
        print(f"{self.uzytkownik.imie}, ukończyłeś quiz.")
        print(f"Poprawnych odpowiedzi: {self.uzytkownik.wynik} / 10")
        print("=" * 80)

    def pytania_zamkniete(self):
        print("=" * 80)
        print("PYTANIA ZAMKNIĘTE")
        print("=" * 80)

        zamkniete = sample(self.pytania['zamkniete'], 5)

        for pytanie in zamkniete:
            print(pytanie['pytanie'])
            for index, odp in enumerate(pytanie['odpowiedzi'], 1):
                print(f"{index}. {odp['opcja']}")

            try:
                wybor = int(input("Wybierz numer odpowiedzi: "))
                if 1 <= wybor <= len(pytanie['odpowiedzi']):
                    if pytanie['odpowiedzi'][wybor - 1]['czy_prawdziwa']:
                        print("Dobrze!")
                        self.uzytkownik.wynik += 1
                    else:
                        print("Źle!")
                else:
                    print("Nie ma takiej opcji.")

            except ValueError:
                print("To nie jest liczba.")

            print("--" * 40)

    def pytania_otwarte(self):
        print("=" * 80)
        print("PYTANIA OTWARTE")
        print("=" * 80)

        otwarte = sample(self.pytania['otwarte'], 5)

        for pytanie in otwarte:
            print(pytanie['pytanie'])
            odp = input("Twoja odpowiedź: ").strip()
            if odp.lower() == pytanie['poprawna_odpowiedz'].lower():
                print("Dobrze!")
                self.uzytkownik.wynik += 1
            else:
                print(f"Źle! Poprawna odpowiedź to: {pytanie['poprawna_odpowiedz']}")

            print("--" * 40)