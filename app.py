from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from faq import faq
from preprocess import preprocess

app = Flask(__name__)

# Preprocess FAQ questions
questions = [preprocess(f["question"]) for f in faq]

# TF-IDF model
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(questions)


def get_best_answer(user_question):
    user_q = preprocess(user_question)
    user_vec = vectorizer.transform([user_q])

    similarity = cosine_similarity(user_vec, faq_vectors)

    index = similarity.argmax()
    score = similarity[0][index]

    # threshold check (important)
    if score < 0.2:
        return "Sorry, I don't understand your question."

    return faq[index]["answer"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def get_bot_response():
    user_message = request.json["message"]
    response = get_best_answer(user_message)
    return jsonify({"answer": response})

if __name__ == "__main__":
    app.run(debug=True)