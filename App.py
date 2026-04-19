from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/confirmpass", methods=["GET", "POST"])
def confirmpass():
    if request.method == "POST":
        password = request.form["password"]
        confirm = request.form["confirm"]

        if password == confirm:
            msg = "Parollar mos"
        else:
            msg = "Parollar mos emas"

        return render_template("result38.html", msg=msg)

    return render_template("index38.html")

if __name__ == "__main__":
    app.run(debug=True)
