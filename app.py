from flask import Flask, render_template, request
import os
from extractor import extract_text
from scoring import calculate_score

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/screen", methods=["POST"])
def screen():
    resume_file = request.files["resume"]
    jd_text = request.form["jd"]

    path = os.path.join(UPLOAD_FOLDER, resume_file.filename)
    resume_file.save(path)

    resume_text = extract_text(path)
    score = calculate_score(resume_text, jd_text)

    return render_template("result.html", score=score, resume=resume_text[:800])

if __name__ == "__main__":
    app.run(debug=True)
