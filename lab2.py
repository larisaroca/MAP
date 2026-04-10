#pip3 install numele_bibliotecii
#pip3 install autogui
#pip3 install keyboard
import pyautogui
import keyboard
import time

def cautare_google():
    time.sleep(5)
    if pyautogui.locateOnScreenhttps://www.youtube.com/@DanCadar/videos
    (r"C:\ptbot.png",confidence=0.8) !=None:
        camp_google =pyautogui.locateOnScreen(r"C:\ptbot.png",confidence=0.8)
        pyautogui.click(camp_gohttps://www.youtube.com/@DanCadar/videos
        ogle)
def cautare_google_pozitie(): 

    time.sleep(5)
    pyautogui.click(796,208)
    pyautogui.write("https://www.youtube.com/@DanCadar/videos")
    time.sleep(1.5)
    pyautogui.press('enter')


def afisare_coordonate():
    while not keyboard.is_pressed('x'):
        print(pyautogui.position())
#afisare_coordonate()
raspuns=pyautogui.confirm("doriti sa incepeti rularea programului?","confirmare")
if raspuns=="ok":
    cautare_google_pozitie()
else:
    pyautogui.alert("ati ales anulare")
cautare_google_pozitie()
#cautare_google
