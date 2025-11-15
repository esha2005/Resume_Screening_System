import joblib

MODEL_PATH = "model/resume_model.pkl"

def predict():
    vectorizer, results = joblib.load(MODEL_PATH)

    results_sorted = sorted(results, key=lambda x: x[1], reverse=True)

    for name, score in results_sorted:
        print(f"{name}: {score[0]:.4f}")

if __name__ == "__main__":
    predict()
