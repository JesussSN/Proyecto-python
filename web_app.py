from flask import Flask, render_template, request, flash
from markupsafe import Markup, escape

from form_logic import ContactData, ContactProcessor

app = Flask(__name__)
app.secret_key = "cambiar_por_una_clave_segura"

@app.template_filter("nl2br")
def nl2br(value: str) -> Markup:
    escaped = escape(value)
    return Markup(escaped.replace("\n", "<br>"))

@app.route("/", methods=["GET", "POST"])
def contact_form():
    summary = None
    name = ""
    email = ""
    age = ""
    monthly_salary = ""
    message = ""

    if request.method == "POST":
        name = request.form.get("name", "")
        email = request.form.get("email", "")
        age = request.form.get("age", "")
        monthly_salary = request.form.get("monthly_salary", "")
        message = request.form.get("message", "")

        contact = ContactData(
            name=name,
            email=email,
            age=age,
            monthly_salary=monthly_salary,
            message=message,
        )
        processor = ContactProcessor(contact)
        errors = processor.validate()

        if errors:
            for error in errors:
                flash(error, "warning")
        else:
            summary = processor.summary()
            flash("Formulario enviado con éxito.", "success")
            name = ""
            email = ""
            age = ""
            monthly_salary = ""
            message = ""

    return render_template(
        "form.html",
        summary=summary,
        name=name,
        email=email,
        age=age,
        monthly_salary=monthly_salary,
        message=message,
    )

if __name__ == "__main__":
    app.run(debug=True, port=5000)
