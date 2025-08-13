from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'  # Change for production

# --- Product Review Form ---
class ProductReviewForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(message="Name is required")])
    email = StringField("Email", validators=[DataRequired(), Email(message="Invalid email address")])
    rating = IntegerField("Rating (1-5)", validators=[
        DataRequired(message="Rating is required"),
        NumberRange(min=1, max=5, message="Rating must be between 1 and 5")
    ])
    review_message = TextAreaField("Review Message", validators=[
        DataRequired(message="Review message is required")
    ])
    submit = SubmitField("Submit Review")

@app.route("/", methods=["GET", "POST"])
def review():
    form = ProductReviewForm()
    if form.validate_on_submit():
        flash(f"Thank you {form.name.data}! Your review has been submitted.", "success")
        return redirect(url_for("review"))
    return render_template("review.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
