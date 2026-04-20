from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generar_respuesta(prompt: str):
    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",  # rápido y económico
            messages=[
                {"role": "system", "content": "Eres un asistente experto en aranceles y comercio exterior."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"