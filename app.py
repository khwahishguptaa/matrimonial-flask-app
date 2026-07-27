from flask import Flask, render_template, request, redirect, url_for
from forms import RegistrationForm
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "super_secret_key_123"

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Mango%40123456@localhost/matrimony'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120))
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    religion = db.Column(db.String(50), nullable=False)
    education = db.Column(db.String(100))
    occupation = db.Column(db.String(100))
    annual_income = db.Column(db.String(50))
    height = db.Column(db.Integer)
    marital_status = db.Column(db.String(50))
    hobbies = db.Column(db.String(200))
    about_me = db.Column(db.Text)
    photo = db.Column(db.String(500))

@app.route("/")
def home():
    return render_template("welcome.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        new_user = User(
            full_name=form.full_name.data,
            age=form.age.data,
            gender=form.gender.data,
            email=form.email.data,
            city=form.city.data,
            religion=form.religion.data,
            education=form.education.data,
            occupation=form.occupation.data,
            annual_income=form.annual_income.data,
            height=form.height.data,
            marital_status=form.marital_status.data,
            hobbies=form.hobbies.data,
            about_me=form.about_me.data,
            photo="https://claritycareconsulting.co.uk/wp-content/uploads/2023/05/Blank-Profile-Picture.jpg"
        )
        
     
        db.session.add(new_user)
        db.session.commit()
        
        return redirect(url_for('dashboard'))
    
    return render_template("register.html", form=form)
    
    

# Dashboard Direct Route
@app.route("/dashboard")
def dashboard():
    all_users=User.query.all()
    return render_template("/dashboard.html" , matches=all_users)

# Individual View Profile Route
@app.route("/profile/<int:user_id>")
def view_profile(user_id):
    
    user_data = User.query.get_or_404(user_id)
    
    return render_template("view_profile.html", user=user_data)

@app.route("/delete/<int:user_id>", methods=["POST"])
def delete_profile(user_id):
    user_to_delete = User.query.get_or_404(user_id)
    
   
    db.session.delete(user_to_delete)

    db.session.commit()
    
  
    return redirect(url_for('dashboard'))