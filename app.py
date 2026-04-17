from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Backend running successfully"

# model load
model = joblib.load("spam_model.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    message = data["message"]

    prediction = model.predict([message])[0]

    result = "Spam" if prediction == "spam" else "Not Spam"

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)