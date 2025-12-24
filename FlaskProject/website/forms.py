#User Authentication
#Sign-in and  Sign-up Forms
#Using Flask Forms

from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, FloatField, PasswordField, EmailField, BooleanField, SubmitField,SelectField
from wtforms.validators import DataRequired, length, NumberRange
from flask_wtf.file import FileRequired, FileField

class SignUpForm(FlaskForm):
    email=EmailField('Email', validators=[DataRequired()])
    username=StringField('Username', validators=[DataRequired(), length(min=4)])
    password1=PasswordField('Enter your Password', validators=[DataRequired(),length(min=8)])
    password2=PasswordField('Confirm your Password', validators=[DataRequired(),length(min=8)])
    submit=SubmitField('Sign Up')

class LoginForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password1 = PasswordField('Enter your Password', validators=[DataRequired(), length(min=8)])
    submit = SubmitField('Log In')

class PasswordChangeForm(FlaskForm):
    current_password = PasswordField('Current Password', validators=[DataRequired(), length(min=8)])
    new_password = PasswordField('New Password', validators=[DataRequired(),length(min=8)])
    confirm_new_password = PasswordField('Confirm New Password', validators=[DataRequired(), length(min=8)])
    change_password = SubmitField('Change Password')

class ShopItemsForm(FlaskForm):
    product_name=StringField('Name of Product', validators=[DataRequired()])
    current_price=FloatField('Current Price', validators=[DataRequired()])
    previous_price=FloatField('Previous Price', validators=[DataRequired()])
    in_stock=IntegerField('Availability', validators=[DataRequired(), NumberRange(min=0)])
    product_picture=FileField('Product Picture', validators=[FileRequired()])
    flash_sale = BooleanField('Flash Sale')

    add_product = SubmitField('Add Product')
    update_product = SubmitField('Update Product')

    ######Creating Order Form######

class OrderForm(FlaskForm):
    order_status=SelectField('Order Status',choices=[('Pending','Pending'),('Accepted','Accepted'),('Out for Delivery','Out for Delivery'),('Delivered','Delivered'), ('Cancelled','Cancelled')])
    update=SubmitField('Update Status')
 
    def hello():
        pass
