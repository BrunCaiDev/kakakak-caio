
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.keys import Keys
# import time



# options = Options()
# options.headless = False 


# navegador = webdriver.Chrome(options=options)


# navegador.get("https://docs.google.com/forms/d/e/1FAIpQLSe1kM6GuDUR34BcH88YdKuiCcjCQVevFWhElbNLtsoBHGob2A/viewform?usp=dialog")



# campos = navegador.find_elements(By.CLASS_NAME, "whsOnd")

# campos[0].send_keys("CaioBruno")

# campos[1].send_keys("Amebamaior@gmail.com")


# time.sleep(3)



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.keys import Keys
# import time


# # Configurações do navegador
# options = Options()
# options.headless = False 



# navegador = webdriver.Chrome(options=options)



# navegador.get("https://docs.google.com/forms/d/e/1FAIpQLSe1kM6GuDUR34BcH88YdKuiCcjCQVevFWhElbNLtsoBHGob2A/viewform?usp=dialog")



# campo_nome = navegador.find_element(By.XPATH, '//div[@class="Hvn9fb" and contains(text(), "Nome")]')
# campo_nome.send_keys("João da Silva")


# campo_email = navegador.find_element(By.XPATH, '//div[@class="Hvn9fb" and contains(text(), "Email")]')
# campo_email.send_keys("joao@email.com")




from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time


# Configurações
options = webdriver.ChromeOptions()
options.headless = False


navegador = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


navegador.get("https://docs.google.com/forms/d/e/1FAIpQLSe1kM6GuDUR34BcH88YdKuiCcjCQVevFWhElbNLtsoBHGob2A/viewform?usp=dialog")


time.sleep(2)


campos = navegador.find_elements(By.CLASS_NAME, "whsOnd")


campos[0].send_keys("João da Silva")
campos[1].send_keys("joao@email.com")


time.sleep(3)
