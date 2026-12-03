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


@app.after_request
def add_security_headers(response):
    response.headers["Content-Security-Policy"] = (
        "default-src 'none'; frame-ancestors 'none'; base-uri 'none'"
    )
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "no-store"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    response.headers["Cross-Origin-Embedder-Policy"] = "require-corp"
    response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
    response.headers["Cross-Origin-Resource-Policy"] = "same-origin"
    return response


if __name__ == "__main__":
    app.run()
