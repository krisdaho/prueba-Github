from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



def iniciar_driver():
    
    driver = webdriver.Edge()
    
    driver.maximize_window()
    driver.get("https://siigonube.siigo.com/#/portal/accountanthome")

    time.sleep(25)
    driver.find_element(By.ID, "siigoSignInName").send_keys("macarcauchospereira@gmail.com")
    driver.find_element(By.ID, "siigoPassword").send_keys("unPASOALAVEZ01#")

    # AMPARO --- usuario: contabilidad.galeanoamparo@gmail.com clave: Galeano9731*
    # MACAR --- usuario: macarcauchospereira@gmail.com clave: unPASOALAVEZ01#

    
    
    time.sleep(3)

    driver.find_element(By.ID, "siigoNext").click()
    
    
    time.sleep(3)

    wait = WebDriverWait(driver, 10)

    boton = wait.until(
        EC.element_to_be_clickable((
            By.XPATH, "//h6[contains(text(),'Mis clientes')]/ancestor::button"
            ))
        )

    boton.click()

    time.sleep(10)

    boton2 = wait.until(
        EC.element_to_be_clickable((
            By.XPATH, "//p[contains(text(),'Ingresar')]/ancestor::button"
            ))
        )
    
    boton2.click()

    return driver
    

