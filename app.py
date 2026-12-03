from html import escape
from flask import Flask, Response, request
from prometheus_client import CONTENT_TYPE_LATEST, Summary, generate_latest

app = Flask(__name__)

REQUEST_TIME = Summary(
    "request_processing_seconds",
    "Tiempo de procesamiento de la ruta principal",
)


@app.route("/")
@REQUEST_TIME.time()
def index():
    user_input = request.args.get("input", "")
    return f"<h1>{escape(user_input)}</h1>"


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), content_type=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run()
