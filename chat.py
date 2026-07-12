from flask import Flask, request, jsonify
from flask_cors import CORS  # <-- Importa CORS

app = Flask(__name__)
CORS(app)  # <-- Habilita CORS para todas las rutas
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# Dirección de tu API de PLN
PLN_API = "http://127.0.0.1:5000"


@app.route("/")
def home():
    return {
        "status": "Servidor del Chat funcionando correctamente"
    }


@app.route("/chat", methods=["POST"])
def chat():

    datos = request.get_json()

    mensaje = datos.get("mensaje", "").strip()

    if mensaje == "":
        return jsonify({
            "respuesta": "No recibí ningún mensaje."
        })

    mensaje_lower = mensaje.lower()

    # ==========================================
    # SALUDOS
    # ==========================================
    if ("hola" in mensaje_lower or
        "buenas" in mensaje_lower or
        "qué tal" in mensaje_lower or
        "que tal" in mensaje_lower or
        "buen día" in mensaje_lower or
        "buenos días" in mensaje_lower or
        "buenas tardes" in mensaje_lower or
        "buenas noches" in mensaje_lower):

        return jsonify({
            "respuesta":
            "¡Hola! Soy tu asistente virtual de Procesamiento de Lenguaje Natural. ¿En qué puedo ayudarte?"
        })


    # ==========================================
    # DESPEDIDAS
    # ==========================================
    if ("adiós" in mensaje_lower or
        "adios" in mensaje_lower or
        "hasta luego" in mensaje_lower or
        "bye" in mensaje_lower or
        "chao" in mensaje_lower):

        return jsonify({
            "respuesta":
            "¡Hasta luego! Fue un gusto ayudarte."
        })


    # ==========================================
    # AYUDA
    # ==========================================
    if ("ayuda" in mensaje_lower or
        "qué puedes hacer" in mensaje_lower or
        "que puedes hacer" in mensaje_lower):

        return jsonify({
            "respuesta":
            """Puedo ayudarte con:

• Tokenizar texto
• Normalizar texto
• Lematizar texto
• Aplicar Stemming

Solo escribe por ejemplo:

Tokeniza como estas hoy?

Normaliza La EPN usa una API

Lematiza Los estudiantes estaban corriendo

Stemming Corriendo rápidamente"""
        })


    # ==========================================
    # TOKENIZAR
    # ==========================================
    if "tokeniza" in mensaje_lower or "tokenizar" in mensaje_lower:

        texto = mensaje

        texto = texto.replace("Tokeniza", "")
        texto = texto.replace("tokeniza", "")
        texto = texto.replace("Tokenizar", "")
        texto = texto.replace("tokenizar", "")

        texto = texto.strip()

        respuesta = requests.post(
            f"{PLN_API}/tokenizar",
            json={
                "texto": texto
            }
        )

        return jsonify(respuesta.json())


    # ==========================================
    # NORMALIZAR
    # ==========================================
    if "normaliza" in mensaje_lower or "normalizar" in mensaje_lower:

        texto = mensaje

        texto = texto.replace("Normaliza", "")
        texto = texto.replace("normaliza", "")
        texto = texto.replace("Normalizar", "")
        texto = texto.replace("normalizar", "")

        texto = texto.strip()

        respuesta = requests.post(
            f"{PLN_API}/normalizar",
            json={
                "texto": texto
            }
        )

        return jsonify(respuesta.json())


    # ==========================================
    # LEMATIZAR
    # ==========================================
    if "lematiza" in mensaje_lower or "lematizar" in mensaje_lower:

        texto = mensaje

        texto = texto.replace("Lematiza", "")
        texto = texto.replace("lematiza", "")
        texto = texto.replace("Lematizar", "")
        texto = texto.replace("lematizar", "")

        texto = texto.strip()

        respuesta = requests.post(
            f"{PLN_API}/lematizar",
            json={
                "texto": texto
            }
        )

        return jsonify(respuesta.json())


    # ==========================================
    # STEMMING
    # ==========================================
    if "stemming" in mensaje_lower:

        texto = mensaje

        texto = texto.replace("Stemming", "")
        texto = texto.replace("stemming", "")

        texto = texto.strip()

        respuesta = requests.post(
            f"{PLN_API}/stemming",
            json={
                "texto": texto
            }
        )

        return jsonify(respuesta.json())


    # ==========================================
    # SI NO ENTIENDE
    # ==========================================
    return jsonify({
        "respuesta":
        "Lo siento, todavía no entiendo esa solicitud. Escribe 'ayuda' para conocer lo que puedo hacer."
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)