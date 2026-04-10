#<p class="product-new-price"
from bs4 import BeautifulSoup
import requests
import smtplib
from apscheduler.schedulers.blocking import BlockingScheduler
from email.mime.text import MIMEText
url = "https://www.emag.ro/telefon-mobil-apple-iphone-17-pro-max-1tb-5g-cosmic-orange-mfyw4zd-a/pd/D599FV3BM/?ref=fam#1-TB"
with open("D:\\parola.txt","r")as fisier_parola:
    parola_google=fisier_parola.read().strip()


email='larisaroca2@gmail.com'
email_destinatar='larisaroca2@gmail.com'


def send_email():
    msg=MIMEText(f"pretul a scazut la {pret_emag()}")
    msg['subject']='a scazut pretul la produsul tau'
    msg['from']=email
    msg['to']=email_destinatar
    with smtplib.SMTP_SSL('smtp.gmail.com',465) as smtp_server:
        smtp_server.login(email,parola_google)
        smtp_server.sendmail(email,email_destinatar,msg.as_string())
    print("email ul a fost trimis cu succes!")

def afisare_totala() :
    r= requests.get(url)
    continut_html = r.text
    with open("C:\\Users\\Larisa\\OneDrive\\Desktop\\MAP\\emag.html","w",encoding="utf-8") as fisier:
        fisier.write(continut_html)
        print(r.text)
pret_de_referinta=9980
def pret_emag():
    req=requests.get(url)
    soup= BeautifulSoup(req.text,"html.parser")
    pret= soup.find('p',attrs={'class':"product-new-price"}).text
    pret_nou=pret[0:5]
    pret_nou=pret_nou.replace(".","")
    pret_nou=int(pret_nou)
    return pret_nou
   
    #print(pret)

def verificare_trimitere_email():
    pret_nou=pret_emag()
    if (pret_nou<pret_de_referinta):
        print('Pretul a scazut ')
        send_email()


def job():
    print("job-ul ruleaza...")
    schedulers=BlockingScheduler()
    schedulers.add_job(pret_emag,'interval',seconds=10)
    schedulers.start()

def titlu_emag():
    req=requests.get(url)
    soup= BeautifulSoup(req.text,"html.parser")
    pret= soup.find('h1',attrs={'class':"page-title"}).text
    print(pret)
#titlu_emag()  
#afisare_totala()
#pret_emag()
#job()
verificare_trimitere_email()
