# StudentTest Manager — Tarea 4, Programación III

Aplicación web CRUD de estudiantes desarrollada con Flask y SQLite, con pruebas automatizadas mediante Selenium WebDriver y Pytest.

## Requisitos
- Python 3.10 o superior
- Google Chrome instalado
- Conexión a Internet durante la instalación de dependencias

## Instalación en Windows
```powershell
py -m venv venv
venv\Scripts\activate
py -m pip install -r requirements.txt
```

## Ejecutar la aplicación
```powershell
py app.py
```
Abrir: http://127.0.0.1:5000

Usuario de demostración:
- Usuario: `admin`
- Contraseña: `Admin123!`

## Ejecutar las pruebas
Abrir otra terminal en la carpeta del proyecto, activar el entorno virtual e instalar dependencias si aún no se hizo:
```powershell
venv\Scripts\activate
pytest --html=reports/reporte.html --self-contained-html
```

Las pruebas levantan una instancia local en el puerto 5001 y usan Chrome en modo headless. Selenium Manager intentará resolver automáticamente el controlador compatible de Chrome. Las capturas se guardan en `reports/capturas/`.

## Historias de usuario
Las cinco historias y sus criterios de aceptación/rechazo están en `docs/HISTORIAS_AZURE_DEVOPS.md`. Deben crearse individualmente en el tablero de Azure DevOps o Jira; el archivo sirve como guía para registrarlas, no sustituye el tablero.

## Entregables pendientes de completar por el estudiante
- Publicar el repositorio en GitHub o Azure DevOps y verificar permisos.
- Crear las 5 historias en Azure DevOps o Jira.
- Ejecutar todas las pruebas en el equipo donde se grabará el video.
- Revisar el reporte HTML y las capturas reales.
- Grabar y publicar el video en YouTube u OneDrive (no Google Drive).
- Pegar los enlaces públicos en el campo “Texto en línea” de la plataforma.

No subir contraseñas reales ni archivos de entorno virtual (`venv/`).
