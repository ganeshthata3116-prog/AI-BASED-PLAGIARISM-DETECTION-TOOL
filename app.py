from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)


def compute_similarity(text_a: str, text_b: str) -> float:
    """Return cosine similarity between two texts in [0, 1]."""
    vectorizer = TfidfVectorizer().fit([text_a, text_b])
    tfidf_matrix = vectorizer.transform([text_a, text_b])
    similarity_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    return float(similarity_matrix[0][0])


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    text_a = ""
    text_b = ""
    if request.method == "POST":
        text_a = request.form.get("text_a", "").strip()
        text_b = request.form.get("text_b", "").strip()

        if text_a and text_b:
            score = compute_similarity(text_a, text_b)
            percent = round(score * 100, 2)
            verdict = (
                "High risk of plagiarism"
                if percent >= 70
                else "Moderate similarity"
                if percent >= 40
                else "Low similarity"
            )
            result = {
                "score": score,
                "percent": percent,
                "verdict": verdict,
            }

    return render_template("index.html", result=result, text_a=text_a, text_b=text_b)


if __name__ == "__main__":
    app.run(debug=True)

