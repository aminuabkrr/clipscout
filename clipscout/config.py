"""App settings. Everything is free-first: no paid key is ever required."""
import os

APP_NAME = "ClipScout AI"
TAGLINE = "Find the moment. Make the clip."
MAX_RESULTS = 10
MAX_UPLOAD_MB = int(os.getenv("CLIPSCOUT_MAX_UPLOAD_MB", "200"))
# "heuristic" (rule-based) or "ollama" (real local LLM). Wired in Milestone 4.
AI_BACKEND = os.getenv("CLIPSCOUT_AI_BACKEND", "heuristic")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
