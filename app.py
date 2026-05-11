from flask import Flask
import os

app = Flask(__name__)

WORKER_ID = os.getenv("WORKER_ID", "unknown")

@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def home(path):
    return f"Resposta do {WORKER_ID} | Path: /{path}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)