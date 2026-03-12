from flask import *
from database import *
from public import public
# from user import user
from admin import admin
from doctor import doctor
from lab import lab
from pharmacy import pharmacy
from api import api

app=Flask(__name__)

app.secret_key="with_you"

app.register_blueprint(public)

app.register_blueprint(admin)

app.register_blueprint(doctor)

app.register_blueprint(lab)

app.register_blueprint(pharmacy)

# app.register_blueprint(user)

app.register_blueprint(api)

app.run(debug=True,port=5001,host="0.0.0.0")


