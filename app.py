from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)

class NGO(db.Model):
    __tablename__ = 'ngo'
    id = db.Column(db.Integer, primary_key=True)   
    name = db.Column(db.String(100), nullable=False)
    pincode = db.Column(db.String(6), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    phone_number = db.Column(db.String(15), unique=True, nullable=False)

    users = db.relationship('User', backref='ngo', lazy=True)


class User(db.Model):
    __tablename__ = 'user'
    phone_number = db.Column(db.String(10), primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    address = db.Column(db.String(500), nullable=False)
    food_amount = db.Column(db.Integer, nullable=False)
    type_of_food = db.Column(db.String(200), nullable=False)

    pincode = db.Column(db.String(6), nullable=False)  

with app.app_context():
    db.create_all()
    if not NGO.query.first(): 
        ngo1 = NGO(name="Food Bank", pincode="751001", phone_number="9876543210", email="foodbank@gmail.com")
        ngo2 = NGO(name="Helping Hands", pincode="751002", phone_number="9876500000", email="helpinghands@gmail.com")
        db.session.add_all([ngo1, ngo2])
        db.session.commit()

@app.route('/', methods=['GET', 'POST'])
def index():
    message = None
    if request.method == 'POST':
                first_name = request.form["first_name"]
                last_name = request.form["last_name"]
                phone=request.form['phone'] 
                email=request.form['email']
                address=request.form['address']
                food_amount = int(request.form['food_amount'])
                type_of_food = request.form['type_of_food']
                pincode=request.form['pincode']

                org_count = NGO.query.filter_by(pincode=pincode).count()

                if org_count > 0:
                        user = User(
                        phone_number=phone,
                        first_name=first_name,
                        last_name=last_name,
                        email=email,
                        address=address,
                        food_amount= food_amount,
                        type_of_food= type_of_food,
                        pincode=pincode)


                        db.session.add(user)
                        db.session.commit()
                        message = f"User added! There are {org_count} organisations in your area."
                else:
                    message = "Sorry, no organisations exist in your area yet."

    return render_template("index.html", message=message)

if __name__=="__main__":
    with app.app_context():
         db.create_all()
    app.run(debug=True)



