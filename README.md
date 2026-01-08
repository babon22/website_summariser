# AI-Driven Website Summariser Web App

## Overview
This project is a web application that allows users to enter a public website URL and receive a concise AI-generated summary of the page content.

The application fetches webpage content on the backend, extracts readable text, sends it to an AI model for summarization, and displays the result on a React frontend.

---

## Tech Stack
**Frontend**
- React (Vite)
- JavaScript

**Backend**
- Python
- FastAPI
- Requests
- BeautifulSoup

**AI**
- Google Gemini (`gemini-3-flash-preview`) using `google-genai`

---

## How It Works
1. User enters a public URL in the frontend.
2. Backend fetches and cleans the webpage content.
3. Clean text is sent to the AI model.
4. AI returns a short summary.
5. Summary is displayed in the UI.

The frontend never directly interacts with the AI model.

---

## Setup Instructions

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
