"""Flask interface. Run: python app.py, then open http://127.0.0.1:5000

Set MODEL_PATH to a trained model file to include the machine-learning score.
The submitted URL is only analysed as text; it is never visited.
"""
import os

from flask import Flask, jsonify, render_template_string, request

from fuzzy_logic import fuzzy_score, risk_label
from url_features import predict

MAX_URL_LENGTH = 2048

PAGE = """<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>URL Risk Checker</title>
<h1>URL Risk Checker</h1>
<form method="post">
  <input name="url" size="50" maxlength="2048" value="{{ url }}" required>
  <button>Check</button>
</form>
{% if error %}<p>{{ error }}</p>{% endif %}
{% if result %}
  <p>Risk: <strong>{{ result.risk }}</strong></p>
  <p>Fuzzy score: {{ "%.2f"|format(result.fuzzy_score) }}</p>
  {% if result.ml_score is not none %}
  <p>ML score: {{ "%.2f"|format(result.ml_score) }}</p>
  {% endif %}
{% endif %}
"""


def create_app(model_path=None):
    app = Flask(__name__)

    def analyse(url):
        fuzzy = fuzzy_score(url)
        ml = predict(model_path, url) if model_path else None
        combined = fuzzy if ml is None else (fuzzy + ml) / 2
        return {"url": url, "fuzzy_score": fuzzy, "ml_score": ml,
                "risk": risk_label(combined)}

    def validate(url):
        if not isinstance(url, str) or not url.strip():
            return "Please enter a URL."
        if len(url) > MAX_URL_LENGTH:
            return "URL is too long."
        return None

    @app.route("/", methods=["GET", "POST"])
    def index():
        url, result, error = "", None, None
        if request.method == "POST":
            url = request.form.get("url", "")
            error = validate(url)
            if not error:
                result = analyse(url.strip())
        page = render_template_string(PAGE, url=url, result=result, error=error)
        return page, 400 if error else 200

    @app.post("/api/check")
    def check():
        data = request.get_json(silent=True)
        url = data.get("url") if isinstance(data, dict) else None
        error = validate(url)
        if error:
            return jsonify(error=error), 400
        return jsonify(analyse(url.strip()))

    return app


if __name__ == "__main__":
    create_app(os.environ.get("MODEL_PATH")).run()
