# start_app.py

import sys
import os
import subprocess
import threading
import time
import webbrowser
import logging
from app import app 

logging.basicConfig(level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S')

HOST = "127.0.0.1"
PORT = 5000
URL = f"http://{HOST}:{PORT}"

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS 
    except Exception:
        base_path = os.path.abspath(".")
    
    return os.path.join(base_path, relative_path)

def start_flask_server():
    """Ejecuta la aplicación Flask."""
    try:
        logging.info(f"Iniciando servidor Flask en {URL}...")
        app.run(debug=False, host=HOST, port=PORT, use_reloader=False)
    except Exception as e:
        logging.error(f"Error al iniciar el servidor Flask: {e}")

def open_browser_after_delay():
    """Espera un momento y abre el navegador automáticamente."""
    time.sleep(3) 
    logging.info(f"Abriendo el navegador en {URL}")
    webbrowser.open(URL)

if __name__ == "__main__":
    logging.info("-------------------------------------------------")
    logging.info("  Sistema de Inventario (Servidor Local) ")
    logging.info("-------------------------------------------------")
    
    try:
        os.makedirs("data", exist_ok=True)
        logging.info("Carpeta 'data/' asegurada.")
    except Exception as e:
        logging.error(f"No se pudo crear la carpeta 'data/': {e}")

    server_thread = threading.Thread(target=start_flask_server)
    server_thread.daemon = True 
    server_thread.start()
    open_browser_after_delay()
    
    logging.info(f"Servidor activo en {URL}. Cierre esta ventana/proceso para apagar.")
    
    try:
        while server_thread.is_alive():
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    except SystemExit:
        pass
    
    logging.info("Servidor apagado. Saliendo de la aplicación.")