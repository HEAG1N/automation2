# Lab02: Crearea unui script Python pentru interacțiunea cu o API
# Scopul Lucrării
Scopul acestei lucrări de laborator a fost de a dezvolta abilități practice în interacțiunea cu un serviciu web (API) prin intermediul unui script Python. Obiectivele principale au inclus: trimiterea de cereri către un API, procesarea datelor primite în format JSON, gestionarea parametrilor din linia de comandă, salvarea rezultatelor în fișiere și implementarea unui sistem de bază pentru gestionarea erorilor și înregistrarea acestora (logging).

# Mersul Lucrării

Primul pas a constat în configurarea și pornirea serviciului web local, care simulează API-ul de schimb valutar. Acest proces a implicat următorii pași:

S-a asigurat că Docker și Docker Compose sunt instalate pe sistem.

S-a creat un fișier .env pe baza fișierului sample.env, setând o cheie API unică (API_KEY=EXAMPLE_API_KEY).

<img width="974" height="81" alt="image" src="https://github.com/user-attachments/assets/e7806a56-b756-471a-983d-aa70ac64256e" />

Serviciul a fost pornit folosind comanda docker-compose up --build. După finalizare, serviciul a devenit accesibil la adresa http://localhost:8080.

<img width="974" height="465" alt="image" src="https://github.com/user-attachments/assets/655f4600-bc5b-4572-bd8d-7141a78da31f" />

Înainte de a putea rula scriptul, a fost necesară instalarea bibliotecilor externe de care acesta depinde. Dependența principală, requests, este listată în fișierul requirements.txt. Instalarea s-a realizat cu următoarea comandă:

    py -m pip install -r requirements.txt

<img width="974" height="354" alt="image" src="https://github.com/user-attachments/assets/5d6eca4a-0a9b-486e-80a1-425cb76ab3ee" />

Pentru ca scriptul să se poată autentifica la API, cheia API_KEY trebuie să fie disponibilă ca variabilă de mediu în sesiunea terminalului curent. Comanda diferă în funcție de sistemul de operare.

    $env:API_KEY="EXAMPLE_API_KEY"
    
<img width="974" height="38" alt="image" src="https://github.com/user-attachments/assets/d2eca212-657c-46a4-9834-bc96f44c339f" />

# Crearea și Structura Scriptului Python

Conform cerințelor, a fost creat un fișier currency_exchange_rate.py. Scriptul este structurat în mod modular pentru a separa responsabilitățile:

Configurări Globale: La începutul fișierului sunt definite constantele principale: URL-ul API-ului, directorul de ieșire și numele fișierului de log.

Configurarea Logging-ului: Se inițializează sistemul de logging pentru a scrie mesajele atât în consolă, cât și în fișierul debug.log, asigurând compatibilitatea cu caracterele UTF-8.

Funcția fetch_rate_from_api(...): Această funcție este responsabilă exclusiv de comunicarea cu API-ul. Ea construiește URL-ul, trimite cererea POST cu parametrii necesari și gestionează erorile de rețea sau de decodare JSON. În caz de eroare de la API, aceasta este înregistrată în log.

Funcția save_data_to_file(...): Această funcție se ocupă de salvarea datelor primite. Verifică dacă directorul de ieșire există (și îl creează dacă este necesar), apoi scrie datele în format JSON într-un fișier cu un nume dinamic.

Funcția main(): Acesta este punctul de intrare al scriptului. Preia cheia API din variabilele de mediu, validează argumentele primite din linia de comandă și orchestrează apelurile către celelalte două funcții.

# Testarea Scriptului

<img width="974" height="132" alt="image" src="https://github.com/user-attachments/assets/42c31b30-ab6b-4d51-a007-772b6c0ed57b" />

# Concluzii

În cadrul acestei lucrări de laborator, am realizat cu succes un script Python capabil să interacționeze cu un API web. Am aprofundat cunoștințele despre protocolul HTTP, formatul de date JSON și am utilizat eficient biblioteci Python precum requests, sys și os. Utilizarea variabilelor de mediu pentru stocarea cheii API a contribuit la crearea unui cod mai sigur și mai configurabil. Implementarea unui sistem de logging s-a dovedit a fi esențială pentru depanare și monitorizarea execuției scriptului. Obiectivele lucrării au fost atinse, demonstrând capacitatea de a automatiza procesul de colectare a datelor de la un serviciu extern.

# Bibliografie:

Documentația oficială Python 3: https://docs.python.org/3/

Documentația bibliotecii requests: https://requests.readthedocs.io/

Documentația oficială Docker: https://docs.docker.com/

Specificațiile formatului JSON: https://www.json.org/json-en.html

Modulul os — Miscellaneous operating system interfaces: https://docs.python.org/3/library/os.html
