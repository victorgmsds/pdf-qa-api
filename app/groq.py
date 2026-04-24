import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_groq(context: str, question: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": """Você é um assistente especializado em responder perguntas 
                sobre documentos. Responda apenas com base no conteúdo fornecido. 
                Se a resposta não estiver no documento, diga claramente que 
                a informação não foi encontrada no texto."""
            },
            {
                "role": "user",
                "content": f"Documento:\n\n{context}\n\n---\n\nPergunta: {question}"
            }
        ]
    )
    return response.choices[0].message.content