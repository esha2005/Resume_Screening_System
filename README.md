# 📄 Resume Screening System

Turn resumes into actionable matches. This app compares a job description with an uploaded PDF resume, calculates a TF‑IDF cosine similarity score, and suggests improvements when the match is low.

**Tech:** Flask ⚗️ • PyMuPDF 📚 • Tesseract OCR 🔎 • scikit‑learn 🧠 • Pillow 🖼️ • Docker 🐳

---

## ✨ Features

- PDF text extraction with OCR for embedded images (Tesseract) 🔍
- Match scoring using TF‑IDF cosine similarity 📈
- Smart suggestions for missing sections and keywords 💡
- Simple Flask web UI with file upload 🧪
- Dockerized deployment for consistent environments 🐳
- Optional Streamlit viewer for model results 🖥️

## 🧰 Tech Stack & Libraries

- `Flask`, `PyMuPDF` (`fitz`), `pytesseract`, `Pillow`
- `scikit-learn`, `numpy`, `pandas`, `joblib`
- `gunicorn` (production server)
- `streamlit` (optional viewer in `app/main.py`)

## 📦 Project Structure

```
resume_screening_system/
├─ website/
│  ├─ app.py               # Flask app
│  └─ templates/           # HTML templates
├─ src/                    # ML helpers (feature extraction, training)
├─ app/main.py             # Streamlit viewer (optional)
├─ model/resume_model.pkl  # Sample model artifact
├─ requirements.txt        # Python dependencies
├─ Dockerfile              # Containerized deploy (includes tesseract)
└─ README.md               # Documentation
```

## 🚀 Quickstart (Local)

1) Create and activate a virtual environment (Windows):

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

2) Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3) Install Tesseract OCR:

- Windows: install from the official installer and ensure the path matches `website/app.py` (default used: `C:\\Program Files\\Tesseract-OCR\\tesseract.exe`).
- macOS: `brew install tesseract`
- Ubuntu/Debian: `sudo apt install tesseract-ocr`

4) Run the Flask app:

```powershell
cd website
python app.py
```

5) Open `http://127.0.0.1:5000/` and:

- Paste a job description
- Upload a PDF resume
- View the match score and suggestions

## 🐳 Run with Docker

```bash
docker build -t resume-screening .
docker run -p 5000:5000 resume-screening
```

Then visit `http://localhost:5000`.

## 🖥️ Streamlit Viewer (Optional)

View sorted results from a saved model artifact:

```bash
streamlit run app/main.py
```

Note: `app/main.py` loads `model/resume_model.pkl` (vectorizer + results).

## ☁️ Deploy (Render / Railway / Heroku)

1. Push this repo to GitHub.
2. Create a new web service and connect the repository.
3. Use `gunicorn website.app:app` as the start command (provided by `Procfile` if used).
4. Ensure `PORT` is set by the platform (most do this automatically).

Docker image includes `tesseract-ocr` for OCR. For custom hosts, install Tesseract or use the container.

## ⚙️ Configuration

- Environment: `HOST`, `PORT`, optional `FLASK_DEBUG`
- Tesseract path: update `pytesseract.pytesseract.tesseract_cmd` in `website/app.py` if your install differs

## 💼 Benefits

- Faster screening of resumes against specific JDs
- Data‑driven suggestions to improve resume relevance
- Works with PDFs that contain text and images
- Portable and reproducible via Docker

## 🧪 Troubleshooting

- Tesseract not found: verify install and path in `website/app.py`
- Low/empty scores: ensure the PDF contains extractable text or clear images for OCR
- Port in use: set `PORT` via environment or stop the conflicting process

## 🔗 Links

- GitHub: https://github.com/esha2005/Resume_Screening_System

---

Contributions and feedback are welcome. 🚀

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
