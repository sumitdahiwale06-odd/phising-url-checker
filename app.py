"""Web page: paste a URL, get a prediction. It never visits the URL."""
import joblib
import pandas as pd
from flask import Flask, render_template_string, request

from features import extract_features

app = Flask(__name__)
model = joblib.load("model.pkl")

PAGE = """
<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Phishing URL Checker</title>
<style>
  :root { color-scheme: light dark; }
  body { font: 18px/1.5 Verdana, sans-serif; max-width: 36rem; margin: 3rem auto; padding: 0 1rem; }
  input, button { font: inherit; padding: .6rem; }
  input { width: 100%; box-sizing: border-box; margin-bottom: .6rem; }
  .result { border-left: .5rem solid; padding: .5rem 1rem; overflow-wrap: anywhere; }
  .bad { border-color: #c62828; } .ok { border-color: #2e7d32; }
</style>
<h1>Phishing URL checker</h1>
<form method="post">
  <input name="url" placeholder="Paste a web address" value="{{ url }}" required>
  <button>Check address</button>
</form>
{% if error %}<p>{{ error }}</p>{% endif %}
{% if p is not none %}
<div class="result {{ 'bad' if p >= 0.5 else 'ok' }}">
  <h2>{{ 'Likely phishing' if p >= 0.5 else 'Likely legitimate' }}</h2>
  <p>Model's phishing score: {{ (p * 100) | round(1) }}%</p>
  <p>{{ url }}</p>
</div>
<p>This is an estimate from the address text only. It can be wrong.</p>
{% endif %}
"""


@app.route("/", methods=["GET", "POST"])
def home():
    url, p, error = "", None, ""
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        try:
            p = model.predict_proba(pd.DataFrame([extract_features(url)]))[0][1]
        except ValueError:
            error = "That address could not be read. Check it and try again."
    return render_template_string(PAGE, url=url, p=p, error=error)


if __name__ == "__main__":
    app.run()
