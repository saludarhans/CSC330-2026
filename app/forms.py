from app import __init__
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired

#forms.py


class SearchForm(FlaskForm):
    searchQuery = StringField('Query', validators=[DataRequired()])
    submit = SubmitField('Search')

