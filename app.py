from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create")
def create():
    return render_template("create.html")

@app.route("/generate", methods=["POST"])
def generate():
    profile = {
        "name": request.form["name"],
        "bio": request.form["bio"],
        "image": request.form["image"]
    }
    return render_template("profile.html", profile=profile)

if __name__ == "__main__":
    app.run(debug=True)
