from flask import Flask, render_template, request

app = Flask(__name__)

FLAG = "FLAG{url_master}"

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/stage1")
def stage1():
    code = request.args.get("code")

    if code == "2026":
        return render_template("flag.html", flag=FLAG)

    return render_template("stage1.html")


if __name__ == "__main__":
    app.run(debug=True)