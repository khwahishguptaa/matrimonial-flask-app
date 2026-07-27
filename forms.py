from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField , SelectMultipleField , IntegerField , TextAreaField, DecimalField , FileField
from wtforms.validators import DataRequired , Email , Length , NumberRange

class RegistrationForm(FlaskForm):

    full_name=StringField("Full Name" , validators=[DataRequired() , Length(min=3, max=50)])

    age=IntegerField("Age" , validators=[DataRequired(), NumberRange(min=18 , max=80)])

    gender=SelectField("Gender", choices=[ ("" , "--select gender--"),
        ("Male" , "Male"),
        ("Female" , "Female") ], validators=[DataRequired()])

    religion = SelectField(
        "Religion",
        choices=[
            ("", "-- Select Religion --"),
            ("Hindu", "Hindu"),
            ("Sikh", "Sikh"),
            ("Muslim", "Muslim"),
            ("Christian", "Christian"),
            ("Other", "Other")
        ],
        validators=[DataRequired()]
    )

    city = SelectField(
        "City",
        choices=[
             ("", "-- Select City --"),
        ("Amritsar", "Amritsar"),
        ("Barnala", "Barnala"),
        ("Bathinda", "Bathinda"),
        ("Faridkot", "Faridkot"),
        ("Fatehgarh Sahib", "Fatehgarh Sahib"),
        ("Fazilka", "Fazilka"),
        ("Ferozepur", "Ferozepur"),
        ("Gurdaspur", "Gurdaspur"),
        ("Hoshiarpur", "Hoshiarpur"),
        ("Jalandhar", "Jalandhar"),
        ("Kapurthala", "Kapurthala"),
        ("Ludhiana", "Ludhiana"),
        ("Malerkotla", "Malerkotla"),
        ("Mansa", "Mansa"),
        ("Moga", "Moga"),
        ("Mohali", "Mohali"),
        ("Muktsar", "Sri Muktsar Sahib"),
        ("Nawanshahr", "Shaheed Bhagat Singh Nagar"),
        ("Pathankot", "Pathankot"),
        ("Patiala", "Patiala"),
        ("Rupnagar", "Rupnagar"),
        ("Sangrur", "Sangrur"),
        ("Tarn Taran", "Tarn Taran")
        ],
        validators=[DataRequired()]
    )

    education = SelectField(
        "Education",
        choices=[
            ("", "-- Select Education --"),
            ("10th", "10th"),
            ("12th", "12th"),
            ("Diploma", "Diploma"),
            ("Graduate", "Graduate"),
            ("Post Graduate", "Post Graduate"),
            ("PhD", "PhD")
        ],
        validators=[DataRequired()]
    )

    occupation = StringField(
        "Occupation",
        validators=[
            DataRequired(),
            Length(max=50)
        ]
    )

    annual_income = DecimalField(
        "Annual Income (₹)",
        validators=[DataRequired()]
    )

    height = IntegerField(
        "Height (cm)",
        validators=[
            DataRequired(),
            NumberRange(min=120, max=230)
        ]
    )

    marital_status = SelectField(
        "Marital Status",
        choices=[
            ("", "-- Select --"),
            ("Single", "Single"),
            ("Divorced", "Divorced"),
            ("Widowed", "Widowed")
        ],
        validators=[DataRequired()]
    )

    hobbies = SelectMultipleField(
        "Hobbies",
        choices=[
            ("Reading", "Reading"),
            ("Traveling", "Traveling"),
            ("Music", "Music"),
            ("Cooking", "Cooking"),
            ("Sports", "Sports"),
            ("Photography", "Photography"),
            ("Movies", "Movies"),
            ("Gym", "Gym")
        ]
    )

    about_me = TextAreaField(
        "About Me",
        validators=[Length(max=500)]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=6)
        ]
    )

    photo = FileField("Upload Profile Photo" , validators=[DataRequired()])

    submit = SubmitField("Create Profile")

