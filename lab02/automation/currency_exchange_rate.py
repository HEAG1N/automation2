# -*- coding: utf-8 -*-

"""
Script pentru a interoga un API de schimb valutar și a salva datele.
Acest script este conceput ca un material didactic pentru a demonstra
concepte cheie: interacțiunea cu un API, gestionarea argumentelor din linia de comandă,
procesarea JSON și gestionarea erorilor.
"""

import os
import sys
import json
import logging
import requests

# --- Configurări Globale ---
API_BASE_URL = "http://localhost:8080"
OUTPUT_DIRECTORY = "results"
LOG_FILE_NAME = "debug.log"

# --- Configurarea Sistemului de Logging ---
# SOLUȚIA: Am adăugat `encoding='utf-8'` pentru a asigura compatibilitatea
# cu toate caracterele, indiferent de sistemul de operare.
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE_NAME, encoding='utf-8'),
        logging.StreamHandler() # StreamHandler va prelua encoding-ul de la setarea globală
    ]
)
# Setăm encoding-ul și pentru handler-ul de consolă explicit pe Windows
if sys.platform == "win32":
    try:
        # Încercăm să setăm encoding-ul consolei la UTF-8.
        # Acest lucru poate eșua în unele terminale vechi.
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except TypeError:
        # Dacă reconfigure nu este disponibil (versiuni mai vechi de Python)
        # lăsăm sistemul să se descurce cum poate.
        pass


def fetch_rate_from_api(api_key, currency_from, currency_to, date):
    """
    Funcție dedicată pentru a comunica cu API-ul.
    Returnează datele primite sau None în caz de eroare.
    """
    endpoint_url = f"{API_BASE_URL}/?from={currency_from}&to={currency_to}&date={date}"
    payload = {'key': api_key}
    
    logging.info(f"Se trimite cererea către: {endpoint_url}")
    
    try:
        response = requests.post(endpoint_url, data=payload, timeout=10)
        response.raise_for_status() 
        data = response.json()
        
        if data.get("error"):
            logging.error(f"Eroare de la API: {data['error']}")
            return None
            
        return data['data']
        
    except requests.exceptions.RequestException as e:
        logging.error(f"Eroare de rețea sau HTTP: {e}")
        return None
    except json.JSONDecodeError:
        logging.error("Nu s-a putut decoda răspunsul JSON de la server.")
        return None

def save_data_to_file(data, directory, filename_prefix):
    """
    Funcție pentru a salva datele într-un fișier JSON.
    """
    try:
        if not os.path.exists(directory):
            os.makedirs(directory)
            logging.info(f"Directorul '{directory}' a fost creat.")
            
        file_path = os.path.join(directory, f"{filename_prefix}.json")
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
            
        logging.info(f"Datele au fost salvate cu succes în: {file_path}")
        return True
        
    except IOError as e:
        logging.error(f"Nu s-a putut scrie în fișierul {file_path}: {e}")
        return False

def main():
    """
    Punctul de intrare principal al scriptului.
    """
    api_key = os.getenv("API_KEY")
    if not api_key:
        logging.error("Variabila de mediu API_KEY nu este setată. Seteaz-o înainte de a rula.")
        sys.exit(1)

    if len(sys.argv) != 4:
        logging.error("Utilizare: python rate_fetcher.py <FROM_CURRENCY> <TO_CURRENCY> <YYYY-MM-DD>")
        sys.exit(1)
        
    currency_from = sys.argv[1].upper()
    currency_to = sys.argv[2].upper()
    request_date = sys.argv[3]
    
    exchange_data = fetch_rate_from_api(api_key, currency_from, currency_to, request_date)
    
    if exchange_data:
        filename_prefix = f"{currency_from}_{currency_to}_{request_date}"
        save_data_to_file(exchange_data, OUTPUT_DIRECTORY, filename_prefix)
    else:
        logging.warning("Procesul s-a încheiat fără a salva date, din cauza unei erori anterioare.")
        sys.exit(1)

if __name__ == "__main__":
    main()

