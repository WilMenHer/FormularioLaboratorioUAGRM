import axios from "axios";

export const api = axios.create({
    baseURL: import.meta.env.VITE_API_URL || "http://127.0.0.1:5000",
    timeout: 10000,
});

export async function buscarUsuario(usser_id, career) {
    try {
        const response = await api.post("/buscar_usuario", {
            usser_id,
            career,
        });
        return response.data;
    } catch (error) {
        throw error.response ? error.response.data.error : "Error de red o conexión";
    }
}

export async function buscarHerramienta(tool_code) {
    try {
        const response = await api.post("/buscar_herramienta", {
            tool_code,
        });
        return response.data;
    } catch (error) {
        throw error.response ? error.response.data.error : "Error de red o conexión";
    }
}

export async function registrarPrestamo(loanData) {
    try {
        const response = await api.post("/registrar_prestamo", loanData);
        return response.data;
    } catch (error) {
        throw error.response ? error.response.data.error : "Error al comunicarse con el servidor";
    }
}
