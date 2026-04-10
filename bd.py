import sqlite3
import random
def adaugare_scuze():
    conexiune=sqlite3.connect(r'C:\Users\Larisa\OneDrive\Desktop\scuze.db')
    cursor=conexiune.cursor()
    cursor.execute('''
              CREATE TABLE IF NOT EXISTS scuze(
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              scuze_text TEXT NOT NULL
              )
              ''')
    scuza_noua=input("introdu o noua scuza: ")
    cursor.execute('INSERT INTO scuze(scuze_text)VALUES(?)',(scuza_noua,))
    conexiune.commit()
    print('scuza ta a fost daugata cu succes')
    conexiune.close()

def genereaza_scuze():
    conexiune=sqlite3.connect(r'C:\Users\Larisa\OneDrive\Desktop\scuze.db')
    cursor=conexiune.cursor()
    cursor.execute('SELECT scuze_text FROM scuze')
    scuzele_din_db=cursor.fetchall()
    if(scuzele_din_db):
        scuza_aleasa=random.choice(scuzele_din_db)[0]
        print(f"scuza ta penibila este:{scuza_aleasa}")
    else:
        print("nu exista scuze in db. mai baga o fisa")
    conexiune.close()

def stergere_scuza():
    conexiune=sqlite3.connect(r'C:\Users\Larisa\OneDrive\Desktop\scuze.db')
    cursor=conexiune.cursor()
    cursor.execute('SELECT * FROM scuze')
    scuza_aleasa=cursor.fetchall()
    for scuze in scuza_aleasa:
        print(f"{scuze[0]}:{scuze[1]}")
    id_de_sters=input("intrdu id ul scuzei pe care vrei sa o stergi: ")
    cursor.execute('DELETE FROM scuze WHERE id=?',(id_de_sters,))
    conexiune.commit()
    print("scuza ta a fost stearsa din baza de date")
    conexiune.close()

while True:
    print("\n##### MENIU #####")
    print("1.adauga scuze")
    print("2.genereaza scuze")
    print("3.sterge o scuza")
    print("0.iesire")
    alegere=int(input("alege o optiune: "))
    match alegere:
        case 1:
            adaugare_scuze()
        case 2:
            genereaza_scuze()
        case 3:
            stergere_scuza()
        case 0:
            print("la revedere")
            break
        case _:
            print("nu ai ales o optiune valida")

