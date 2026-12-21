import streamlit as st
import pandas as pd
import magazyn as mag

# Ustawienia strony Streamlit
st.set_page_config(page_title="System Magazynowy - Etap 1", layout="centered")

st.title("🍵 System Magazynowy - Wariant Herbaciany")
st.write("Etap 1: Dane przechowywane wyłącznie w pamięci sesji (st.session_state).")

# Inicjalizacja stanu magazynu przy pierwszym uruchomieniu sesji
if "towary" not in st.session_state:
    st.session_state["towary"] = mag.generuj_towary(seed=42)

# Formularz operacji magazynowych
with st.form("formularz_operacji"):
    st.subheader("Wprowadź operację")
    
    # Pole wyboru typu operacji
    typ_operacji = st.selectbox(
        "Typ operacji", 
        options=["Przyjęcie (P)", "Wydanie (W)"]
    )
    
    # Nazwa towaru
    nazwa_towaru = st.text_input("Nazwa towaru:", placeholder="np. Matcha Cherry").strip()
    
    # Ilość sztuk
    ilosc = st.number_input("Ilość (sztuki):", min_value=1, value=1, step=1)
    
    # Przycisk zatwierdzenia formularza
    zatwierdz = st.form_submit_button("Zatwierdź i wykonaj")

# Logika obsługi formularza po kliknięciu
if zatwierdz:
    if not nazwa_towaru:
        st.error("Błąd: Nazwa towaru nie może być pusta!")
    else:
        try:
            if typ_operacji == "Przyjęcie (P)":
                st.session_state["towary"] = mag.przyjecie(
                    st.session_state["towary"], 
                    nazwa_towaru, 
                    ilosc
                )
                st.success(f"Pomyślnie przyjęto {ilosc} szt. towaru '{nazwa_towaru}'.")
            else:
                st.session_state["towary"] = mag.wydanie(
                    st.session_state["towary"], 
                    nazwa_towaru, 
                    ilosc
                )
                st.success(f"Pomyślnie wydano {ilosc} szt. towaru '{nazwa_towaru}'.")
        except ValueError as e:
            st.error(str(e))

# Dodatkowa Funkcja: Wyszukiwanie oraz statystyka
st.markdown("--- ")
st.subheader("🔍 Przegląd i Filtrowanie Stanu")

filtr_szukaj = st.text_input("Filtruj tabelę po nazwie towaru:", "")

# Przygotowanie danych do wyświetlenia na podstawie filtru
tabela_wyswietlana = st.session_state["towary"]
if filtr_szukaj:
    tabela_wyswietlana = tabela_wyswietlana[
        tabela_wyswietlana["nazwa"].str.contains(filtr_szukaj, case=False, na=False)
    ]

# Wyświetlenie tabeli
st.dataframe(tabela_wyswietlana, use_container_width=True)

# Statystyki podsumowujące (dodatkowa funkcja)
suma_wszystkich = int(st.session_state["towary"]["liczba"].sum())
st.metric(label="Łączna liczba wszystkich produktów w magazynie", value=suma_wszystkich)
