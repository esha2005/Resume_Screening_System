import streamlit as st
import joblib

MODEL_PATH = "model/resume_model.pkl"

st.title("📄 AI Resume Screening System")

vectorizer, results = joblib.load(MODEL_PATH)

results_sorted = sorted(results, key=lambda x: x[1], reverse=True)

st.header("Top Matching Resumes:")

for name, score in results_sorted:
    st.write(f"**{name}** — Match Score: `{score[0]:.4f}`")
