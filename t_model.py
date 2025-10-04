from flask import Flask, request, jsonify, render_template
import joblib

app = Flask(__name__)

tf = joblib.load("vectorizer.pkl")
model = joblib.load("spam_model.pkl")

label_map = {0: "ham", 1: "spam"}

def guess(query):
    new_pred = tf.transform([query])
    r = model.predict(new_pred)
    return label_map[r[0]]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def produce():
    data = request.get_json()
    user_text = data.get("query", "")
    response = guess(user_text)
    return jsonify({"prediction": response})

if __name__ == "__main__":
    app.run(debug=True)