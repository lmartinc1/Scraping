import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. Configuración de la URL y la identidad del navegador (User-Agent)
url = "https://m.cuponclub.net/guatemala-city"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

print("Paso 1: Enviando petición a Cupón Club Guatemala...")

try:
    response = requests.get(url, headers=headers, timeout=10)
    
    if response.status_code == 200:
        print("Paso 2: ¡Conexión exitosa! Extrayendo datos de los cupones...")
        soup = BeautifulSoup(response.text, 'html.parser')
        
        lista_ofertas = []
        
        # BUSQUEDA REAL: Buscamos todas las tarjetas con la clase 'deal'
        cupones = soup.find_all('div', class_='deal')
        
        for cupon in cupones:
            try:
                # Extraemos el texto de la descripción y del precio
                # Usamos .strip() para borrar espacios en blanco innecesarios o saltos de línea
                descripcion = cupon.find('div', class_='dealtext').text.strip()
                precio_info = cupon.find('div', class_='priceanddealtimer').text.strip()
                
                lista_ofertas.append({
                    "Descripción de la Oferta": descripcion,
                    "Precio y Tiempo": precio_info
                })
            except AttributeError:
                # Si algún elemento del diseño cambia o falta en un cupón, lo salta para no romper el ciclo
                continue
        
        # Paso 3: Guardar la información
        if lista_ofertas:
            df = pd.DataFrame(lista_ofertas)
            # Guardamos en CSV. Usamos utf-8-sig para que Excel reconozca bien las tildes y la 'ñ'
            df.to_csv("cupones_guatemala_reales.csv", index=False, encoding='utf-8-sig')
            print(f"\n¡Proceso Completado con éxito!")
            print(f"Se encontraron {len(lista_ofertas)} cupones activos.")
            print("Los datos se guardaron en el archivo: 'cupones_guatemala_reales.csv'")
        else:
            print("\nError: No se pudieron extraer datos. Revisa si la estructura cambió.")
            
    else:
        print(f"Error de servidor. Código de estado HTTP: {response.status_code}")

except Exception as e:
    print(f"Ocurrió un error inesperado: {e}")