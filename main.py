from lector_excel import leer_excel
from crear_tercero import generar_asiento
from automatizador_web import iniciar_driver, registrar_asiento

def main():
    # 1. Leer datos
    df = leer_excel("facturas.xlsx")

    # 2. Abrir navegador
    driver = iniciar_driver()

    # 3. Recorrer datos
    for _, fila in df.iterrows():
        asiento = generar_asiento(fila)
        registrar_asiento(driver, asiento)

if __name__ == "__main__":
    main()