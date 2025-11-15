import os
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
import tempfile
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Path to Tesseract (UPDATE IF YOUR PATH IS DIFFERENT)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# -------------- PDF TEXT EXTRACTION -----------------
def extract_text_from_pdf(pdf_path):
    text = ""

    pdf = fitz.open(pdf_path)

    for page_num in range(len(pdf)):
        page = pdf[page_num]

        # Extract normal text
        text += page.get_text()

        # Extract images inside PDF
        images = page.get_images()

        for img_index, img in enumerate(images):
            xref = img[0]
            base_image = pdf.extract_image(xref)
            image_bytes = base_image["image"]

            image = Image.open(io.BytesIO(image_bytes))

            # OCR for text in images
            ocr_text = pytesseract.image_to_string(image)
            text += "\n" + ocr_text

    pdf.close()
    return text


# -------------- CLEAN TEXT -----------------
def clean_text(text):
    if text is None:
        return ""
    text = text.lower()
    return text


# -------------- SIMILARITY -----------------
def compute_similarity(jd, resume_text):
    # ensure strings
    jd = jd or ""
    resume_text = resume_text or ""

    documents = [jd, resume_text]
    vectorizer = TfidfVectorizer(stop_words="english")  # FIXED
    vectors = vectorizer.fit_transform(documents)
    similarity = cosine_similarity(vectors)[0][1]
    return round(similarity * 100, 2)


# -------------- SUGGESTIONS -----------------
def generate_suggestions(jd, resume_text, top_n=6):
    """Return a list of suggested keywords/sections to add to the resume to better match the JD."""
    try:
        jd = jd or ""
        resume_text = resume_text or ""

        vectorizer = TfidfVectorizer(stop_words="english")
        docs = [jd, resume_text]
        vectors = vectorizer.fit_transform(docs).toarray()
        feature_names = vectorizer.get_feature_names_out()

        jd_vec = vectors[0]
        resume_vec = vectors[1]

        # Candidate tokens that are prominent in JD but not in resume
        candidates = []
        for idx, token in enumerate(feature_names):
            if jd_vec[idx] > 0.01 and resume_vec[idx] < jd_vec[idx] * 0.5:
                # token not present verbatim in resume?
                if token not in resume_text:
                    candidates.append((token, jd_vec[idx]))

        # sort by importance in JD
        candidates.sort(key=lambda x: x[1], reverse=True)
        top_tokens = [t for t, _ in candidates[:top_n]]

        suggestions = []

        # Suggest adding missing sections
        sections = {
            'experience': "Add an 'Experience' section describing your past roles, responsibilities and impact.",
            'skills': "Add a 'Skills' section listing relevant tools, technologies and languages.",
            'education': "Include an 'Education' section with degrees and relevant coursework.",
            'projects': "Add a 'Projects' section to highlight relevant work or portfolio items.",
            'certification': "List relevant certifications (e.g., cloud, security, domain-specific certs).",
            'summary': "Add a brief professional summary that highlights your fit for this role."
        }

        for key, msg in sections.items():
            if key not in resume_text:
                suggestions.append(msg)

        # Add token-based suggestions
        for tok in top_tokens:
            suggestions.append(f"Include more about '{tok}' (keywords or concrete examples).")

        # Deduplicate and limit
        final = []
        for s in suggestions:
            if s not in final:
                final.append(s)
            if len(final) >= top_n + 3:
                break

        return final
    except Exception:
        return []


# -------------- ROUTE -----------------
@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        # Validate form inputs and process safely
        try:
            jd = request.form.get("job_description", "").strip()
            resume = request.files.get("resume")

            if not jd:
                result = "Error: Job description is required."
            elif not resume or resume.filename == "":
                result = "Error: No resume file uploaded."
            else:
                # Only allow PDF files
                filename = secure_filename(resume.filename)
                if not filename.lower().endswith(".pdf"):
                    result = "Error: Only PDF files are supported."
                else:
                    # Save to a secure temporary file
                    tmp_fd, tmp_path = tempfile.mkstemp(suffix=".pdf")
                    os.close(tmp_fd)
                    resume.save(tmp_path)

                    try:
                        # Extract and clean text
                        resume_text = extract_text_from_pdf(tmp_path)
                        resume_text = clean_text(resume_text)

                        # Calculate similarity score
                        score = compute_similarity(clean_text(jd), resume_text)
                        result = f"Resume Match Score: {score}%"

                        # If low score, generate suggestions
                        suggestions = []
                        try:
                            if isinstance(score, (int, float)) and score < 60:
                                suggestions = generate_suggestions(clean_text(jd), resume_text)
                        except Exception:
                            suggestions = []
                    
                    except Exception as e:
                        result = f"Error processing PDF: {str(e)}"
                    finally:
                        # remove temporary file if it exists
                        try:
                            if os.path.exists(tmp_path):
                                os.remove(tmp_path)
                        except Exception:
                            pass
        except Exception as e:
            result = f"Unexpected error: {str(e)}"
            suggestions = []

    return render_template("index.html", result=result, suggestions=suggestions if 'suggestions' in locals() else [])


# -------------- RUN APP -----------------
if __name__ == "__main__":
    # For production, read host and port from the environment (works on platforms like Render, Railway)
    import os
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() in ("1", "true", "yes")
    app.run(host=host, port=port, debug=debug)
