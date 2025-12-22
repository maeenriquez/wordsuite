# WordSuite (Python)

## Description
WordSuite is a console-based vocabulary manager written in Python. It allows users to build and manage a personal word list by adding words with their meanings, updating or removing entries, searching for words, and testing knowledge through a quiz mode. All data is stored persistently using a JSON file.

---

## Features
- Add words with corresponding meanings
- Remove words from the suite
- Update words or their meanings
- Search for a word in the suite
- View the entire word list (alphabetically sorted)
- Quiz mode to test vocabulary knowledge
- Persistent storage using a JSON file
- Input validation and error handling

---

## Tech Stack
- **Language:** Python
- **Libraries:** json, os, random
- **Concepts:** File handling, JSON persistence, lists, dictionaries, sorting, input validation, control flow
  
---

## Project Structure
- wordsuite.py – program logic and user interface
- wordsuite.json – stores words and meanings (auto-created if not present)

---

## How to Run
1. Run the program in Python 3:
```bash
python wordsuite.py
```
2. Follow the on-screen commands:
- Add word
- Remove word
- Update word or meaning
- Search word
- View word suite
- Quiz mode
- Exit

---

## Notes
- Words and meanings are stored in wordsuite.json in the same directory as the script.
- The word list is automatically sorted alphabetically when displayed.
- Quiz mode randomly selects a word from the suite.
