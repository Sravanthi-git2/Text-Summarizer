from flask import Flask, render_template, request
import joblib
import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
from rapidfuzz import process

# Sumy Imports
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

app = Flask(__name__)

# Load ML Model
classifier = joblib.load("models/classifier.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

labels = [
    "Technology",
    "Sports",
    "Finance"
]

# Summarization Function
def summarize_text(text):

    parser = PlaintextParser.from_string(
        text,
        Tokenizer("english")
    )

    summarizer = TextRankSummarizer()

    summary = summarizer(
        parser.document,
        5
    )

    return " ".join(
        str(sentence)
        for sentence in summary
    )


@app.route("/", methods=["GET", "POST"])
def home():

    summary = ""
    category = ""
    fuzzy_match = ""
    score = 0

    if request.method == "POST":

        text = request.form["text"]

        # Summarization
        summary = summarize_text(text)

        # Classification
        vector = vectorizer.transform([text])

        category = classifier.predict(vector)[0]

        # Fuzzy Match
        fuzzy_match, score, _ = process.extractOne(
            category,
            labels
        )

    return render_template(
    "index.html",
    summary=summary,
    category=category,
    fuzzy_match=fuzzy_match,
    score=score
    )


if __name__ == "__main__":
    app.run(debug=True)