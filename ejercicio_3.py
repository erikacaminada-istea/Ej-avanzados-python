# 📚 Ejercicio Avanzado 3: "Extractor de Titulares (Web Scraping)"
#
# 🎯 Objetivo:
# Crear un pequeño proyecto que descargue una página web y extraiga
# información de ella (titulares, enlaces), aplicando entorno virtual,
# librerías de terceros, manejo de errores y buenas prácticas.
#
# 📄 Enunciado:
# Desarrollá un programa de consola que:
#   1. Le pida al usuario la URL de un sitio de noticias (o use una por defecto).
#   2. Descargue el contenido HTML de esa página.
#   3. Extraiga los titulares (por ejemplo, las etiquetas <h2> o <h3>).
#   4. Muestre numerados los primeros 10 titulares encontrados.
#   5. (Opcional) Guarde los titulares en un archivo de texto.
#
# 🧩 Librerías de terceros a usar (mínimo 2, instalar con pip):
#   - requests        → para descargar el HTML de la página.
#   - beautifulsoup4  → para analizar el HTML y extraer los titulares.
#
# 🛠️ Pasos obligatorios del proyecto:
#   1. Crear una carpeta para el proyecto (ej: "extractor_titulares/").
#   2. Crear el entorno virtual:        python -m venv .venv
#   3. Activarlo:
#         Linux/Mac:   source .venv/bin/activate
#         Windows:     .venv\Scripts\activate
#   4. Instalar las librerías:          pip install requests beautifulsoup4
#   5. Congelar las dependencias:       pip freeze > requirements.txt
#   6. Escribir un README.md que explique qué hace el proyecto, cómo crear
#      el entorno virtual, cómo instalar las dependencias y cómo ejecutarlo.
#
# ✅ Requerimientos técnicos:
#   - Manejar TODOS los errores posibles con try / except
#     (URL inválida, sin conexión, página sin titulares, timeout, etc.).
#   - Cada función debe tener su docstring explicando qué hace.
#   - Usar anotación de tipos en parámetros y valores de retorno.
#   - Respetar PEP8 (nombres, espacios, longitud de línea, sangría).
#   - Entregar la carpeta del proyecto con: el .py, requirements.txt y README.md.
