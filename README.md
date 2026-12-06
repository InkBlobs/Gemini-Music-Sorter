# Gemini-based Music Sorter
A Python tool that reads a Spotify playlist and uses Google Gemini to sort
tracks into playlists based on moods and names.

## Features
- Configurable name and prompt for each playlists.
- Choose which playlists to be split-and-sorted.
- JSON file of the sorted tracks (using track ids)

## Requirements
- Python 3.10+
- Spotify Developer application
- Google Gemini API key
- Spotify premium account

## Install
Python-installs required on Linux.
```bash
python -m venv .venv
source .venv/bin/activate
pip install spotipy python-dotenv google-genai
```

Untested on Windows.