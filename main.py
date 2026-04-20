from flask import Flask, session, render_template, request, redirect


app = Flask(__name__, template_folder="templates")
app.secret_key = "anystjasd123"

@app.route("/")
def root():
    return render_template("home.html")


if __name__ == "__main__":
    app.run(debug=True)
