# voice note ai

NoteNest is an intelligent voice‑note capture tool that records your spoken ideas, categorizes them with a large language model, and generates interconnected summaries. With built‑in semantic search, you can retrieve any piece of information instantly, making it a powerful voice note AI solution for students and knowledge workers.

## Problem

Students and professionals often juggle lectures, meetings, and brainstorming sessions. Traditional note‑taking methods are slow, fragmented, and make it hard to locate specific details later. Existing tools either focus on plain text, lack real‑time voice transcription, or provide only basic keyword search, leaving a gap for a seamless, AI‑driven workflow.

## Solution

NoteNest combines instant voice capture, AI categorization, and semantic search in a single platform. Your spoken notes are transcribed, automatically grouped into topics, and linked with concise summaries. The semantic engine understands context, so you can ask natural‑language queries and get relevant results across all your recordings.

## Who is it for

- **Students** who record lectures, study groups, or personal revisions.
- **Knowledge workers** such as researchers, consultants, and developers who need to capture meeting insights and quickly retrieve them.
- Anyone who prefers speaking over typing and wants an organized, searchable knowledge base.

## Features

- **Instant voice transcription** – the API accepts transcribed text and stores it.
- **AI categorization** – a simple keyword‑based categorizer tags each note with relevant topics.
- **Connected summaries** – a basic summary is generated from the first sentences of the note.
- **Semantic‑like search** – the `/search` endpoint returns notes whose content contains any of the query words.
- **Cross‑device access** – the FastAPI service can be run locally or in a container and accessed from any browser.
- **API endpoints** – health check, note creation, retrieval, and search.
- **Docker support** – run the application in an isolated container for consistent environments.

## Use cases

- **Lecture capture** – record a professor’s talk, let NoteNest auto‑categorize concepts, and later query “What are the main causes of climate change?” to retrieve the exact segment.
- **Meeting minutes** – after a project meeting, generate a summary of decisions and action items, searchable by participant or topic.
- **Study revision** – ask “Explain the difference between mitosis and meiosis” and receive a concise, linked summary drawn from your own recorded notes.

## Installation and configuration

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

**Docker**

```bash
docker build -t notenest .
docker run -p 8000:8000 notenest
```

The API runs on `http://localhost:8000`.
- `GET /health` – health check.
- `POST /notes` – create a new note.
- `GET /notes/{note_id}` – retrieve a note.
- `GET /search?q=...` – search notes.

## Usage examples

```bash
# Create a new note (example payload)
curl -X POST "http://localhost:8000/notes" \
  -H "Content-Type: application/json" \
  -d '{"audio_text": "The lecture covered quantum entanglement and its applications.", "title": "Quantum Lecture"}'
```

```bash
# Search for a concept
curl "http://localhost:8000/search?q=quantum%20entanglement"
```

```python
import requests

# Retrieve a specific note
resp = requests.get("http://localhost:8000/notes/your-note-id")
print(resp.json())
```

## Limitations

- Transcription accuracy depends on the quality of the provided text; the current implementation does not perform real speech‑to‑text conversion.
- Categorization is based on a simple keyword match and may miss nuanced topics.
- The search function is a basic word‑match and does not provide true semantic understanding.
- Only English and French content are considered in the mock categorizer; other languages are not optimized.
