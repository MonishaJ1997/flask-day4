from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'  # Change in production

# --- Contact Us Form ---
class ContactForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(message="Name is required")])
    email = StringField("Email", validators=[DataRequired(), Email(message="Invalid email address")])
    subject = StringField("Subject", validators=[DataRequired(message="Subject is required")])
    message = TextAreaField(
        "Message",
        validators=[DataRequired(message="Message is required"), Length(min=20, message="Message must be at least 20 characters long")]
    )
    submit = SubmitField("Send Message")

# --- Route ---
@app.route("/", methods=["GET", "POST"])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        flash("Your message has been sent successfully! We'll get back to you soon.", "success")
        return redirect(url_for("contact"))
    return render_template("contact.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
