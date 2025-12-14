# MP3 Music Downloader

## Overview
A simple web application that allows users to download YouTube audio as MP3 files. Users can paste a YouTube URL and the app will fetch the audio information and provide a download link.

## Features
- Paste YouTube URL to search for audio
- Display song information (title, cover image, duration, quality)
- One-click MP3 download
- Responsive, modern UI design

## Technology Stack
- Python 3.11
- Flask (web framework)
- Requests (HTTP library)
- HTML/CSS/JavaScript (frontend)

## Project Structure
```
/
├── app.py              # Flask application
├── templates/
│   └── index.html      # Main UI template
├── static/             # Static assets folder
└── replit.md           # This file
```

## API Used
- External API: `https://norch-project.gleeze.com/api/ytmp3`
- Converts YouTube videos to MP3 format

## Running the App
The app runs on port 5000 and can be started with:
```bash
python app.py
```
