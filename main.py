from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

# Some simple knowledge (Indian IT laws)
knowledge = {
    "dpdp": "Digital Personal Data Protection Act, 2023 – requires consent for processing, rights like access, correction, deletion.",
    "it_act": "Information Technology Act, 2000 – covers cybercrimes, electronic records, security practices.",
    "spdi": "SPDI Rules, 2011 – requires reasonable security practices for sensitive personal data.",
    "rbi": "RBI data localization – payment data must be stored in India.",
    "certin": "CERT-In – certain cyber incidents must be reported within 6 hours."
}

class Query(BaseModel):
    question: str

@app.post("/ask")
async def ask_bot(query: Query):
    context = "\n".join([f"{k}: {v}" for k,v in knowledge.items()])
    prompt = f"""You are a chatbot that explains Indian Data Privacy and IT laws simply. 
    Use only the context below to answer. End with 'This is not legal advice.'

    CONTEXT:
    {context}

    QUESTION: {query.question}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200
    )

    answer = response.choices[0].message.content
    return {"answer": answer}