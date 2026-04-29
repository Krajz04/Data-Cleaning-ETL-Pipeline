#!/usr/bin/env python
# coding: utf-8

import pandas as pd

# Ustawienia wyświetlania: zapewniają, że Pandas nie ucina kolumn w konsoli
pd.set_option('display.max_columns', 100) 
pd.set_option('display.max_colwidth', None)

def clean_data(df):
    """
    Funkcja wykrywa brakujące dane (NaN) i czyści je:
    - Numeryczne kolumny wypełnia medianą.
    - Tekstowe (kategoryczne) wypełnia etykietą 'Unknown'.
    """
    # Znajdź kolumny, w których występują braki danych
    missing_data = df.isna().sum()
    missing_data = missing_data[missing_data > 0]

    if missing_data.empty:
        print("Data integrity check passed: No missing values found.")
        return df

    print(f'Detected missing values in {len(missing_data)} column(s).')

    # Iteracja po nazwach kolumn z brakami (używamy .index)
    for col in missing_data.index:
        # Jeśli typ danych to float lub int, wypełniamy medianą
        if df[col].dtype in ['float64', 'int64', 'int32']:
            df[col] = df[col].fillna(df[col].median())
        # W przeciwnym razie (obiekty/tekst) wypełniamy wartością 'Unknown'
        else:
            df[col] = df[col].fillna('Unknown')
    return df

def check_types(df):
    """
    Weryfikuje, czy w DataFrame pozostały jeszcze kolumny typu 'object' (tekstowe).
    W inżynierii danych dążymy do pełnej konwersji na dane numeryczne.
    """
    non_numeric = df.select_dtypes(include=['object']).columns

    if len(non_numeric) > 0:
        print(f'Warning: The following columns remain as strings: {list(non_numeric)}')
    else:
        print('Data type verification successful: All columns are numeric.')

def encoding_col(df):
    """
    Automatyczne kodowanie zmiennych binarnych (Yes/No, Male/Female) na 0 i 1.
    Funkcja jest elastyczna dzięki wykorzystaniu teorii zbiorów (issubset).
    """
    # Słownik mapowania wartości tekstowych na liczby
    mapping = {
        'Yes': 1, 'No': 0,
        'No internet service': 0, 
        'No phone service': 0,
        'Male': 1, 'Female': 0,
    }
    
    # Iteracja po wszystkich kolumnach w celu znalezienia tych pasujących do mapowania
    for col in df.columns:
        unique_vals = df[col].dropna().unique()

        # Sprawdzamy, czy unikalne wartości kolumny są podzbiorem naszego słownika
        # Jeśli tak, oznacza to, że kolumna jest "binarna" w kontekście naszych potrzeb
        if set(unique_vals).issubset(mapping.keys()):
            print(f'Formatting column: {col}')
            # Mapowanie wartości i wymuszenie typu int8 dla oszczędności pamięci
            df[col] = df[col].map(mapping).astype('int8')
            
    check_types(df)
    return df

def run():
    """
    Funkcja główna (Main) realizująca potok ETL:
    Extract (wczytanie), Transform (czyszczenie i kodowanie), Load (zapis).
    """
    try:
        print("Starting data ingestion...")
        # Wczytanie pliku CSV
        df = pd.read_csv('customer_data.csv')
        
        # Wykonanie procesów transformacji
        df = clean_data(df)
        df = encoding_col(df)

        # Zapisanie przetworzonych danych do nowego pliku
        df.to_csv('processed_data.csv', index=False)
        print('Pipeline executed successfully: Processed data saved.')
        
    except FileNotFoundError:
        # Obsługa błędu, gdy plik nie istnieje
        print('Error: Input file "customer_data.csv" not found.')
    except pd.errors.EmptyDataError:
        # Obsługa błędu, gdy plik jest pusty
        print('Error: The input file is empty.')
    except Exception as e:
        # Obsługa pozostałych nieprzewidzianych błędów
        print(f'An unexpected error occurred: {e}')

# Standardowe wywołanie skryptu w Pythonie
if __name__ == '__main__':
    run()