# PDF Q&A API

API RESTful que permite enviar um PDF e fazer perguntas sobre o conteúdo
usando IA. Construída com FastAPI, SQLAlchemy e integração com LLM via Groq.

## Tecnologias

- **FastAPI** — framework web para construção da API
- **SQLAlchemy + SQLite** — ORM e banco de dados para histórico de perguntas
- **Groq API (Llama 3.1)** — modelo de linguagem para responder perguntas
- **pypdf** — extração de texto de arquivos PDF
- **Python 3.12**

## Endpoints

| Método | URL | Descrição |
|--------|-----|-----------|
| `GET` | `/` | Health check |
| `POST` | `/ask` | Envia um PDF e faz uma pergunta |
| `GET` | `/history` | Retorna histórico de perguntas e respostas |

## Como rodar localmente

**1. Clone o repositório**
```bash
git clone https://github.com/victorgmsds/pdf-qa-api.git
cd pdf-qa-api
```

**2. Crie o ambiente virtual e instale as dependências**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

**3. Configure as variáveis de ambiente**
```bash
cp .env.example .env
```
Edite o `.env` com sua chave da Groq API (obtenha em console.groq.com).

**4. Suba a aplicação**
```bash
uvicorn app.main:app --reload
```

Acesse a documentação interativa em **http://localhost:8000/docs**

## Exemplo de uso

**Requisição:**
```bash
curl -X POST "http://localhost:8000/ask?question=Qual%20o%20tema%20principal%3F" \
  -F "file=@documento.pdf"
```

**Resposta:**
```json
{
  "filename": "documento.pdf",
  "question": "Qual o tema principal?",
  "answer": "O documento trata de..."
}
```

## Estrutura do projeto

```
pdf-qa-api/
├── app/
│   ├── main.py        # Rotas FastAPI
│   ├── database.py    # Modelos e conexão com banco
│   └── groq.py      # Integração com LLM
├── requirements.txt
├── .env.example
└── README.md
```