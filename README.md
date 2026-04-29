<div align="center">

# 🚀 Data Cleaning & ETL Pipeline
### Professional Automated Data Processing for Telco Customer Datasets

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Library-green?style=for-the-badge&logo=pandas)
![ETL](https://img.shields.io/badge/ETL-Process-orange?style=for-the-badge)

*Zautomatyzowany potok ETL zaprojektowany w celu oczyszczania, transformacji i optymalizacji surowych danych telekomunikacyjnych.*

</div>

---

## 📋 Spis treści
- [O projekcie](#-o-projekcie)
- [Kluczowe funkcjonalności](#-kluczowe-funkcjonalności)
- [Architektura techniczna](#-architektura-techniczna)
- [Instrukcja uruchomienia](#-instrukcja-uruchomienia)

---

## 🎯 O projekcie
Projekt **Data Cleaning & ETL Pipeline** to narzędzie klasy inżynierskiej stworzone, aby zamienić chaotyczne, surowe dane (CSV) w czysty, zoptymalizowany zbiór gotowy do analizy lub trenowania modeli AI. Projekt kładzie nacisk na **jakość danych (Data Quality)**, **efektywność pamięciową** oraz **odporność na błędy (Fault Tolerance)**.

---

## ✨ Kluczowe funkcjonalności
* **Inteligentne czyszczenie:** Automatyczna detekcja braków danych (`NaN`) i ich uzupełnianie medianą (dane numeryczne) lub wartością 'Unknown' (dane tekstowe).
* **Automatyczne kodowanie:** Inteligentne mapowanie zmiennych binarnych (`Yes/No`, `Male/Female`) na wartości `0/1` przy użyciu teorii zbiorów.
* **Optymalizacja pamięci:** Wymuszanie typów danych `int8`, co drastycznie redukuje zużycie RAM przy dużej skali danych.
* **Defensive Programming:** Zaawansowana obsługa błędów za pomocą bloków `try-except`, zapewniająca ciągłość pracy procesu.
* **Standardowe logowanie:** Profesjonalny monitoring przebiegu potoku ETL w czasie rzeczywistym.

---

## ⚙️ Architektura techniczna
Proces ETL został podzielony na trzy moduły:
1. **Extract (E):** Wczytanie surowych danych wejściowych z zabezpieczeniem przed błędami wejścia/wyjścia.
2. **Transform (T):** Główne serce projektu – czyszczenie, typowanie i kodowanie cech.
3. **Load (L):** Zapis przetworzonych danych do zoptymalizowanego formatu CSV.



---

## 🚀 Instrukcja uruchomienia

### 1. Klonowanie repozytorium
```bash
git clone [https://github.com/Krajz04/Data-Cleaning-ETL-Pipeline.git](https://github.com/Krajz04/Data-Cleaning-ETL-Pipeline.git)
cd Data-Cleaning-ETL-Pipeline
