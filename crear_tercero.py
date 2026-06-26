from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def iniciar_driver_tercero():

    driver = webdriver.Edge()

    driver.maximize_window()
    driver.get("https://siigonube.siigo.com/#/portal/accountanthome")

    time.sleep(30)
    driver.find_element(By.ID, "siigoSignInName").send_keys("macarcauchospereira@gmail.com")
    driver.find_element(By.ID, "siigoPassword").send_keys("unPASOALAVEZ01#")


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

    time.sleep(10)


    driver.find_element(By.XPATH, "//p[contains(text(),'Crea un Tercero')]").click()

    

    localizarInput = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "/html/body/div[1]/div/div/div[2]/div[2]/div[5]/div/thirdparty-root/div/div/app-third-party-detail/div/div[5]/div[1]/app-third-party-basic-data/siigo-card-web/div/div/div/div/div[1]/div[1]/div[3]/siigo-identification-input-web//div/div[1]/input")
        )
    )

    print("se ubico el ELEMENTO.....")

    time.sleep(2)


    driver.find_element(By.XPATH, "//button[contains(text(),'Guardar')]")

    print("se GUARDO EL TERCERO")




    input("Presiona ENTER para cerrar...")

iniciar_driver_tercero()
