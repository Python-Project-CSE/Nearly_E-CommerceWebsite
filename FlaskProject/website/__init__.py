from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager  #To keep track of who has logged in and also access tokens

db=SQLAlchemy()
DB_NAME='database.sqlite3'

def create_database():
    db.create_all()
    print("Database Created")

def create_app():   #initialize flask application
    app=Flask(__name__)
    app.config['SECRET_KEY']= 'nfeliifodashuihjfkd'        #secret key or config variable
    app.config['SQLALCHEMY_DATABASE_URI']=f'sqlite:///{DB_NAME}'  #secret key or config variable for database

    db.init_app(app) #initialize database


    @app.errorhandler(404)
    def page_not_found(error):
        return render_template('404.html')  #if somebody tries to access unavailable URL then they will get error page

    login_manager=LoginManager() #login manager function
    login_manager.init_app(app) #Initializing Login Manager
    login_manager.login_view='auth.login'  #Where Login View is Located

    @login_manager.user_loader
    def load_user(id):
        return Customer.query.get(int(id)) #User Loader Retrieves User Information based on Primary Key

    from .views import views
    from .admin import admin   #importing blueprint
    from .auth import auth
    from .models import Customer, Cart, Product, Order

    #registering blueprint
    app.register_blueprint(views, url_prefix='/')   #localhost:3000/about-us
    app.register_blueprint(auth,url_prefix='/') #localhost:3000/auth/change-password
    app.register_blueprint(admin,url_prefix='/')    #localhost:3000/


    # with app.app_context():  #Using context manager
    #     create_database()

    return app