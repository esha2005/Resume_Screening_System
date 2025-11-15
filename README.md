# Resume Screening System

This repository provides a Flask-based resume screening web app. It compares a job description with an uploaded PDF resume, computes a TF-IDF cosine similarity score, and (when the score is low) suggests improvements.

## Run locally (development)

1. (Optional) Create and activate a virtual environment:

```cmd
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies:

```cmd
python -m pip install -r requirements.txt
```

3. Install Tesseract OCR on Windows and ensure `pytesseract.pytesseract.tesseract_cmd` in `website/app.py` points to the installed path. On Ubuntu/Debian use `sudo apt install tesseract-ocr`.

4. Run the app:

```cmd
cd website
python app.py
```

5. Open http://127.0.0.1:5000/ in your browser.

## Run with Docker

Build and run:

```bash
docker build -t resume-screening .
docker run -p 5000:5000 resume-screening
```

## Deploy to Render / Railway / Heroku

1. Push this repo to GitHub.
2. Create a new Web Service on Render (or new app on Railway/Heroku), connect your GitHub repo and select the root of the repository.
3. Set the build command (Render will auto-detect) and the start command if needed: the `Procfile` uses `gunicorn website.app:app`.
4. Ensure environment variable `PORT` is provided by the platform (Render/Railway/Heroku set this automatically).

Notes:
- Tesseract OCR is required for OCR of images inside PDFs. On many hosters you must install it (or use a container that includes it). The provided `Dockerfile` installs `tesseract-ocr`.
- For production, configure a proper logging, file storage and potentially virus scanning for uploaded files.

## Files changed for deployment
- `website/app.py` now reads `PORT` and `HOST` from environment variables.
- `Procfile` - for platforms like Heroku/Render.
- `Dockerfile` - containerized deployment with Tesseract installed.
- `requirements.txt` - includes `gunicorn`.

If you want, I can:
- Create a simple GitHub Actions workflow to build and push a Docker image.
- Prepare a Render `render.yaml` for one-click deploy.
- Help you deploy to a specific provider (Render, Railway, or a VPS).
