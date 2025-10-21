from flask import Flask, request, jsonify, send_from_directory 
from flask_cors import CORS
from main import Inventory_manager 
import logging
import os

app = Flask(__name__, 
            static_folder='dist/assets', 
            static_url_path='/assets',   
            template_folder='dist')      
CORS(app)

logging.basicConfig(level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S')

ussers_file = {
    "Ingenieria electronica": "electronica.xlsx",
    "Ingenieria electrica": "electrica.xlsx"
}
tools_file = "herramientas.xlsx"
loans_file = "solicitudes.xlsx"
manager = Inventory_manager(ussers_file, tools_file, loans_file)

@app.route("/", methods=["GET"])
def serve_index():
    return send_from_directory(app.template_folder, 'index.html')

@app.errorhandler(404)
def not_found(e):
    return send_from_directory(app.template_folder, 'index.html')

#  Registrar préstamo 

@app.route("/registrar_prestamo", methods=["POST"])
def registrar_prestamo():
    data = request.json
    try:
        loan_info = manager.add_loan(data)
        return jsonify(loan_info), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        logging.error("Error inesperado al registrar préstamo.", exc_info=True)
        return jsonify({"error": "Error interno del servidor."}), 500

#  Listar préstamos

@app.route("/prestamos", methods=["GET"])
def obtener_prestamos():
    return obtener_prestamos_activos()

#  Préstamos activos

@app.route("/prestamos/activos", methods=["GET"])
def obtener_prestamos_activos():
    try:
        lista_prestamos = manager.get_active_loans() 
        return jsonify(lista_prestamos), 200
    except Exception as e:
        app.logger.error(f"Error al cargar préstamos activos: {e}")
        return jsonify({"error": "Error interno del servidor"}), 500

# Historial Completo

@app.route("/prestamos/historial", methods=["GET"])
def obtener_historial_completo():
    """ Devuelve TODOS los préstamos activos e históricos de TODOS los archivos semestrales. """
    try:
        lista_historial = manager.get_all_historical_loans()
        return jsonify(lista_historial), 200
    except Exception as e:
        logging.error("Fallo al cargar la lista de préstamos históricos.", exc_info=True)
        return jsonify({"error": "Error interno del servidor al cargar el historial."}), 500

#  Registrar devolución

@app.route("/prestamos/return", methods=["POST"])
def registrar_recepcion():
    data = request.json
    loan_id = data.get("id")
    if not loan_id:
        return jsonify({"error": "ID de préstamo es requerido"}), 400
    try:
        updated_loan = manager.mark_loan_returned(loan_id)
        return jsonify(updated_loan), 200
    except ValueError as e:
        logging.warning(f"Intento de registrar recepción con ID no encontrado: {loan_id}")
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        logging.error(f"Error inesperado al registrar recepción para ID {loan_id}.", exc_info=True)
        return jsonify({"error": "Error interno al registrar la recepción."}), 500

#  Servidor

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)