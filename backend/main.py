from herramienta import Herramienta
from usser import Usser
from prestamo import Prestamo
import pandas as pd
from datetime import datetime
import json
import uuid
import os
from openpyxl import load_workbook, Workbook

class Inventory_manager:
    def __init__(self, ussers_file, tools_file, loans_file):
        self.ussers_file = ussers_file
        self.tools_file = tools_file
    
    # GESTION DE RUTA Y HOJAS

    def _get_loan_paths(self):
        now = datetime.now()
        year = now.year
        month_number = now.month
        semestre = 1 if month_number <= 6 else 2
        filename = f"solicitudes {semestre}-{year}.xlsx" 
        data_dir = "data"
        os.makedirs(data_dir, exist_ok=True)
        current_loan_file = os.path.join(data_dir, filename)
        month_names = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
                       "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
        sheet_name = month_names[month_number - 1]
        
        return current_loan_file, sheet_name

    def _safe_json_load(self, data):
        if not isinstance(data, str) or not data.strip():
            return None if isinstance(data, dict) else []
        try:
            return json.loads(data.replace("'", '"'))
        except:
            if data.startswith("{") and data.endswith("}"):
                try:
                    items = [item.split(":") for item in data[1:-1].split(",")]
                    return {k.strip(): v.strip().strip("'\"") for k,v in items}
                except:
                    return {"name": data}
            return []

    # CARGA DE DATOS

    def load_ussers(self, career):
        try:
            filepath = self.ussers_file.get(career)
            if not filepath:
                return pd.DataFrame(columns=['Código', 'Nombre', 'CI', 'Carrera', 'Celular'])
            return pd.read_excel(filepath)
        except FileNotFoundError:
            return pd.DataFrame(columns=['Código', 'Nombre', 'CI', 'Carrera', 'Celular'])

    def load_tools(self):
        try:
            return pd.read_excel(self.tools_file)
        except FileNotFoundError:
            return pd.DataFrame(columns=['Nombre', 'Código'])

    def load_loans(self):
        loan_filepath, sheet_name = self._get_loan_paths()
        columns = [
            'ID', 'Encargado', 'Alumno', 'Carrera', 'Materia',
            'Registro', 'Carnet', 'Fecha', 'Hora Entrega', 'laboratorio',
            'Hora Recepción', 'Equipos'
        ]
        try:
            df = pd.read_excel(loan_filepath, sheet_name=sheet_name, dtype={'ID': str})
            
            if 'Hora Recepción' in df.columns:
                df['Hora Recepción'] = df['Hora Recepción'].fillna('')
            
            if 'ID' not in df.columns or df.empty:
                return pd.DataFrame(columns=columns)

            return df
        except FileNotFoundError:
            return pd.DataFrame(columns=columns)
        except Exception:
            return pd.DataFrame(columns=columns)

    # REGISTRO DE PRESTAMOS Y BUSQUEDAS

    def add_loan(self, loan_data):
        loan_filepath, sheet_name = self._get_loan_paths()
        
        required_fields = ["encargado", "alumno", "carrera", "materia", "registro", "carnet", "laboratorio", "equipos"]
        for field in required_fields:
            if field not in loan_data:
                raise ValueError(f"Campo faltante: {field}")
                
        columns = [
            'ID', 'Encargado', 'Alumno', 'Carrera', 'Materia',
            'Registro', 'Carnet', 'Fecha', 'Hora Entrega', 'laboratorio',
            'Hora Recepción', 'Equipos'
        ]
        try:
            df_loans = pd.read_excel(loan_filepath, sheet_name=sheet_name, dtype={'ID': str})
            if df_loans.empty or 'ID' not in df_loans.columns:
                 df_loans = pd.DataFrame(columns=columns)
        except Exception:
            df_loans = pd.DataFrame(columns=columns)


        loan_id = str(uuid.uuid4())
        now = datetime.now()
        fecha_entrega = now.strftime("%Y-%m-%d")
        hora_entrega = now.strftime("%H:%M:%S")
        equipos_json = json.dumps(loan_data["equipos"], ensure_ascii=False)
        laboratorio_json = json.dumps(loan_data["laboratorio"], ensure_ascii=False)
        
        new_entry = pd.DataFrame([{
            "ID": loan_id,
            "Encargado": loan_data["encargado"],
            "Alumno": loan_data["alumno"],
            "Carrera": loan_data["carrera"],
            "Materia": loan_data["materia"],
            "Registro": loan_data["registro"],
            "Carnet": loan_data["carnet"],
            "Fecha": fecha_entrega,
            "Hora Entrega": hora_entrega,
            "Hora Recepción": "",
            "laboratorio": laboratorio_json,
            "Equipos": equipos_json
        }])

        df_loans = pd.concat([df_loans, new_entry], ignore_index=True)
        try:
            with pd.ExcelWriter(loan_filepath, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
                df_loans.to_excel(writer, sheet_name=sheet_name, index=False)
        except FileNotFoundError:
            df_loans.to_excel(loan_filepath, sheet_name=sheet_name, index=False)
            
        return new_entry.iloc[0].to_dict()

    # REGISTRAR DEVOLUCION

    def mark_loan_returned(self, loan_id):
        loan_filepath, sheet_name = self._get_loan_paths()
        try:
            df_loans = pd.read_excel(loan_filepath, sheet_name=sheet_name, dtype={'ID': str})
        except Exception:
            raise ValueError(f"No se encontró el archivo de préstamos actual: {loan_filepath} o la hoja: {sheet_name}.")
        if 'ID' in df_loans.columns:
            df_loans['ID'] = df_loans['ID'].astype(str)
        loan_id_str = str(loan_id)
        matching_loan = df_loans[df_loans['ID'] == loan_id_str]
        if matching_loan.empty:
            raise ValueError(f"Préstamo con ID '{loan_id}' no encontrado en la hoja actual ({sheet_name}).")
        index = matching_loan.index[0]
        now_time = datetime.now().strftime("%H:%M:%S")
        df_loans.at[index, 'Hora Recepción'] = now_time
        try:
            with pd.ExcelWriter(loan_filepath, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
                df_loans.to_excel(writer, sheet_name=sheet_name, index=False)
        except Exception:
            raise Exception("Error al guardar la actualización del préstamo en el archivo Excel.")
        updated_data = df_loans.iloc[index].to_dict()
        return {
            "id": updated_data["ID"],
            "encargado": updated_data["Encargado"],
            "alumno": updated_data["Alumno"],
            "carrera": updated_data["Carrera"],
            "materia": updated_data["Materia"],
            "registro": updated_data["Registro"],
            "carnet": updated_data["Carnet"],
            "laboratorio": self._safe_json_load(updated_data.get("laboratorio")),
            "fecha": updated_data["Fecha"],
            "horaEntrega": updated_data["Hora Entrega"],
            "horaRecepcion": updated_data["Hora Recepción"],
            "equipos": self._safe_json_load(updated_data.get("Equipos"))
        }

    # OBTENER PRESTAMOS
    
    def get_all_loans(self):
        return self.get_active_loans() 

    def get_active_loans(self):
        df = self.load_loans()
        if df.empty:
            return []
        df = df[df["Hora Recepción"].isna() | (df["Hora Recepción"] == "")]
        df['laboratorio'] = df['laboratorio'].apply(lambda x: self._safe_json_load(x) or {"name": "N/A"})
        df['Equipos'] = df['Equipos'].apply(lambda x: self._safe_json_load(x) or [])
        df['Fecha'] = df['Fecha'].astype(str)
        loans_list = df.apply(lambda row: {
            "id": row["ID"],
            "encargado": row["Encargado"],
            "alumno": row["Alumno"],
            "carrera": row["Carrera"],
            "materia": row["Materia"],
            "registro": row["Registro"],
            "carnet": row["Carnet"],
            "fecha": row["Fecha"],
            "horaEntrega": row["Hora Entrega"],
            "horaRecepcion": row["Hora Recepción"] if row["Hora Recepción"] else None,
            "laboratorio": row["laboratorio"],
            "equipos": row["Equipos"]
        }, axis=1).tolist()

        return loans_list
    
    # CARGAR HISTORIAL

    def get_all_historical_loans(self):
        """ Carga todos los préstamos de todos los archivos semestrales en la carpeta 'data'. """
        all_loans_df = pd.DataFrame()
        data_dir = "data"
        if not os.path.isdir(data_dir):
            return []
        loan_files = [f for f in os.listdir(data_dir) if f.startswith("solicitudes") and f.endswith(".xlsx")]
        for filename in loan_files:
            filepath = os.path.join(data_dir, filename)
            try:
                xls = pd.ExcelFile(filepath)
                sheet_names = xls.sheet_names
                for sheet_name in sheet_names:
                    df_sheet = pd.read_excel(filepath, sheet_name=sheet_name, dtype={'ID': str})
                    all_loans_df = pd.concat([all_loans_df, df_sheet], ignore_index=True)
            except Exception as e:
                print(f"Advertencia: No se pudo leer el archivo/hoja {filepath}/{sheet_name}. Error: {e}")
                continue
        if all_loans_df.empty:
            return []
        if 'ID' in all_loans_df.columns:
            all_loans_df['ID'] = all_loans_df['ID'].astype(str)
        all_loans_df['Hora Recepción'] = all_loans_df['Hora Recepción'].fillna("")
        all_loans_df['laboratorio'] = all_loans_df['laboratorio'].apply(lambda x: self._safe_json_load(x) or {"name": "N/A"})
        all_loans_df['Equipos'] = all_loans_df['Equipos'].apply(lambda x: self._safe_json_load(x) or [])
        all_loans_df['Fecha'] = all_loans_df['Fecha'].astype(str)
        loans_list = all_loans_df.apply(lambda row: {
            "id": row["ID"],
            "encargado": row["Encargado"],
            "alumno": row["Alumno"],
            "carrera": row["Carrera"],
            "materia": row["Materia"],
            "registro": row["Registro"],
            "carnet": row["Carnet"],
            "fecha": row["Fecha"],
            "horaEntrega": row["Hora Entrega"],
            "horaRecepcion": row["Hora Recepción"] if row["Hora Recepción"] else None,
            "laboratorio": row["laboratorio"],
            "equipos": row["Equipos"]
        }, axis=1).tolist()
        
        return loans_list