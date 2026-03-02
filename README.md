# Ads Manager

GenAI-driven centralized ads manager for social media platforms: Facebook, Instagram, X (Twitter), LinkedIn, and TikTok.

## Features

- Generate posts for multiple platforms (Twitter, Instagram, LinkedIn, Facebook, TikTok, YouTube, Pinterest)
- AI-powered post generation using Gemini API
- Text-to-video creation with Runway ML
- Platform-specific HTML editors (LinkedIn, Instagram, TikTok, X)

## Project Structure

- `main_website.html` – Main marketing/landing page
- `*_post.html` – Platform-specific post editors (LinkedIn, Instagram, TikTok, X)
- `runway.py` – Runway ML image-to-video script
- `PRD.md` – Product requirements and UI specs

## Setup

1. Clone or copy the project
2. Copy `.env.example` to `.env` and add your API keys (never commit `.env`)
3. For Runway ML video: `pip install -r requirements.txt`
4. Open HTML files in a browser or serve via a local server

## Usage

1. Open the main website or platform-specific editor
2. Enter your API keys where prompted (or use `.env` for Runway)
3. Enter post details and generate content

## Tech Stack

- HTML, CSS, JavaScript
- Gemini API (post generation)
- Runway ML (video generation)
- OpenAI (optional, per PRD)

## Security

**Never commit API keys or tokens.** Keep `.env`, `*_key*.txt`, and `*api_token*.txt` in `.gitignore`. Use `.env.example` as a template.

## License

MIT
