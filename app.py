from flask import Flask, render_template, jsonify
from model import analyze_bias
from scraper import fetch_headlines
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze")
def analyze():
    headlines = fetch_headlines()
    analyzed = []
    for item in headlines:
        label = analyze_bias(item["title"])
        analyzed.append({
            "Source": item["source"],
            "Title": item["title"],
            "URL": item["url"], 
            "Bias": label,
            "Scraped_At": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
    return jsonify(analyzed)

if __name__ == "__main__":
    app.run(debug=True)
