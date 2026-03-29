from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "secret123"  

FILE = "users.txt"

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        with open(FILE, "a") as f:
            f.write(f"{username},{password}\n")

        flash("Registration successful")
        return redirect(url_for("login"))

    return render_template("register.html")


# 🔐 Login Route
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        with open(FILE, "r") as f:
            users = f.readlines()

        for user in users:
            u, p = user.strip().split(",")

            if u == username and p == password:
                flash("Login Successful ✅")
                return redirect(url_for("login"))

        flash("Invalid Credentials ❌")

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)