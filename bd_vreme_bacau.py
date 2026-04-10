#creati o baza de date in interiorul careia introduceti vremea din bacau.
import requests
import sqlite3
import sys
from datetime import datetime

URL = "https://api.openweathermap.org/data/2.5/weather"
API_KEY = "c348f67c9da066e738c66adacb384c96"
DATABASE = "vreme_locala.db"

def configurare_db():
    conexiune = sqlite3.connect(DATABASE)
    cursor = conexiune.cursor() 
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conditii_meteo (
            city_id INTEGER PRIMARY KEY,
            oras TEXT,
            temperatura REAL,
            descriere TEXT,
            data_extragere TEXT
        )
    """)
    conexiune.commit()
    conexiune.close()
    print("baza de date a fost configurata cu succes")

def preluare_date_api(oras):
    parametri = {
        'q': oras,
        'appid': API_KEY,
        'units': 'metric',
        'lang': 'ro'
    }
    
    try:
        raspuns = requests.get(URL, params=parametri, timeout=8)
        raspuns.raise_for_status()
        date = raspuns.json()
        return date
    except requests.exceptions.RequestException as e:
        print(f"eroare la api: {e}")
        return None

def adaugare_vreme():
    oras = input("introdu numele orasului: ")
    if not oras:
        print("numele orasului nu poate fi gol")
        return
        
    date_api = preluare_date_api(oras)
    if not date_api:
        print("nu s-au putut prelua datele de la api")
        return

    city_id = date_api.get('id')
    nume_oras = date_api.get('name')
    temperatura = date_api.get('main', {}).get('temp')
    descriere = date_api.get('weather', [{}])[0].get('description')
    
    unix_timestamp = date_api.get('dt')
    if unix_timestamp:
        data_extragere = datetime.fromtimestamp(unix_timestamp).strftime('%Y-%m-%d %H:%M:%S')
    else:
        data_extragere = "N/A"

    if all([city_id, nume_oras, temperatura, descriere]):
        try:
            conexiune = sqlite3.connect(DATABASE)
            cursor = conexiune.cursor()
            cursor.execute("""
                INSERT OR REPLACE INTO conditii_meteo 
                (city_id, oras, temperatura, descriere, data_extragere)
                VALUES (?, ?, ?, ?, ?)
            """, (city_id, nume_oras, temperatura, descriere, data_extragere))
            conexiune.commit()
            print(f"vremea pentru {nume_oras} a fost adaugata cu succes")
            print(f"temperatura: {temperatura}°C, conditie: {descriere}")
            conexiune.close()
        except sqlite3.Error as e:
            print(f"eroare la salvarea in baza de date: {e}")
    else:
        print("date insuficiente de la api")

def afisare_vreme():
    conexiune = sqlite3.connect(DATABASE)
    cursor = conexiune.cursor()
    
    cursor.execute("SELECT * FROM conditii_meteo ORDER BY oras")
    inregistrari = cursor.fetchall()
    
    if inregistrari:
        print("\n--- toate inregistrarile din baza de date ---")
        for inregistrare in inregistrari:
            print(f"id:{inregistrare[0]} | oras:{inregistrare[1]} | temp:{inregistrare[2]}°C | vreme:{inregistrare[3]} | data:{inregistrare[4]}")
        print("---------------------------------------------")
    else:
        print("nu exista inregistrari in baza de date")
        
    conexiune.close()

def stergere_vreme():
    conexiune = sqlite3.connect(DATABASE)
    cursor = conexiune.cursor()
    
    cursor.execute("SELECT * FROM conditii_meteo ORDER BY oras")
    inregistrari = cursor.fetchall()
    
    if not inregistrari:
        print("nu exista inregistrari de sters")
        conexiune.close()
        return
        
    print("\n--- inregistrari disponibile pentru stergere ---")
    for inregistrare in inregistrari:
        print(f"{inregistrare[0]}: {inregistrare[1]} - {inregistrare[2]}°C - {inregistrare[3]}")
    
    try:
        id_de_sters = input("\nintrodu id-ul orasului pe care vrei sa il stergi: ")
        if not id_de_sters:
            print("id-ul nu poate fi gol")
            conexiune.close()
            return
       
        cursor.execute("SELECT oras FROM conditii_meteo WHERE city_id = ?", (id_de_sters,))
        oras_gasit = cursor.fetchone()
        
        if oras_gasit:
            cursor.execute("DELETE FROM conditii_meteo WHERE city_id = ?", (id_de_sters,))
            conexiune.commit()
            print(f"inregistrarea pentru {oras_gasit[0]} a fost stearsa din baza de date")
        else:
            print("id-ul introdus nu exista in baza de date")
            
    except ValueError:
        print("te rog introdu un id valid (numar)")
    except Exception as e:
        print(f"eroare la stergere: {e}")
    finally:
        conexiune.close()

configurare_db()

while True:
    print("\n##### MENIU VREME #####")
    print("1. adauga vreme pentru oras")
    print("2. afiseaza toata vremea")
    print("3. sterge vreme pentru oras")
    print("0. iesire")
    
    try:
        alegere = int(input("alege o optiune: "))
    except ValueError:
        print("te rog introdu un numar valid")
        continue
        
    match alegere:
        case 1:
            adaugare_vreme()
        case 2:
            afisare_vreme()
        case 3:
            stergere_vreme()
        case 0:
            print("la revedere")
            break
        case _:
            print("nu ai ales o optiune valida")