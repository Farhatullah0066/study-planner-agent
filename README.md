# Multi-Agent Study Planner App

This repository scaffolds a Multi-Agent Study Planner application using Google's **Agent Development Kit (ADK)** in Python.

## Structure

- `main.py`: Entry point running an interactive command-line interface.
- `agents/`:
  - `orchestrator.py`: Master coordinator agent routing between sub-agents via Agent-as-Tool orchestration.
  - `planner.py`: Specialized agent for generating and managing study schedules.
  - `quiz.py`: Specialized agent for practicing topics and generating quizzes.
- `tools/`: Folder placeholder for custom integrations (e.g. databases, external calendars, custom tools).

## Getting Started

1. **Set Up a Virtual Environment**:
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Key**:
   - Rename `.env.example` to `.env`.
   - Add your Google Gemini API key:
     ```env
     GEMINI_API_KEY=AIzaSy...
     ```

4. **Run the Application**:
   ```bash
   python main.py
   ```
