from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Optional

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'  # Change in production

# --- Form Definition ---
class FeedbackForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(message="Name is required")])
    email = StringField("Email (optional)", validators=[Optional(), Email(message="Invalid email address")])
    message = TextAreaField(
        "Message",
        validators=[DataRequired(message="Message is required"), Length(min=10, message="Message must be at least 10 characters long")]
    )
    submit = SubmitField("Send Feedback")

# --- Route ---
@app.route("/", methods=["GET", "POST"])
def feedback():
    form = FeedbackForm()
    if form.validate_on_submit():
        flash("Thank you for your feedback!", "success")
        return redirect(url_for("feedback"))
    return render_template("feedback.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
