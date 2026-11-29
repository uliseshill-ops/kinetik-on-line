import os
from groq import Groq
from dotenv import load_dotenv

# Cargamos el .env si estamos en local; en la nube (Render) leerá las variables de entorno del sistema
load_dotenv()


def generar_storytelling_mexicano(nombre_producto, descripcion_corta):
    # Inicializamos el cliente oficial de Groq leyendo la llave directamente del entorno del servidor
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("Alerta: GROQ_API_KEY no detectada en el servidor.")
        return (
            "[ESPAÑOL]\nPrenda exclusiva Hecho en México. (Error: Falta configurar GROQ_API_KEY en la nube)\n\n"
            "[ENGLISH]\nExclusive product Made in Mexico."
        )

    client = Groq(api_key=api_key)

    prompt = f"""
    Eres un redactor experto en marketing de ropa deportiva moderna de la marca KINETIK (Hecho en México).
    Debes construir la historia resaltando específicamente estos 3 elementos:
    1. Nombre / detalle del producto: {nombre_producto}
    2. Descripción corta / característica clave: {descripcion_corta}
    

    ESTRUCTURA REQUERIDA:
    [ESPAÑOL]
    Escribe 1 párrafo claro, dinámico y persuasivo que integre y enfatice de forma natural:
    - El nombre o identificación del producto ({nombre_producto}),
    - Lo que aporta la descripción corta ({descripcion_corta}),
   
    [ENGLISH]
    Escribe 1 párrafo en inglés natural y profesional para marketing deportivo que enfatice exactamente esos mismos 2 puntos ({nombre_producto}, {descripcion_corta}) con el mismo enfoque de KINETIK.

    REGLAS OBLIGATORIAS:
    - Máximo 2 párrafos en total (uno en [ESPAÑOL] y uno en [ENGLISH]).
    - Enfatiza claramente los 3 argumentos recibidos: nombre del producto, descripción corta.
    - KINETIK CONFECCIONA prendas deportivas de calidad; NUNCA digas que KINETIK "teje" ni que hace "artesanías" o cosas "tradicionales" / folclóricas.
    - PROHIBIDO usar las palabras: "tejido", "tejidos", "fibra", "fibras", "teje", "tejida", "telar", "artesanía", "artesanías", "tradición", "tradicional", "herencia".
    - Usa términos como "confección", "prenda", "manufactura", "comodidad", "suavidad".
    - No incluyas encabezados extra ni explicaciones fuera de [ESPAÑOL] y [ENGLISH].
    """

    try:
        # Petición directa a la API de Groq en la nube con el modelo qwen/qwen3.8-27b
        completion = client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=[
                {
                    "role": "system",
                    "content": (
                                "Eres un redactor experto en marketing de ropa deportiva moderna de la marca KINETIK (Hecho en México)."
                                "Debes construir la historia resaltando específicamente estos 3 elementos:"
                                "1. Nombre / detalle del producto: {nombre_producto}"
                                "2. Descripción corta / característica clave: {descripcion_corta}"
                                "ESTRUCTURA REQUERIDA:"
                                "[ESPAÑOL]""
                                "Escribe 1 párrafo claro, dinámico y persuasivo que integre y enfatice de forma natural:"
                                   "- El nombre o identificación del producto ({nombre_producto}),"
                                   "- Lo que aporta la descripción corta ({descripcion_corta}),"
                                "[ENGLISH]"
                                "Escribe 1 párrafo en inglés natural y profesional para marketing deportivo que enfatice exactamente esos mismos 2 puntos ({nombre_producto}, {descripcion_corta}) con el mismo enfoque de KINETIK."
                                "REGLAS OBLIGATORIAS:"
                                "- Máximo 2 párrafos en total (uno en [ESPAÑOL] y uno en [ENGLISH])."
                                "- Enfatiza claramente los 3 argumentos recibidos: nombre del producto, descripción corta."
                                "- KINETIK CONFECCIONA prendas deportivas de calidad; NUNCA digas que KINETIK "teje" ni que hace "artesanías" o cosas "tradicionales" / folclóricas."
                                "- PROHIBIDO usar las palabras: "tejido", "tejidos", "fibra", "fibras", "teje", "tejida", "telar", "artesanía", "artesanías", "tradición", "tradicional", "herencia"."
                                "- Usa términos como "confección", "prenda", "manufactura", "comodidad", "suavidad"."
                                "- No incluyas encabezados extra ni explicaciones fuera de [ESPAÑOL] y [ENGLISH]."
                    ),
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            temperature=0.65,
            max_tokens=800,
        )

        respuesta_texto = completion.choices[0].message.content
        if respuesta_texto and respuesta_texto.strip():
            return respuesta_texto.strip()
        return (
            f"[ESPAÑOL]\n{nombre_producto} ({descripcion_corta}), confeccionado por KINETIK "
            "Hecho en México para ofrecer comodidad y calidad en las prendas para ejercitarse.\n\n"
            f"[ENGLISH]\n{nombre_producto} ({descripcion_corta}), crafted  by KINETIK "
            "Made in Mexico for comfort and freedom of movement during workouts."
        )

    except Exception as e:
        print(f"Error conectando con la API de Groq en la nube: {e}")
        return (
            "[ESPAÑOL]\nPrenda deportiva Hecho en México.\n\n"
            f"[ENGLISH]\nAthletic apparel Made in Mexico. (Error API Groq: {e})"
        )