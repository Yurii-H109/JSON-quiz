from osoba import Osoba

class Uzytkownik(Osoba):
    def __init__(self, imie):
        super().__init__(imie)
        self.wynik = 0