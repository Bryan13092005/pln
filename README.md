# PLN Project

Este proyecto usa Flask como backend y una interfaz web simple en HTML/CSS/JS.

## Requisitos
- Python 3.9 o superior
- VS Code
- Extensión Live Server (recomendada)

## 1. Crear y activar un entorno virtual
En Windows, desde la carpeta del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

## 2. Instalar dependencias
Ejecuta:

```powershell
pip install flask flask-cors spacy nltk
python -m spacy download es_core_news_sm
```

## 3. Ejecutar el backend
Desde la carpeta del proyecto:

```powershell
python app.py
```

El servidor quedará disponible en:

```text
http://127.0.0.1:5000
```

## 4. Ejecutar la interfaz web
Abre el archivo [template/index.html](template/index.html) con Live Server en VS Code:

1. Abre [template/index.html](template/index.html)
2. Haz clic derecho
3. Selecciona "Open with Live Server"

La interfaz se abrirá en un puerto como:

```text
http://127.0.0.1:5500/template/index.html
```

## Librerías utilizadas
- Flask
- Flask-CORS
- spaCy
- NLTK

## Estructura del proyecto
- [app.py](app.py): backend Flask
- [template/index.html](template/index.html): interfaz web
- [static/index.css](static/index.css): estilos
- [static/index.js](static/index.js): lógica del frontend
