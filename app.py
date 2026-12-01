
from flask import Flask, render_template, request
from textblob import TextBlob
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/project")
def project():
    return render_template("project.html")


@app.route("/word-analyzer", methods=["GET", "POST"])
def word_analyzer():

    result = None
    text = ""

    if request.method == "POST":

        text = request.form.get("text", "").strip()
        words = text.split()

        result = {
            "characters": len(text),
            "words": len(words),
            "unique_words": len(set(words)),
            "sentences": len([
                s for s in text.replace("!", ".").replace("?", ".").split(".")
                if s.strip()
            ])
        }

    return render_template(
        "word_analyzer.html",
        result=result,
        text=text
    )


@app.route("/sentiment-lab", methods=["GET", "POST"])
def sentiment_lab():

    text = ""
    result = None

    if request.method == "POST":

        text = request.form.get("text", "").strip()

        if text:
            blob = TextBlob(text)
            sentiment = blob.sentiment

            polarity = sentiment.polarity
            subjectivity = sentiment.subjectivity

            if polarity > 0:
                label = "Positive"
            elif polarity < 0:
                label = "Negative"
            else:
                label = "Neutral"

            result = {
                "label": label,
                "polarity": round(polarity, 3),
                "subjectivity": round(subjectivity, 3)
            }

    return render_template(
        "sentiment_lab.html",
        text=text,
        result=result
    )

@app.route("/contact", methods=["GET", "POST"])
def contact():

    message = None

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        user_message = request.form.get("message", "").strip()

        if name and email and user_message:
            message = f"Thank you, {name}. Your message has been received."

    return render_template("contact.html", message=message)


if __name__ == "__main__":
    app.run(debug=True)
