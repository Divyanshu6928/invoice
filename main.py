from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = FastAPI()

class Request(BaseModel):
    document_id: str
    text: str
    schema: dict

@app.post("/extract")
def extract(req: Request):

    prompt = f"""
Extract the invoice.

Return ONLY JSON.

JSON Schema:
{json.dumps(req.schema)}

Invoice:

{req.text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt
    )

    result = json.loads(response.text)

    return result