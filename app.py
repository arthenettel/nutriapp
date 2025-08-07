# app.py

import os
import streamlit as st
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv

# --- CONFIGURACIÓN ---
# Cargar las variables de entorno (la API Key de Google) desde el archivo .env
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Configurar el SDK de Google Gemini
try:
    genai.configure(api_key=api_key)
except AttributeError as e:
    st.error("La clave de API de Google no se ha configurado correctamente. Por favor, verifica tu archivo .env.")
    st.stop() # Detiene la ejecución si la clave no está presente

# --- MODELO DE IA Y LÓGICA DE BACKEND ---

def get_gemini_response(input_prompt, image):
    """
    Función para obtener una respuesta del modelo Gemini Pro Vision.
    Toma un prompt de texto y una imagen como entrada.
    """
    # LÍNEA NUEVA Y CORRECTA
    model = genai.GenerativeModel('gemini-1.5-flash-latest')
    try:
        response = model.generate_content([input_prompt, image])
        return response.text
    except Exception as e:
        # Manejo de errores específicos de la API si es necesario
        st.error(f"Ocurrió un error al contactar la API de Gemini: {e}")
        return None

# --- INTERFAZ DE USUARIO (FRONTEND) CON STREAMLIT ---

# Configuración de la página de Streamlit
st.set_page_config(
    page_title="FoodScan Gemini",
    page_icon="🍎",
    layout="centered"
)

# Título y encabezado de la aplicación
st.title("🍎 Food Scanner con IA de Google Gemini")
st.markdown("Sube una imagen de tu comida y la IA te dará un análisis nutricional detallado basado en el Plato del Bien Comer de la Norma Oficial Mexicana.")

# Prompt del sistema (se puede modificar si se desea)
# Este es el prompt que guía a la IA para que dé la respuesta deseada.
input_prompt = """
Eres un nutricionista experto que analiza imágenes de alimentos. Basándote en la imagen proporcionada,
identifica cada alimento presente y proporciona la siguiente información en formato Markdown:

**Informe de Alimentos:**

1.  **[Nombre del Alimento 1]:**
    * **Tipo de alimento:** (Proteína, Cereal, Vegetal, Fruta, Leguminosa, Grasa, etc.).
    * **Información nutricional estimada (por 100g):** Calorías, Proteínas, Grasas, Carbohidratos.
    * **Recomendación del Plato del Bien Comer (NOM-043-SSA2-2012):** Describe si el alimento es adecuado, si se debe consumir con moderación o si se debe evitar, y por qué, según las guías mexicanas.

2.  **[Nombre del Alimento 2]:**
    * ... (Repetir para cada alimento identificado).

**Resumen General y Recomendaciones:**
Ofrece un párrafo final con una recomendación general sobre qué tan balanceado es el platillo y cómo podría mejorarse según el Plato del Bien Comer.
"""

st.info(f"**Prompt utilizado para el análisis:** '{input_prompt}'")

# Widget para subir archivos de imagen
uploaded_file = st.file_uploader(
    "Selecciona una imagen de alimentos...",
    type=["jpg", "jpeg", "png"]
)

image = ""
if uploaded_file is not None:
    # Mostrar la imagen subida
    image = Image.open(uploaded_file)
    st.image(image, caption="Imagen cargada.", use_column_width=True)

# Botón para iniciar el análisis
submit_button = st.button("Analizar alimentos de la imagen")

# --- LÓGICA DE EJECUCIÓN ---
if submit_button:
    if uploaded_file is not None:
        with st.spinner("Analizando la imagen... 🤖"):
            # Llamar a la función de backend para obtener la respuesta
            response_text = get_gemini_response(input_prompt, image)

            # Mostrar el resultado
            if response_text:
                st.subheader("Reporte del Análisis:")
                st.markdown(response_text)
    else:
        st.warning("Por favor, sube una imagen antes de analizar.")