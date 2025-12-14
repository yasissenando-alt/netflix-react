# STARTCOPE REAL NEWS

## Overview
A news website that displays real-time news articles using the NewsData.io API. Users can search for news on any topic.

## Features
- Real-time news from NewsData.io API
- Search functionality for any news topic
- News cards with images, titles, descriptions, categories
- Breaking news ticker
- Responsive, professional design

## Technology Stack
- Python 3.11
- Flask (web framework)
- Requests (HTTP library)
- HTML/CSS/JavaScript (frontend)

## Project Structure
```
/
├── news_app.py             # Flask news application
├── news_templates/
│   └── news.html           # News website template
├── news_static/            # Static assets folder
├── app.py                  # MP3 downloader (separate app)
├── templates/
│   └── index.html          # MP3 downloader template
└── replit.md               # This file
```

## Environment Variables
- `NEWSDATA_API_KEY` - API key for NewsData.io

## Running the App
The app runs on port 5000 and can be started with:
```bash
python news_app.py
```
