# ClipScout AI
Find the moment. Make the clip.

Free-first tool that finds the best clippable moments in long videos.

## Status
Milestone 1: project structure + UI shell. Analysis is not wired yet.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
In a cloud workspace (Codespaces, Replit), use:
`streamlit run app.py --server.address 0.0.0.0 --server.port 8501`

## Structure
- `app.py`: Streamlit entry point
- `clipscout/config.py`: settings
- `clipscout/models.py`: data classes shared by all modules
- `clipscout/sources/`: video source handling (YouTube now, X later)
- `clipscout/transcription/`: captions and Whisper (later milestones)
- `clipscout/analysis/`: chunking, moment detection, scoring (later milestones)
- `clipscout/ui/`: styles and components
