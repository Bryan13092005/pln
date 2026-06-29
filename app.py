from flask import Flask, request, jsonify
from flask_cors import CORS  # <-- Importa CORS
import re
import spacy
from nltk.stem import SnowballStemmer
app = Flask(__name__)
CORS(app)  # <-- Habilita CORS para todas las rutas

@app.route('/')
def home():
    return {"status": "Servidor Flask corriendo correctamente"}

@app.route('/tokenizar', methods=['POST'])
def tokenizar():
    # Forma correcta de obtener el JSON en Flask
    datos = request.get_json()
    texto = datos.get('texto', '')
    
    # IMPORTANTE: Si 'texto' es un string, el bucle "for palabra in texto" 
    # va a iterar letra por letra, no palabra por palabra. 
    # Usamos .split() para separar por espacios.
    palabras = texto.split() 
    
    contador = len(palabras)
    
    respuesta = {
        "listadoPalabras": palabras,
        "contador": contador
    }
    return jsonify(respuesta)

@app.route('/normalizar', methods=['POST'])
def normalizar():
    datos = request.get_json()
    texto = datos.get('texto', '')

    SIGLAS_ECUADOR = {
    # --- Universidades y Educación Superior ---
    "UCE": "Universidad Central del Ecuador",
    "EPN": "Escuela Politécnica Nacional",
    "ESPOL": "Escuela Superior Politécnica del Litoral",
    "ESPE": "Universidad de las Fuerzas Armadas",
    "PUCE": "Pontificia Universidad Católica del Ecuador",
    "USFQ": "Universidad San Francisco de Quito",
    "UDLA": "Universidad de las Américas",
    "UEES": "Universidad de Especialidades Espíritu Santo",
    "UTPL": "Universidad Técnica Particular de Loja",
    "UPS": "Universidad Politécnica Salesiana",
    "UIDE": "Universidad Internacional del Ecuador",
    "UDA": "Universidad del Azuay",
    "UNL": "Universidad Nacional de Loja",
    "UTM": "Universidad Técnica de Manabí",
    "UTA": "Universidad Técnica de Ambato",
    "UTN": "Universidad Técnica del Norte",
    "IKIAM": "Universidad Regional Amazónica Ikiam",
    "UNAE": "Universidad Nacional de Educación",
    "FLACSO": "Facultad Latinoamericana de Ciencias Sociales",
    "UASB": "Universidad Andina Simón Bolívar",
    "IAEN": "Instituto de Altos Estudios Nacionales",
    "SENESCYT": "Secretaría de Educación Superior, Ciencia, Tecnología e Innovación",
    "CES": "Consejo de Educación Superior",
    "CACES": "Consejo de Aseguramiento de la Calidad de la Educación Superior",

    # --- Instituciones Públicas y Ministerios ---
    "IESS": "Instituto Ecuatoriano de Seguridad Social",
    "BIESS": "Banco del Instituto Ecuatoriano de Seguridad Social",
    "SRI": "Servicio de Rentas Internas",
    "MSP": "Ministerio de Salud Pública",
    "MIES": "Ministerio de Inclusión Económica y Social",
    "MINEDUC": "Ministerio de Educación",
    "MIDUVI": "Ministerio de Desarrollo Urbano y Vivienda",
    "MTOP": "Ministerio de Transporte y Obras Públicas",
    "MDT": "Ministerio del Trabajo",
    "MAATE": "Ministerio del Ambiente, Agua y Transición Ecológica",
    "MAG": "Ministerio de Agricultura y Ganadería",
    "MPCEIP": "Ministerio de Producción, Comercio Exterior, Inversiones y Pesca",
    "MREMH": "Ministerio de Relaciones Exteriores y Movilidad Humana (Cancillería)",
    "MEF": "Ministerio de Economía y Finanzas",
    "MEM": "Ministerio de Energía y Minas",
    "MINTUR": "Ministerio de Turismo",
    "MINTEL": "Ministerio de Telecomunicaciones y de la Sociedad de la Información",
    "SNAI": "Servicio Nacional de Atención Integral a Personas Adultas Privadas de la Libertad",
    "SNGR": "Secretaría Nacional de Gestión de Riesgos",
    "ERC": "Ecuatoriana de Refinación y Petroquímica (histórico/referencial)",
    
    # --- Funciones del Estado y Control ---
    "CNE": "Consejo Nacional Electoral",
    "TCE": "Tribunal Contencioso Electoral",
    "CPCCS": "Consejo de Participación Ciudadana y Control Social",
    "CJ": "Consejo de la Judicatura",
    "CNJ": "Corte Nacional de Justicia",
    "CC": "Corte Constitucional",
    "AN": "Asamblea Nacional",
    "FGE": "Fiscalía General del Estado",
    "CGE": "Contraloría General del Estado",
    "PGE": "Procuraduría General del Estado",
    "DPE": "Defensoría del Pueblo del Ecuador",
    "DPE_P": "Defensoría Pública del Ecuador",
    
    # --- Banca y Economía ---
    "BCE": "Banco Central del Ecuador",
    "BDE": "Banco de Desarrollo del Ecuador",
    "CFN": "Corporación Financiera Nacional",
    "CONAFIPS": "Corporación Nacional de Finanzas Populares y Solidarias",
    "SEPS": "Superintendencia de Economía Popular y Solidaria",
    "SCVS": "Superintendencia de Compañías, Valores y Seguros",
    "SB": "Superintendencia de Bancos",
    
    # --- Empresas Públicas y Servicios ---
    "CNT": "Corporación Nacional de Telecomunicaciones",
    "CELEC": "Corporación Eléctrica del Ecuador",
    "CNEL": "Corporación Nacional de Electricidad",
    "EP PETROECUADOR": "Empresa Pública de Hidrocarburos del Ecuador",
    "FLOPEC": "Flota Petrolera Ecuatoriana",
    "TAME": "Transportes Aéreos Militares Ecuatorianos (Liquidación)",
    "EMOV": "Empresa Pública de Movilidad (Cuenca)",
    "AMT": "Agencia Metropolitana de Tránsito (Quito)",
    "ATM": "Agencia de Tránsito y Movilidad (Guayaquil)",
    "ANT": "Agencia Nacional de Tránsito",
    "CTE": "Comisión de Tránsito del Ecuador",

    # --- Seguridad y Fuerzas del Orden ---
    "PNP": "Policía Nacional del Ecuador (o simplemente PN)",
    "FAE": "Fuerza Aérea Ecuatoriana",
    "ARE": "Armada de la República del Ecuador",
    "FT": "Fuerza Terrestre (Ejército)",
    "CCFFAA": "Comando Conjunto de las Fuerzas Armadas",
    "ECU911": "Servicio Integrado de Seguridad",
    "DINAPEN": "Dirección Nacional de Policía Especializada para Niños, Niñas y Adolescentes",
    "GIR": "Grupo de Intervención y Rescate",
    "GOE": "Grupo de Operaciones Especiales",
    
    # --- Organizaciones Sociales y Gremios ---
    "CONAIE": "Confederación de Nacionalidades Indígenas del Ecuador",
    "ECUARUNARI": "Confederación de Pueblos de la Nacionalidad Kichwa del Ecuador",
    "CONFENIAE": "Confederación de Nacionalidades Indígenas de la Amazonía Ecuatoriana",
    "FEINE": "Consejo de Pueblos y Organizaciones Indígenas Evangélicos del Ecuador",
    "FUT": "Frente Unitario de Trabajadores",
    "UNE": "Unión Nacional de Educadores",
    "FEUE": "Federación de Estudiantes Universitarios del Ecuador",
    "FESE": "Federación de Estudiantes Secundarios del Ecuador",
    "AME": "Asociación de Municipalidades Ecuatorianas",
    "CONGOPE": "Consorcio de Gobiernos Autónomos Provinciales del Ecuador",
    "CONAGOPARE": "Consejo Nacional de Gobiernos Parroquiales Rurales del Ecuador",
    "SOLCA": "Sociedad de Lucha Contra el Cáncer",
    "JBH": "Junta de Beneficencia de Guayaquil",
    
    # --- Identificación y Registro ---
    "DIGERCIC": "Dirección General de Registro Civil, Identificación y Cedulación",
    "RUC": "Registro Único de Contribuyentes",
    "RISE": "Régimen Impositivo Simplificado Ecuatoriano (Reemplazado por RIMPE)",
    "RIMPE": "Régimen Simplificado para Emprendedores y Negocios Populares",
    "CEDULA": "Cédula de Identidad",
    
    # --- Geografía e Internacionales con presencia local ---
    "GADM": "Gobierno Autónomo Descentralizado Municipal",
    "GADP": "Gobierno Autónomo Descentralizado Provincial",
    "DMQ": "Distrito Metropolitano de Quito",
    "DMG": "Distrito Metropolitano de Guayaquil (Uso coloquial)",
    "CAN": "Comunidad Andina",
    "CAF": "Banco de Desarrollo de América Latina (Antigua Corporación Andina de Fomento)",
    "BID": "Banco Interamericano de Desarrollo",
    #--- Instituciones mundiales y regionales ---
    "ONU": "Organización de las Naciones Unidas",
    "UNESCO": "Organización de las Naciones Unidas para la Educación, la Ciencia y la Cultura",
    "OMS": "Organización Mundial de la Salud",
    "OPS": "Organización Panamericana de la Salud",
    "FMI": "Fondo Monetario Internacional",
    "BM": "Banco Mundial",
    "OEA": "Organización de los Estados Americanos",
    "OIT": "Organización Internacional del Trabajo",
    "UNICEF": "Fondo de las Naciones Unidas para la Infancia",
    "FAO": "Organización de las Naciones Unidas para la Alimentación y la Agricultura",
    "UNHCR": "Alto Comisionado de las Naciones Unidas para los Refugiados",
    "UNDP": "Programa de las Naciones Unidas para el Desarrollo",
    "UNFPA": "Fondo de Población de las Naciones Unidas",

    # --- Otros términos y siglas comunes de tecnologia---
    "API": "Interfaz de Programación de Aplicaciones",
    "HTTP": "Protocolo de Transferencia de Hipertexto",
    "HTTPS": "Protocolo Seguro de Transferencia de Hipertexto",
    "URL": "Localizador Uniforme de Recursos",
    "IP": "Protocolo de Internet",
    "DNS": "Sistema de Nombres de Dominio",
    "JSON": "Notación de Objetos de JavaScript",
    "XML": "Lenguaje de Marcado Extensible",
    "IA": "Inteligencia Artificial",

    }
     # 1. Inicializamos 'resultado' con el texto original
    resultado = texto

    # 2. Reemplazamos las siglas acumulando los cambios en la misma variable
    for sigla, significado in SIGLAS_ECUADOR.items():
        # ¡AQUÍ ESTÁ EL CAMBIO!: Buscamos y reemplazamos sobre 'resultado', no sobre 'texto'
        resultado = re.sub(rf"\b{re.escape(sigla)}\b", significado, resultado, flags=re.IGNORECASE)

    # 3. Convertimos a minúsculas y limpiamos caracteres especiales
    resultado = resultado.lower()
    resultado = re.sub(r"[^a-zA-ZáéíóúÁÉÍÓÚñÑ ]", "", resultado)
    
    # 4. Colapsamos múltiples espacios en uno solo
    resultado = re.sub(r"\s+", " ", resultado).strip()

    respuesta = {
        "texto_normalizado": resultado
    }

    return jsonify(respuesta)



@app.route('/lematizar', methods=['POST'])
def lematizar():

    datos = request.get_json()
    texto = datos.get('texto', '')

    # 2. Cargas el modelo en español
    nlp = spacy.load("es_core_news_sm")

    # 4. Procesas el texto
    doc = nlp(texto)

    # 5. Extraes el lema de cada palabra
    palabras_lematizadas = [token.lemma_ for token in doc]

    # 6. Unes las palabras en una nueva frase
    resultado = " ".join(palabras_lematizadas)

    print(resultado)
    # Salida: hola estar jugar en el parque
    respuesta = {
        "texto_lematizado": resultado
    }
    return jsonify(respuesta)

@app.route('/stemming', methods=['POST'])
def stemming():
    # Forma correcta de obtener el JSON en Flask
    datos = request.get_json()
    frase = datos.get('texto', '')

    # 1. Configuramos las herramientas
    stemmer = SnowballStemmer("spanish")
    nlp = spacy.load("es_core_news_sm")

    # 2. La frase a procesar
    doc = nlp(frase)

    # 3. Guardamos las raíces en un arreglo (lista) ignorando signos de puntuación
    raices = [stemmer.stem(token.text) for token in doc if not token.is_punct]

    # 4. Mostramos el resultado como arreglo
    print("Resultado en arreglo:")
    print(raices)

    # 5. Si lo quieres de vuelta como una oración tipo string
    oracion_raices = " ".join(raices)
    print("\nResultado en oración:")
    print(oracion_raices)

    respuesta = {
        "listadoRaices": raices,
        "mensaje_final": oracion_raices
    }
    return jsonify(respuesta)

if __name__ == '__main__':
    app.run(debug=True)