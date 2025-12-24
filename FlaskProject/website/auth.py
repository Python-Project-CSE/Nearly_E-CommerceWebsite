from flask import Blueprint, render_template, flash, redirect
from werkzeug.utils import redirect
from .forms import LoginForm, SignUpForm, PasswordChangeForm
from .models import Customer  #Importing Customer to add new Customer after Sign Up
from . import db  #Importing database from init file
from flask_login import login_user, login_required,logout_user  # To login user if credentials entered are correct

auth = Blueprint('auth',__name__)

####################Log In Page Handling ##################

@auth.route('/login', methods=['GET','POST'])
def login():
    form=LoginForm()
    if form.validate_on_submit():
        email=form.email.data
        password=form.password1.data

        customer=Customer.query.filter_by(email=email).first()  #Checking if customer already exists

        if customer:
            if customer.verify_password(password):
                login_user(customer)
                return redirect('/')
            else:
                flash('Incorrect Email of Password')


    return  render_template('login.html',form=form)

    ####################Log In Page Handling Done##################

    ####################Sign Up Page Handling##################

@auth.route('/sign-up', methods=['GET','POST'])
def sign_up():
    form=SignUpForm()
    #Method to validata user data
    if form.validate_on_submit():  # Collect User Request for Validation
        email=form.email.data
        username=form.username.data
        password1=form.password1.data
        password2=form.password2.data

        if password1 == password2:
            new_customer=Customer()
            new_customer.email=email
            new_customer.username=username
            new_customer.password=password2

            try:
                db.session.add(new_customer)
                db.session.commit()
                flash('Account Created Successfully. You an now Login')
                return redirect('/login')
            except Exception as e:
                print(e)
                flash('Account Not Created!, Email Already exists')

            form.email.data=''
            form.username.data=''
            form.password1.data = ''
            form.password2.data = ''

    return render_template('signup.html', form=form)

    ####################Sign Up Page Handling Done##################

    ####################Log Out Page Handling##################

@auth.route('/logout',methods=['GET','POST'])
@login_required
def log_out():
    logout_user()
    return redirect('/')

    ####################Log Out Page Handling Done ##################

    ####################Profile Route Handling##################
@auth.route('/profile/<int:customer_id>')  #Dynamic URL Profile for every user
@login_required
def profile_view(customer_id):
    customer=Customer.query.get(customer_id)
    return render_template('profile.html',customer=customer)

    ####################Profile Route Handling Done##################

    ####################Change Password Route Handling##################

@auth.route('/change-password/<int:customer_id>',methods=['GET','POST'])
@login_required
def change_password(customer_id):
    form=PasswordChangeForm()
    customer = Customer.query.get(customer_id)
    if form.validate_on_submit():
        current_password=form.current_password.data
        new_password=form.new_password.data
        confirm_new_password=form.confirm_new_password.data


        if customer.verify_password(current_password):
            if new_password == confirm_new_password:
                customer.password = confirm_new_password
                db.session.commit()
                flash('Password has been updated')
                return redirect(f'/profile/{customer.id}')
        else:
            flash('Current Password is incorrect')



    return render_template('change_password.html',form=form)