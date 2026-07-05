from flask import Flask, render_template, request, redirect
app = Flask(__name__)
@app.route('/', methods=["GET", "POST"])
def index():
    button_python = False
    button_telegram = False
    button_html = False
    button_db = False
    if request.method == "POST":
        if "button_python" in request.form:
            button_python = True
        if "button_telegram" in request.form:
            button_telegram = True
        if "button_html" in request.form:
            button_html = True
        if "button_db" in request.form:
            button_db = True
        if "email" in request.form and "text" in request.form:
            email = request.form.get("email")
            text = request.form.get("text")
    return render_template(
        'index.html',
        button_python=button_python,
        button_telegram=button_telegram,
        button_html=button_html,
        button_db=button_db
    )
if __name__ == "__main__":
    app.run(debug=True)