import logging
from flask import Flask, jsonify

app = Flask(__name__)
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

@app.route("/")
def home():
    logging.info("Home page accessed")
    return "Shopping Application is Running!"

@app.route("/health")
def health():
    logging.info("Health check accessed")
    return jsonify({
        "application": "Shopping App",
        "status": "Healthy"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
