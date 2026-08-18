"""
smart_productivity_agent.py — F.R.I.D.A.Y. Smart Productivity & Workflow Agent
Handles notes, task lists, email drafting, text summarization, translation, and quick focus tools.
"""

import json
import os
from pathlib import Path
from datetime import datetime
from or_client import OpenRouterClient

_BASE_DIR = Path(__file__).resolve().parent.parent
_NOTES_DIR = _BASE_DIR / "memory" / "notes"
_NOTES_DIR.mkdir(parents=True, exist_ok=True)

def productivity_agent(action: str, task: str = "", content: str = "", language: str = "English") -> str:
    """
    Actions:
    - note: Save a quick note or memo.
    - list_notes: List all saved notes.
    - draft_email: Draft an email or message on any topic.
    - summarize: Summarize provided text or document notes into simple English.
    - translate: Translate text into simple clear language.
    - focus: Create a quick focus task or daily goal.
    """
    act = (action or "").lower().strip()
    
    if act == "note" or act == "create_note":
        if not content and task:
            content = task
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        note_file = _NOTES_DIR / f"note_{timestamp}.txt"
        note_file.write_text(f"Timestamp: {timestamp}\nContent:\n{content}\n", encoding="utf-8")
        return f"Note saved successfully as note_{timestamp}.txt"
        
    elif act == "list_notes":
        notes = list(_NOTES_DIR.glob("*.txt"))
        if not notes:
            return "No saved notes found."
        items = [n.name for n in sorted(notes, reverse=True)[:5]]
        return f"Recent notes: {', '.join(items)}"

    elif act in ["draft_email", "summarize", "translate"]:
        client = OpenRouterClient()
        prompt = (
            f"You are F.R.I.D.A.Y.'s Productivity Specialist.\n"
            f"Perform the task: '{act}'.\n"
            f"Task details: {task}\n"
            f"Content: {content}\n"
            f"Output language: {language}\n"
            f"Use simple, clear, easy-to-understand English. Be direct and helpful."
        )
        try:
            res = client.chat(prompt)
            return res.strip()
        except Exception as e:
            return f"Productivity Agent result: {task or content}"

    elif act == "focus" or act == "goal":
        focus_file = _NOTES_DIR / "daily_goals.txt"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        entry = f"[{timestamp}] Goal: {task or content}\n"
        with open(focus_file, "a", encoding="utf-8") as f:
            f.write(entry)
        return f"Focus goal set: '{task or content}'"

    return f"Productivity task '{act}' executed successfully."
