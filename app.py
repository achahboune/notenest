from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Dict
import uuid
import re

app = FastAPI(title="NoteNest API", version="0.1.0")


@app.get("/health")
def health_check() -> Dict[str, str]:
    """Simple health endpoint."""
    return {"status": "ok"}


# ---- Mock utilities ---------------------------------------------------------

def simple_transcribe(audio_placeholder: str) -> str:
    """
    Placeholder for audio transcription.
    In a real implementation this would call a speech‑to‑text engine.
    Here we just return the placeholder string.
    """
    return audio_placeholder


def simple_categorize(text: str) -> List[str]:
    """
    Very naive categorization based on keyword matching.
    """
    categories = {
        "study": ["exam", "lecture", "homework", "study"],
        "work": ["meeting", "project", "deadline", "client"],
        "personal": ["family", "health", "travel", "hobby"]
    }
    found = set()
    lowered = text.lower()
    for cat, keywords in categories.items():
        if any(k in lowered for k in keywords):
            found.add(cat)
    return list(found) or ["uncategorized"]


def simple_summary(text: str, max_sentences: int = 2) -> str:
    """
    Produce a crude summary by taking the first few sentences.
    """
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return " ".join(sentences[:max_sentences])


# ---- Data models ------------------------------------------------------------

class NoteCreate(BaseModel):
    """Payload for creating a new note."""
    audio_text: str = Field(..., description="Transcribed text of the voice note")
    title: str = Field(..., description="Short title for the note")


class NoteResponse(BaseModel):
    """Response model for a created note."""
    id: str
    title: str
    content: str
    categories: List[str]
    summary: str


# ---- In‑memory store ---------------------------------------------------------

notes_db: Dict[str, NoteResponse] = {}


# ---- Demo endpoint -----------------------------------------------------------

@app.post("/notes", response_model=NoteResponse)
def create_note(payload: NoteCreate):
    """
    Accept a transcribed voice note, categorize it, generate a short summary,
    and store it in memory.
    """
    # Simulate transcription step (already provided as text)
    content = simple_transcribe(payload.audio_text)

    if not content:
        raise HTTPException(status_code=400, detail="Empty note content")

    categories = simple_categorize(content)
    summary = simple_summary(content)

    note_id = str(uuid.uuid4())
    note = NoteResponse(
        id=note_id,
        title=payload.title,
        content=content,
        categories=categories,
        summary=summary,
    )
    notes_db[note_id] = note
    return note


@app.get("/notes/{note_id}", response_model=NoteResponse)
def get_note(note_id: str):
    """Retrieve a stored note by its identifier."""
    note = notes_db.get(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.get("/search")
def search_notes(query: str) -> List[NoteResponse]:
    """
    Very simple semantic‑like search: return notes whose content contains
    any of the query words (case‑insensitive).
    """
    q_words = set(re.findall(r"\w+", query.lower()))
    results = []
    for note in notes_db.values():
        note_words = set(re.findall(r"\w+", note.content.lower()))
        if q_words & note_words:
            results.append(note)
    return results
