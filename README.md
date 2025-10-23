# Sistema de Gestión y Prestamo de Equipos del Laboratorio de Electromecanica UAGRM

## Descripcion

- Este sistema de gestión de prestamos de equipo para la Universidad Autonóma Gabriel René Moreno permite registrar el prestamo de equipos, tener un control de los equipos prestados, ademas tener un registro de todos los prestamos.
- Fue diseñado para los auxiliares de laboratorio para que estos tengan una forma mas sencilla, moderna y rapida de controlar los prestamos de los equipos del laboratorio.
- Este sistema fue desarrollado a partir de un código base previo del sistema de gestión de laboratorio.
Se realizaron modificaciones y actualizaciones para integrar el framework Vue 3, PrimeVue y una nueva estructura de backend.

## Tecnologias usadas:

### Backend

- *Flask* (Creacion de APIs).
- *Pandas* (Gestion base de datos).
- *OpenPyXL* (Escritura de datos en Excel).
- *Pyinstaller* (Conversion a script ejecutable).

### Frontend

- *Vite* (Herramienta de empaquetado para proyectos frontend).
- *Vue3* (Framework de JS).
- *Primevue v3* (Biblioteca de componentes para Vue).
- *Pinia* (gestion de variables).

## Requisitos del sistema

- Windows 10 o superior.
- Navegador moderno.
- Python 3.10+ (Solo para desarrolladores).
- Node.js 18+ (Solo para desarrolladores).

## Ejecución del sistema

### desde Ejecutable

- Abrir la carpeta "FormularioLab".
- Ejecutar el archivo InventarioFacil.exe
- Esperar a se ejecute el programa e inicie el navegador.

### Manual (Modo Desarrollador)
Con el codigo completo y con una consola abierta en el directorio del codigo:
- *Backend:*
    ```
    cd backend
    venv/scripts/activate
    python app.py´
    ```
- *Frontend:*
    ```
    cd frontend
    npm run dev    
    ```
## Estructura del proyecto
```
form_lab_electro-test1/
│
├── backend/
│   ├── app.py
│   ├── main.py
│   ├── start_app.py
│   ├── data/
│   │   └── Solicitudes X-202X.xlsx
│   └── ...
│
├── frontend/
│   ├── src/
│   │   ├── views/
|   |   |   ├── Home.vue
|   |   |   ├── Blog.vue
│   │   │   ├── Solicitud.vue
│   │   │   ├── Control.vue
│   │   └── stores/
│   │   |   └── loanStore.js
|   |   └── services/
|   |   |   └── api.js
|   |   └── App.vue
|   |   └── index.html
|   |   └── main.js
|   |   └── styles.css
│   └── ...
│
├── build/
└── README.md
```
## Funciones Principales

- *Solicitudes de préstamos de equipos:* Registro y solicitud de datos del alumno, fecha, hora y detalles del equipo para el préstamo.
- *Recepción de equipos:* Marcado de hora a la cual se devolvio el equipo.
- *Historial:* Visualización de datos organizados en documentos Excel.

## Créditos

- *Desarrollador:* William Andres Menacho Herbas
- *Carrera:* Ingeniería Electrónica
- *Universidad:* Universidad Autonoma Gabriel Rene Moreno
- *Instituto de Investigación y Desarrollo en electrónica aplicada (IIDEA)*
- *Año:* 2025

## Soporte

- Para reportar errores o solicitar mejoras contactar a:
- *Correo:* williammenacho2000@gmail.com
- *Correo:*  laboratorioiidea@gmail.com

