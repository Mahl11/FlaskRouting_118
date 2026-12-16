from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        if not username or not password:
            return render_template("login.html", error="Username dan password wajib diisi.")
        return redirect(url_for("success", name=username))

    return render_template("login.html")


@app.route("/success/<name>")
def success(name):
    return render_template("login.html", message=f"Selamat datang, {name}!")


if __name__ == "__main__":
    app.run(debug=True)
