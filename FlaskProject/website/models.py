#First we need to initialize a database for creating a table

from . import db                   #importing database
from flask_login import UserMixin  #For user identification
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash  #To generate password hash

class Customer(db.Model, UserMixin):
    id=db.Column(db.Integer, primary_key=True)
    email=db.Column(db.String(100), unique=True)
    username=db.Column(db.String(100), unique=True)
    password_hash=db.Column(db.String(100))
    date_joined=db.Column(db.DateTime(100), default=datetime.utcnow())

    cart_items = db.relationship('Cart', backref=db.backref('customer', lazy=True))  #Setting up relationship between cart and customer tables
    orders = db.relationship('Order', backref=db.backref('customer', lazy=True))  #Setting up relationship between order and customer tables

    @property
    def password(self):
        raise AttributeError('Password not a readable Attribute')


    @password.setter
    def password(self,password):
        self.password_hash= generate_password_hash(password=password)

    def verify_password(self,password):
        return check_password_hash(self.password_hash, password=password)


    def __str__(self):
        return '<Customer %r>' % Customer.id # print(customer1) Customer 1

    #######################Product Table begins#############################

class Product(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    product_name = db.Column(db.String(100), nullable=False)
    current_price = db.Column(db.Float, nullable=False)
    previous_price = db.Column(db.Float, nullable=False)
    in_stock = db.Column(db.Integer, nullable=False)
    product_picture = db.Column(db.String(1000), nullable=False)
    flash_sale= db.Column(db.Boolean, default=False)
    date_added=db.Column(db.DateTime, default=datetime.utcnow())

    carts = db.relationship('Cart', backref=db.backref('product', lazy=True))  #Setting up relationship between Cart and Product tables
    orders = db.relationship('Order', backref=db.backref('product', lazy=True))  #Setting up relationship between Order and Product tables

    def __str__(self):   #String func to return humanreadable name of product
        return '<Product %r>' % self.product_name

    ####################Cart Table Begins##################

class Cart(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    quantity=db.Column(db.Integer, nullable=False,default=1)

    customer_link=db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=False)  #Access customer Info from  cart table lazy parameter is associated with sql
    product_link=db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)    #Access Product Info from  cart table

    def __str__(self):  #For displaying Cart items
        return '<Cart %r>' % self.id

    #####################Order Table Begins########################

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(100), nullable=False)
    payment_id = db.Column(db.String(1000), nullable=False)

    customer_link = db.Column(db.Integer, db.ForeignKey('customer.id'),
                              nullable=False)  # Access Customer table from order table
    product_link= db.Column(db.Integer, db.ForeignKey('product.id'),
                              nullable=False)  # Access Product table from order table

    def __str__(self):  #To display Order Status
        return '<Order %r>' % self.id




