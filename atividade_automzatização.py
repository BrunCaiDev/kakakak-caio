import os
import csv
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pyautogui
import time

# 1. Criar pasta
# os.mkdir("Relatorios")

# 2. Coletar título do site
resposta = requests.get("https://books.toscrape.com")
site = BeautifulSoup(resposta.text, "html.parser")
titulo = site.find("h1").text

print("Título do site:", titulo)

# 3. Salvar em CSV
with open("Relatorios/Site.csv", "w", newline="") as arquivo:
    escritor = csv.writer(arquivo, delimiter=",", lineterminator="\n")
    escritor.writerow(["Nome do site:"])
    
    

# 4. Ler do CSV e enviar para formulário
textoo = csv.reader("")

achamento = textoo.find_elements(By.CLASS_NAME, "whsOnd")



# 5. Aviso com pyautogui
time.sleep(2)
pyautogui.press("Win")
pyautogui.write("Relatório Enviado!")