
import joblib

from flask import Flask, request, jsonify
from preprocess import preprocess as clean_text

app = Flask(__name__)

# Load trained model
model = joblib.load("logistic_model.joblib")

# Load fitted TF-IDF vectorizer
vectorizer = joblib.load("vectorizer.joblib")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Get JSON request
        data = request.get_json()

        if not data or "reviews" not in data:
            return jsonify({"error": "Please provide reviews."}), 400

        reviews = data["reviews"]

        if not isinstance(reviews, str) or not reviews.strip():
            return jsonify({"error": "Review must be a non-empty string."}), 400

        # Preprocess review
        cleaned_review = clean_text(reviews)

        # Convert review into TF-IDF features
        review_vector = vectorizer.transform([cleaned_review])

        # Predict sentiment
        prediction = model.predict(review_vector)

        # Convert predicted label into string
        predicted_label = str(prediction[0])

        # Correct sentiment mapping
        if predicted_label == "1":
            sentiment = "positive"
        elif predicted_label == "0":
            sentiment = "negative"
        else:
            return jsonify({
                "error": f"Unknown model label: {predicted_label}"
            }), 500

        return jsonify({
            "prediction": sentiment,
            "original_review": reviews
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
