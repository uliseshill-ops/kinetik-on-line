Python
import os
from groq import Groq
from dotenv import load_dotenv

# Cargamos el .env si estamos en local; en la nube (Render) leerá las variables de entorno del sistema
load_dotenv()


def generar_storytelling_mexicano(nombre_producto, descripcion_corta, estado_origen):
    # Inicializamos el cliente oficial de Groq leyendo la llave directamente del entorno del servidor
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("Alerta: GROQ_API_KEY no detectada en el servidor.")
        return (
            "[ESPAÑOL]\nPrenda exclusiva Hecho en México. (Error: Falta configurar GROQ_API_KEY en la nube)\n\n"
            "[ENGLISH]\nExclusive product Made in Mexico."
        )

    client = Groq(api_key=api_key)

    prompt = (
        f"Eres un redactor experto en marketing de ropa deportiva moderna de la marca KINETIK (Hecho en México).\n"
        f"Debes construir la historia resaltando específicamente estos 3 elementos:\n"
        f"1. Nombre / detalle del producto: {nombre_producto}\n"
        f"2. Descripción corta / característica clave: {descripcion_corta}\n"
        f"3. Estado / lugar de origen y confección: {estado_origen}\n\n"
        f"ESTRUCTURA REQUERIDA:\n"
        f"[ESPAÑOL]\n"
        f"Escribe 1 párrafo claro, dinámico y persuasivo que integre y enfatice de forma natural:\n"
        f"- El nombre o identificación del producto ({nombre_producto}),\n"
        f"- Lo que aporta la descripción corta ({descripcion_corta}),\n"
        f"- El origen y confección en {estado_origen} bajo el sello Hecho en México de KINETIK, "
        f"destacando cómo impulsa a sentirse libre y cómodo al ejercitarse.\n\n"
        f"[ENGLISH]\n"
        f"Escribe 1 párrafo en inglés natural y profesional para marketing deportivo que enfatice "
        f"exactamente esos mismos 3 puntos ({nombre_producto}, {descripcion_corta} y {estado_origen}) "
        f"con el mismo enfoque de KINETIK.\n\n"
        f"REGLAS OBLIGATORIAS:\n"
        f"- Máximo 2 párrafos en total (uno en [ESPAÑOL] y uno en [ENGLISH]).\n"
        f"- Enfatiza claramente los 3 argumentos recibidos: nombre del producto, descripción corta y estado/origen.\n"
        f"- KINETIK CONFECCIONA prendas deportivas de calidad; NUNCA digas que KINETIK \"teje\" ni que hace "
        f"\"artesanías\" o cosas \"tradicionales\" / folclóricas.\n"
        f"- PROHIBIDO usar las palabras: \"tejido\", \"tejidos\", \"fibra\", \"fibras\", \"teje\", \"tejida\", "
        f"\"telar\", \"artesanía\", \"artesanías\", \"tradición\", \"tradicional\", \"herencia\".\n"
        f"- Usa términos como \"confección\", \"prenda\", \"manufactura\", \"comodidad\", "
        f"\"libertad de movimiento\" y \"rendimiento deportivo\".\n"
        f"- No incluyas encabezados extra ni explicaciones fuera de [ESPAÑOL] y [ENGLISH]."
    )

    try:
        completion = client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Eres un redactor de marketing deportivo moderno para KINETIK. "
                        "Construyes reseñas destacando siempre el nombre del producto, su descripción corta "
                        "y su origen en el estado indicado, enfocándote en confección de calidad Hecho en México, "
                        "comodidad y libertad de movimiento al ejercitarse. "
                        "Nunca uses tejido, tejidos, fibra, fibras, teje, artesanía ni tradición."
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
            f"[ESPAÑOL]\n{nombre_producto} ({descripcion_corta}), confeccionado en {estado_origen} por KINETIK "
            "Hecho en México para ofrecer comodidad y libertad de movimiento al ejercitarse.\n\n"
            f"[ENGLISH]\n{nombre_producto} ({descripcion_corta}), crafted in {estado_origen} by KINETIK "
            "Made in Mexico for comfort and freedom of movement during workouts."
        )

    except Exception as e:
        print(f"Error conectando con la API de Groq en la nube: {e}")
        return (
            "[ESPAÑOL]\nPrenda deportiva Hecho en México.\n\n"
            f"[ENGLISH]\nAthletic apparel Made in Mexico. (Error API Groq: {e})"
        )