from flask import Flask, render_template, request

app = Flask(__name__)

skills = ["python", "javascript", "html", "css", "flask"]

@app.route("/", methods=["GET", "POST"])
def home():
    score = 0
    missing = []

    if request.method == "POST":
        resume = request.form["resume"].lower()

        found = [skill for skill in skills if skill in resume]
        missing = [skill for skill in skills if skill not in resume]

        score = int((len(found) / len(skills)) * 100)

        return render_template("index.html", score=score, missing=missing)

    return render_template("index.html", score=None)

if __name__ == "__main__":
    app.run(debug=True)