from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, RadioField, SubmitField
from wtforms.validators import DataRequired, Email

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'

# --- Form Definition ---
class BugReportForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(message="Name is required")])
    email = StringField("Email", validators=[DataRequired(), Email(message="Invalid email address")])
    description = TextAreaField("Bug Description", validators=[DataRequired(message="Bug description is required")])
    severity = RadioField(
        "Severity",
        choices=[("low", "Low"), ("medium", "Medium"), ("high", "High")],
        validators=[DataRequired(message="Please select a severity level")]
    )
    submit = SubmitField("Submit Report")

# --- Route ---
@app.route("/", methods=["GET", "POST"])
def bug_report():
    form = BugReportForm()
    if form.validate_on_submit():
        if form.severity.data == "low":
            flash("Bug report submitted! We'll review it soon.", "info")
        elif form.severity.data == "medium":
            flash("Bug report submitted! This will be prioritized.", "warning")
        else:  # high severity
            flash("Bug report submitted! Urgent attention required!", "danger")
        return redirect(url_for("bug_report"))
    return render_template("bug_report.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
