# 📚 Ejercicio Avanzado 4: "Reporte de Notas en Excel"
#
# 🎯 Objetivo:
# Construir un pequeño proyecto que cargue datos, los organice en una tabla y
# genere un archivo Excel, aplicando entorno virtual, librerías de terceros,
# manejo de errores y buenas prácticas de código.
#
# 📄 Enunciado:
# Desarrollá un programa de consola que:
#   1. Le pida al usuario los nombres de varios alumnos y sus notas
#      (puede ser un alumno por vez hasta que el usuario escriba "fin").
#   2. Guarde esos datos en una estructura de tabla.
#   3. Calcule el promedio de cada alumno y su condición (Aprobado/Desaprobado).
#   4. Exporte la tabla a un archivo Excel (ej: "reporte_notas.xlsx").
#   5. Muestre por consola un resumen de lo generado.
#
# 🧩 Librerías de terceros a usar (mínimo 2, instalar con pip):
#   - pandas    → para organizar los datos en una tabla (DataFrame).
#   - openpyxl  → para que pandas pueda escribir el archivo .xlsx.
#
# 🛠️ Pasos obligatorios del proyecto:
#   1. Crear una carpeta para el proyecto (ej: "reporte_notas/").
#   2. Crear el entorno virtual:        python -m venv .venv
#   3. Activarlo:
#         Linux/Mac:   source .venv/bin/activate
#         Windows:     .venv\Scripts\activate
#   4. Instalar las librerías:          pip install pandas openpyxl
#   5. Congelar las dependencias:       pip freeze > requirements.txt
#   6. Escribir un README.md que explique qué hace el proyecto, cómo crear
#      el entorno virtual, cómo instalar las dependencias y cómo ejecutarlo.
#
# ✅ Requerimientos técnicos:
#   - Manejar TODOS los errores posibles con try / except
#     (nota no numérica, lista vacía, error al guardar el archivo, etc.).
#   - Cada función debe tener su docstring explicando qué hace.
#   - Usar anotación de tipos en parámetros y valores de retorno.
#   - Respetar PEP8 (nombres, espacios, longitud de línea, sangría).
#   - Entregar la carpeta del proyecto con: el .py, requirements.txt y README.md.
