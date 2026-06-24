from flask import Flask
import os

app = Flask(__name__)

@app.route("/api")
def home():
    return os.getenv("MENSAJE", "Hola desde Backend")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)