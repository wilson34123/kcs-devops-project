from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary storage for submitted service requests
reports = []

@app.route("/")
def home():
    return render_template("index.html", reports=reports)


@app.route("/submit", methods=["POST"])
def submit():
    report = {
        "category": request.form.get("category"),
        "location": request.form.get("location"),
        "description": request.form.get("description")
    }

    reports.append(report)
    return redirect(url_for("home"))


@app.route("/health")
def health():
    return {"status": "healthy", "service": "KCS"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)