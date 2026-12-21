from wtforms import StringField, TextAreaField
from flask_wtf import FlaskForm
from wtforms.validators import DataRequired

class FeedbackForm(FlaskForm):
    email = StringField(label="email_field", description="email")
    feedback = TextAreaField(label="feedback_field", validators=[DataRequired("Feedback cannot be left empty")])
    captcha = StringField(label="captcha_input", validators=[DataRequired("Captcha cannot be left empty")])