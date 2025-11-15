import os
import joblib
from src.preprocess import preprocess
from src.feature_extraction import get_vectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_FOLDER = "data/resumes/"
JD_FILE = "data/job_description.txt"
MODEL_PATH = "model/resume_model.pkl"

def load_resumes():
    resume_texts = []
    file_names = []
    for file in os.listdir(DATA_FOLDER):
        if file.endswith(".txt"):
            with open(DATA_FOLDER + file, 'r', encoding='utf-8') as f:
                resume_texts.append(f.read())
                file_names.append(file)
    return resume_texts, file_names

def load_job_description():
    with open(JD_FILE, "r", encoding="utf-8") as f:
        return f.read()

def train_model():
    resumes, names = load_resumes()
    jd = load_job_description()

    resumes_clean = [preprocess(r) for r in resumes]
    jd_clean = preprocess(jd)

    vectorizer = get_vectorizer()
    all_docs = resumes_clean + [jd_clean]

    vectors = vectorizer.fit_transform(all_docs)

    jd_vec = vectors[-1]
    resume_vecs = vectors[:-1]

    similarities = cosine_similarity(resume_vecs, jd_vec)

    results = list(zip(names, similarities))

    joblib.dump((vectorizer, results), MODEL_PATH)
    print("Model saved.")

if __name__ == "__main__":
    train_model()
