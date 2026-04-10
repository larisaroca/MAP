import requests
import tkinter as tk
from tkinter import messagebox
import pandas as pd

# BackEnd
def obtine_vremea():
    oras = entry_oras.get()
    if not oras:
        messagebox.showwarning("ATENTIE", "Te rog sa introduci un nume de oras")
        return
    API_KEY = "c348f67c9da066e738c66adacb384c96"
    URL = "https://api.openweathermap.org/data/2.5/weather"
    parametrii = {
      "q": oras,
      "appid": API_KEY,
      "units":"metric",
      "lang":"ro" 
    }
    try:
        raspuns = requests.get(URL, params=parametrii)
        data = raspuns.json()
        if raspuns.status_code==200:
            descriere = data["weather"][0]["description"]
            temperatura = data["main"]["temp"]
            latitudine = data["coord"]["lat"]
            longitudine = data["coord"]["lon"]
            
            label_oras_val.config(text=oras)
            label_descriere_val.config(text=descriere)
            label_temperatura_val.config(text=f"{temperatura:.1f}")
            label_latitudine_val.config(text=f"{latitudine}")
            label_longitudine_val.config(text=f"{longitudine}")
        else:
            messagebox.showerror("EROARE","Nu am putut gasi orasul")
            label_latitudine_val.config(text="-")
            label_longitudine_val.config(text="-")
    except Exception as e:
        messagebox.showerror("EROARE",f"A aparut problema: \n {e}")

def afiseaza_in_fisier():
    oras = entry_oras.get()
    if not oras:
        messagebox.showwarning("ATENTIE", "Te rog sa introduci un nume de oras")
        return
    API_KEY = "c348f67c9da066e738c66adacb384c96"
    URL = "https://api.openweathermap.org/data/2.5/weather"
    parametrii = {
      "q": oras,
      "appid": API_KEY,
      "units":"metric",
      "lang":"ro" 
    }
    try:
        raspuns = requests.get(URL, params=parametrii)
        data = raspuns.json()
        if raspuns.status_code==200:
            descriere = data["weather"][0]["description"]
            temperatura = data["main"]["temp"]
            latitudine = data["coord"]["lat"]
            longitudine = data["coord"]["lon"]

            label_oras_val.config(text=oras)
            label_descriere_val.config(text=descriere)
            label_temperatura_val.config(text=f"{temperatura:.1f}")
            label_latitudine_val.config(text=f"{latitudine}")
            label_longitudine_val.config(text=f"{longitudine}")
            
        else:
            messagebox.showerror("EROARE","Nu am putut gasi orasul")
            return
    except Exception as e:
        messagebox.showerror("EROARE",f"A aparut problema: \n {e}")
        return

    continut_fisier = f"Oras: {oras}\nStare vremii: {descriere}\nTemperatura: {temperatura:.1f}\nLatitudine: {latitudine}\nLongitudine: {longitudine}\n"
    try:
        with open('C:\\Users\\Larisa\\OneDrive\\Desktop\\vremea_api.txt','w') as fisier_iesire:
            fisier_iesire.write(continut_fisier)
        messagebox.showinfo("SUCCES", "Datele au fost salvate în fisier!")
    except Exception as e:
         messagebox.showerror("EROARE",f"Nu s-a putut scrie in fisier: \n {e}")


# Asta este partea vizuala a aplicatiei(Front End)
root = tk.Tk()
root.title("Starea vremii folosind openWeather api")
root.geometry("400x450")
root.config(padx=20,pady=20)
tk.Label(root,text="Introdu numele orasului: ", font = ("Arial",12)).pack()
entry_oras = tk.Entry(root, font = ("Arial",12), justify="center")
entry_oras.pack(pady=10)

tk.Button(root, text="Afiseaza vremea", font = ("Arial",12), command = obtine_vremea).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text = "Oras",font = ("Arial",12)).grid(row=0,column=0,sticky="e")
tk.Label(frame, text = "Vreme",font = ("Arial",12)).grid(row=1,column=0,sticky="e")
tk.Label(frame, text = "Temperatura",font = ("Arial",12)).grid(row=2,column=0,sticky="e")
tk.Label(frame, text = "Latitudine",font = ("Arial",12)).grid(row=3,column=0,sticky="e")
tk.Label(frame, text = "Longitudine",font = ("Arial",12)).grid(row=4,column=0,sticky="e")

label_oras_val = tk.Label(frame, text = "-")
label_oras_val.grid(row=0,column=1, sticky="w")

label_descriere_val = tk.Label(frame, text = "-")
label_descriere_val.grid(row=1,column=1, sticky="w")

label_temperatura_val = tk.Label(frame, text = "-")
label_temperatura_val.grid(row=2, column=1, sticky="w")

label_latitudine_val = tk.Label(frame, text = "-")
label_latitudine_val.grid(row=3, column=1, sticky="w")

label_longitudine_val = tk.Label(frame, text = "-")
label_longitudine_val.grid(row=4, column=1, sticky="w")


tk.Button(root, text="Afiseaza in fisier", font = ("Arial",12), command = afiseaza_in_fisier).pack(pady=10)

root.mainloop()



