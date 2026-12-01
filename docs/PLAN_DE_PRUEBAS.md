# Plan de pruebas

| Historia | Camino feliz | Negativa | Límite |
|---|---|---|---|
| HU-01 Login | Credenciales correctas | Contraseña incorrecta | Entradas largas |
| HU-02 Crear | Registro válido | Correo inválido | Nombre cercano al máximo y edad 100 |
| HU-03 Leer | Consultar registro existente | Búsqueda sin coincidencias | Búsqueda con texto largo y edad mínima registrada |
| HU-04 Actualizar | Modificar datos válidos | Correo inválido | Edad mínima permitida: 16 |
| HU-05 Eliminar | Confirmar eliminación | Listado sin registros | Eliminar registro con edad mínima |

Las pruebas implementadas generan una captura PNG por cada escenario ejecutado. El reporte HTML se genera con pytest-html.
