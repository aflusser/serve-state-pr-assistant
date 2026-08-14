# Serve State PR Assistant

An AI-powered tool that helps Serve State officers create GroupMe announcements and Instagram recap captions for club service events.

## What it does

- **GroupMe tab** - enter details about an upcoming event (name, date, time, location, volunteer capacity, service hours, description) and generate a polished, natural-sounding announcement to recruit volunteers.
- **Instagram tab** - enter details about a completed event (attendance, service hours earned, what the group accomplished) and generate a recap caption highlighting the group's impact, with optional hashtags.

## Live app

[serve-state-pr-assistant.streamlit.app](https://serve-state-pr-assistant.streamlit.app/)

## Built with

- [Streamlit](https://streamlit.io/) - web app framework
- [Groq API](https://groq.com/) (Lllama 3.3 70B) - free AI text generation
- Deployed on [Streamlit Community Cloud](https://streamlit.io/cloud)

## Running locally

1. Clone the repo and create a virtual environment
2. `pip install -r requirements.txt`
3. Create a `.env` file with your own Groq API key:
`GROQ_API_KEY=your_key_here`
4. `streamlit run app.py`

## Status

Actively being developed for Serve State's executive & PR team. Planned features include automatic event data retrieval from the club's Google Sheets.
