import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# 1. Load your API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY is missing in your .env file")

client = genai.Client(api_key=api_key)
app = FastAPI(title="SQL Intent Extractor API")


# 2. Define the strict JSON output schema using Pydantic
class SQLIntent(BaseModel):
    table_needed: str = Field(description="Primary database table to query")
    metrics: list[str] = Field(description="Columns or aggregations like SUM(revenue)")
    filters: list[str] = Field(default_factory=list, description="WHERE clause conditions")
    time_range: str | None = Field(default=None, description="Date filter if mentioned")


# 3. Define the request body schema
class QuestionRequest(BaseModel):
    question: str


# 4. Create the POST endpoint
@app.post("/extract-sql-intent", response_model=SQLIntent)
async def extract_sql_intent(payload: QuestionRequest):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=(
                "Extract the structured SQL intent from this natural language question: "
                f"{payload.question}"
            ),
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=SQLIntent,
                temperature=0.0,
            ),
        )
        return SQLIntent.model_validate_json(response.text)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))