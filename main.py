from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    button_python = request.form.get("button_python")
    button_discord = request.form.get("button_discord")
    button_html = request.form.get("button_html")
    button_db = request.form.get("button_db")

    email = request.form.get("email")
    comment = request.form.get("comment")
    feedback_message = ""

    if email and comment:
        feedback_message = "¡Gracias por tu mensaje!"

    return render_template(
        "index.html",
        button_python=button_python,
        button_discord=button_discord,
        button_html=button_html,
        button_db=button_db,
        feedback_message=feedback_message,
    )


if __name__ == "__main__":
    app.run()

