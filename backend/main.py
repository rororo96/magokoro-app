from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class LogEntry(BaseModel):
    text: str

class Summary(BaseModel):
    summary: str

@app.post('/summary', response_model=Summary)
async def summarize(entry: LogEntry):
    """Summarize the text from a focus session.
    TODO: integrate local Whisper transcription and GPT-4o summarization.
    """
    # Placeholder implementation
    return Summary(summary=f"Summary: {entry.text}")
