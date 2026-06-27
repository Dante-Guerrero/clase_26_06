import os
import ollama

def resumir_texto(ruta_archivo):
    # 1. Validar si el archivo existe
    if not os.path.exists(ruta_archivo):
        return f"Error: El archivo '{ruta_archivo}' no existe. Por favor, créalo primero."

    # 2. Leer el contenido del documento
    with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
        contenido = archivo.read()
    
    print("🤖 Procesando el resumen con Ollama (esto puede tomar unos segundos)...")

    # 3. Configurar el prompt para la IA
    # Usamos un 'system prompt' para darle el rol y un 'user prompt' con el texto
    instruccion = (
        "Eres un asistente experto en traducción. Tu tarea es resumir y traducir a inglés el siguiente texto "
        "en 50 palabras, de forma clara, concisa y en texto corrido."
    )

    try:
        # 4. Llamar al modelo local (puedes cambiar 'llama3' por 'phi3' o el que uses)
        respuesta = ollama.chat(
            model='llama3.2:1b',
            messages=[
                {'role': 'system', 'content': instruccion},
                {'role': 'user', 'content': f"Texto a resumir:\n\n{contenido}"}
            ]
        )
        
        # 5. Devolver el texto de la respuesta
        return respuesta['message']['content']

    except Exception as e:
        return f"Ocurrió un error al conectar con Ollama: {e}"

# --- Bloque Principal de Ejecución ---

# Ejecutar la función
resumen = resumir_texto("texto_original.txt")

print("\n--- RESUMEN OBTENIDO ---")
print(resumen)
print("------------------------")