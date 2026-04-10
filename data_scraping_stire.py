from bs4 import BeautifulSoup
import requests
from apscheduler.schedulers.blocking import BlockingScheduler
url="https://www.mediafax.ro/"

def titlu_stire():

    req=requests.get(url)
    soup= BeautifulSoup(req.text,"html.parser")
    titlu= soup.find('h3',attrs={'class':"article__title"}).text
    
    print(titlu)
    
titlu_stire()

def descriere_stire(): 
    req=requests.get(url)
    soup= BeautifulSoup(req.text,"html.parser")
    descriere=soup.find('div',attrs={'class':'clamp-3'}).text
    print(descriere)
descriere_stire()

