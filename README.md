# PLN Project

Este proyecto usa Flask como backend y una interfaz web simple en HTML/CSS/JS.

## Requisitos
- Python 3.9 o superior
- VS Code
- Extensión Live Server (recomendada)

## 1. Crear y activar un entorno virtual (OPCIONAL - USA SOLO SI TIENES OTROS PROYECTOS QUE PUEDAN INTERFERIR)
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

## 3. Ejecutar el backend de PLN y CHAT
EN UNA TERMINAL
Desde la carpeta del proyecto:

```powershell
python app.py
```

El servidor quedará disponible en:

```text
http://127.0.0.1:5000
```

EN OTRA TERMINAL
Desde la carpeta del proyecto:

```powershell
python chat.py
```

El servidor quedará disponible en:

```text
http://127.0.0.1:5001
```
## 4. Ejecutar la interfaz web
Abre el archivo [template/index.html](template/index.html) con Live Server en VS Code:

1. Abre [template/index.html](template/index.html)
2. Haz clic derecho
3. Selecciona "Open with Live Server"

La interfaz se abrirá en un puerto para PLN y otra para el chat:

PLN

```text
http://127.0.0.1:5500/pln/template/index.html
```

CHAT

```text
http://127.0.0.1:5500/pln/template/chat.html
```

## Librerías utilizadas
- Flask
- Flask-CORS
- spaCy
- NLTK

## Estructura del proyecto
- [app.py](app.py): backend Flask de PLN
- [chat.py](chat.py): backend Flask del ChatBot
- [template/index.html](template/index.html): interfaz web de PLN
- [template/chat.html](template/chat.html): interfaz web de ChatBot
- [static/index.css](static/index.css): estilos PLN
- [static/chat.css](static/chat.css): estilos chatBot
- [static/index.js](static/index.js): lógica del frontend para PLN
- [static/chat.js](static/chat.js): lógica del frontend para ChatBot
