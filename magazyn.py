import random
import pandas as pd

def generuj_towary(seed=42) -> pd.DataFrame:
    """
    Generuje początkowy stan magazynu zawierający od 6 do 8 przykładowych towarów.
    Używa generatora z określonym seedem w celu zapewnienia powtarzalności.
    """
    rng = random.Random(seed)
    
    # Przykładowe towary dla wariantu herbacianego
    dostepne_nazwy = [
        "Matcha Latte",
        "Matcha Cherry",
        "Hojicha",
        "Czarna Herbata",
        "Matcha Podlaska",
        "Zielona Sencha",
        "Herbata Jaśminowa",
        "Earl Grey"
    ]
    
    # Wybieramy losowo od 6 do 8 unikalnych nazw
    liczba_towarow = rng.randint(6, 8)
    wybrane_nazwy = rng.sample(dostepne_nazwy, liczba_towarow)
    
    dane = []
    for nazwa in wybrane_nazwy:
        # Losowa liczba sztuk od 5 do 50
        liczba = rng.randint(5, 50)
        dane.append({"nazwa": nazwa, "liczba": int(liczba)})
        
    # Tworzenie DataFrame z dokładnymi nazwami kolumn
    return pd.DataFrame(dane, columns=["nazwa", "liczba"])

def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Dodaje n sztuk towaru o podanej nazwie. 
    Jeśli towar istnieje, zwiększa jego ilość. 
    Jeśli nie istnieje, dopisuje go na końcu jako nowy wiersz.
    Zwraca nowy DataFrame (kopia).
    """
    if n < 1:
        raise ValueError("Ilość przyjęcia musi wynosić co najmniej 1.")
    
    df_copy = df.copy()
    nazwa_znormalizowana = nazwa.strip()
    
    # Szukamy czy towar już istnieje w magazynie (ignorując wielkość liter dla wygody)
    maska = df_copy["nazwa"].str.lower() == nazwa_znormalizowana.lower()
    
    if maska.any():
        # Aktualizujemy istniejący rekord
        indeks = df_copy[maska].index[0]
        # Bezpieczna modyfikacja bez chain-assignment
        df_copy.loc[indeks, "liczba"] += n
    else:
        # Dodajemy nowy towar za pomocą pd.concat
        nowy_rekord = pd.DataFrame([{"nazwa": nazwa_znormalizowana, "liczba": n}])
        df_copy = pd.concat([df_copy, nowy_rekord], ignore_index=True)
        
    return df_copy

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Odejmuje n sztuk towaru o podanej nazwie.
    Zgłasza ValueError, gdy towaru nie ma w magazynie lub stan jest niewystarczający.
    Zwraca nowy DataFrame (kopia).
    """
    if n < 1:
        raise ValueError("Ilość wydania musi wynosić co najmniej 1.")
        
    df_copy = df.copy()
    nazwa_znormalizowana = nazwa.strip()
    
    maska = df_copy["nazwa"].str.lower() == nazwa_znormalizowana.lower()
    
    if not maska.any():
        raise ValueError(f"Błąd: Towar '{nazwa_znormalizowana}' nie istnieje w magazynie.")
        
    indeks = df_copy[maska].index[0]
    obecny_stan = df_copy.loc[indeks, "liczba"]
    
    if obecny_stan < n:
        raise ValueError(
            f"Błąd: Niewystarczająca ilość towaru '{nazwa_znormalizowana}'. "
            f"Dostępne: {obecny_stan}, żądane: {n}."
        )
        
    # Aktualizujemy stan
    df_copy.loc[indeks, "liczba"] = obecny_stan - n
    return df_copy
