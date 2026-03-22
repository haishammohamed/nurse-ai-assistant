# AI Nurse Assistant

A CLI-based AI nursing support tool designed to help nurses and nursing students in Germany handle patient situations with structured, intelligent guidance.

## What it does
- Nurse and patient names are logged for proper documentation
- Nurse describes any patient situation in natural language
- AI (powered by Groq / LLaMA) generates contextual clinical guidance
- Falls back to a structured knowledge base if AI is unavailable
- Every case is saved locally with timestamp for documentation

## Features
- 30 common nursing scenarios in knowledge base
- AI-powered intelligent response for any situation
- Offline fallback mode (knowledge base)
- Case logging to file
- Simple menu-driven interface

## Motivation
Built from real nursing experience and IT learning. The goal is to support nursing Azubis and nurses in Germany with a reliable, structured tool that reduces mistakes and provides guidance in difficult situations.

## Tech Stack
- Python 3
- Groq API (LLaMA 3.3 70B)
- google-genai (optional)
- python-dotenv

## Setup
1. Clone the repository
2. Create a virtual environment
3. Install dependencies
4. Add your Groq API key to `.env`:
```
GROQ_API_KEY=your_key_here
```
5. Run:
```bash
python nurse_ai.py
```

## Note
This is a structured guidance tool for educational and portfolio purposes only. It does not replace professional medical judgment.