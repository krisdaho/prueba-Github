from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from login import iniciar_driver
from lector_excel import cargueIngresos


driver = iniciar_driver()

# INSTANCIACION de dataframe de documentos
cargueIngresos = cargueIngresos

wait = WebDriverWait(driver,15)

def contabilizacion_ingresos():
    
    time.sleep(10)

    # TIPO DE ACCION - CREACION DE COMPROBANTE CONTABLE
    
    driver.find_element(By.XPATH, "//p[contains(text(),'Crea un Comprobante contable')]").click()

    time.sleep(10)

   
    for index, fila in cargueIngresos.iterrows():
        documento = fila["NIT"]
        VlrBase = fila["VALOR FACTURA"]
        facturaNumero = fila["No FACTURA"]
        fechaDocumento = fila["FECHA"]
        
        print (facturaNumero)  

        #AJUSTE porcentaje pantalla
        
        driver.execute_script("document.body.style.zoom='80%'") 
          

        # Selector de TIPO DE COMPROBANTE    

        wait.until(
            EC.element_to_be_clickable((By.ID, "ddlType_dropdownSelect"))
        
        ).click()

        time.sleep(2)

        driver.find_element(By.XPATH, "//option[contains(text(), 'CC-11 - Factura Electronica de Venta')]").click() #CAMBIAR

        # AMPARO CC-12 - Factura Electronica de Venta
        # MACAR CC-11 - Factura Electronica de Venta

        time.sleep(2)

        # config. de FECHA

        driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div[2]/div[5]/div/journal-entry-root/div/div/journal-entry/div/div[1]/div[2]/div/journal-entry-header/div/div[2]/div[1]/div/div/siigo-datepicker/div/div[1]/dx-date-box/div/div/div[1]/input").clear()

        time.sleep(2)
        
        input_fecha = driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div[2]/div[5]/div/journal-entry-root/div/div/journal-entry/div/div[1]/div[2]/div/journal-entry-header/div/div[2]/div[1]/div/div/siigo-datepicker/div/div[1]/dx-date-box/div/div/div[1]/input")
        
        driver.execute_script("""
            arguments[0].value = arguments[1];
            arguments[0].dispatchEvent(new Event('input', {bubbles: true}));
            arguments[0].dispatchEvent(new Event('change', {bubbles: true}));
            """, input_fecha,fechaDocumento)
    
        time.sleep(2)

        # registro de No. FACTURA

        driver.find_element(By.ID, "txtNumeration").clear()

        time.sleep(2)

        driver.find_element(By.ID, "txtNumeration").send_keys(facturaNumero)

        time.sleep(2)

        # 1ra fila SELECCIONAR de cuenta contable 

        driver.find_element(By.ID, "editingacConcept_autocompleteInput").send_keys("11050501")

        time.sleep(2)

        driver.find_element(By.XPATH, "//div[contains(text(), '11050501')]").click()

        time.sleep(2)

        # 1ra fila SELECCIONAR de tercero

        driver.find_element(By.ID, "editingacAccount_autocompleteInput").send_keys(documento)

        time.sleep(2)

        driver.find_element(By.XPATH, f"//div[contains(text(), '{documento}' )]").click()

        time.sleep(2)

        # 1ra fila REGISTRO naturaleza DEBITO

        driver.find_element(By.ID, "editingnumDebit_siigoInputDecimal").clear()

        time.sleep(2)

        driver.find_element(By.ID, "editingnumDebit_siigoInputDecimal").send_keys(VlrBase)

        time.sleep(2)
        
        driver.find_element(By.ID, "addIcon").click()
        
        time.sleep(2)

        # 2da fila REGISTRO de cuenta contable

        driver.find_element(By.ID, "editingacConcept_autocompleteInput").send_keys("41350101")  #CAMBIAR

        time.sleep(2)

        driver.find_element(By.XPATH, "//div[contains(text(), '41350101')]").click() #CAMBIAR

        # amparo 41206201
        # macar 41350101
        
        time.sleep(2)

        # 2do REGISTRO naturaleza  CREDITO

        driver.find_element(By.ID, "editingnumCredit_siigoInputDecimal").clear()

        time.sleep(2)

        driver.find_element(By.ID, "editingnumCredit_siigoInputDecimal").send_keys(VlrBase)

        time.sleep(2)

        driver.find_element(By.ID, "addIcon").click()

        time.sleep(2)

        # GUARDAR comprobante y crer nuevo

        driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div[2]/div[5]/div/journal-entry-root/div/div/journal-entry/div/div[2]/siigo-drop-down-button/div/div/button/div/span[1]").click()

        driver.find_element(By.XPATH, "//div[contains(text(),'Guardar y nuevo')]/ancestor::li").click()
            

        print(f"se encontro el BOTON GUARDAR Y NUEVO y se digito la FE {facturaNumero}")
        
        
        time.sleep(5)

    



contabilizacion_ingresos()

####_________________________________________________________________________________________________________________######

# # Selector de TIPO DE COMPROBANTE    

#     driver.find_element(By.ID, "ddlType_dropdownSelect").click()

#     time.sleep(2)

#     driver.find_element(By.XPATH, "//option[contains(text(), 'CC-11 - Factura Electrónica')]").click()

#     time.sleep(2)

#     # config. de FECHA

#     driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div[2]/div[5]/div/journal-entry-root/div/div/journal-entry/div/div[1]/div[2]/div/journal-entry-header/div/div[2]/div[1]/div/div/siigo-datepicker/div/div[1]/dx-date-box/div/div/div[1]/input").clear()

#     time.sleep(2)
    
#     input_fecha = driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div[2]/div[5]/div/journal-entry-root/div/div/journal-entry/div/div[1]/div[2]/div/journal-entry-header/div/div[2]/div[1]/div/div/siigo-datepicker/div/div[1]/dx-date-box/div/div/div[1]/input")
    
#     driver.execute_script("""
#         arguments[0].value = '31/12/2025';
#         arguments[0].dispatchEvent(new Event('input', {bubbles: true}));
#         arguments[0].dispatchEvent(new Event('change', {bubbles: true}));
#         """, input_fecha)
   
#     time.sleep(2)

#     # registro de No. FACTURA

#     driver.find_element(By.ID, "txtNumeration").clear()

#     time.sleep(2)

#     driver.find_element(By.ID, "txtNumeration").send_keys("1234455666")

#     time.sleep(2)

#     # 1ra fila SELECCIONAR de cuenta contable 

#     driver.find_element(By.ID, "editingacConcept_autocompleteInput").send_keys("22050501")

#     time.sleep(2)

#     driver.find_element(By.XPATH, "//div[contains(text(), '22050501')]").click()

#     time.sleep(2)

#     # 1ra fila SELECCIONAR de cuenta contable 

#     driver.find_element(By.ID, "editingacAccount_autocompleteInput").send_keys("amparo")

#     time.sleep(2)

#     driver.find_element(By.XPATH, "//div[contains(text(), '25077682')]").click()

#     time.sleep(2)

#     # 1ra fila REGISTRO naturaleza DEBITO

#     driver.find_element(By.ID, "editingnumDebit_siigoInputDecimal").clear()

#     time.sleep(2)

#     driver.find_element(By.ID, "editingnumDebit_siigoInputDecimal").send_keys("5652462")

#     time.sleep(2)
    
#     driver.find_element(By.ID, "addIcon").click()
    
#     time.sleep(2)

#     # 2da fila REGISTRO de cuenta contable

#     driver.find_element(By.XPATH, "//div[contains(text(), '11050501')]").click()
    
#     time.sleep(2)

#     # 2do REGISTRO naturaleza  CREDITO

#     driver.find_element(By.ID, "editingnumCredit_siigoInputDecimal").clear()

#     time.sleep(2)

#     driver.find_element(By.ID, "editingnumCredit_siigoInputDecimal").send_keys("111256")

#     time.sleep(2)

#     driver.find_element(By.ID, "addIcon").click()

#     time.sleep(2)

#     # GUARDAR comprobante y crer nuevo

#     driver.find_element(By.XPATH, "//div[contains(text(),'Guardar y nuevo')]") #AQUI DEBE IR UN .CLICK()

#     print("se encontro el BOTON GUARDAR Y NUEVO")

#     input("Presiona ENTER para cerrar...")

    



# contabilizacion_ingresos()


