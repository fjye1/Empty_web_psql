import enum
from sqlalchemy import Enum
from app.extensions import db
from datetime import datetime
from datetime import date
from flask_login import UserMixin


@property
def created_by_name(self):
    if self.created_by and self.created_by.staff:
        return self.created_by.staff.name
    return "Unknown"

# ------------------
# User
# ------------------
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    password = db.Column(db.String(200), nullable=False)
    # Determines privilege level
    role = db.Column(db.Integer)

    # Inherit from both db.Model and UserMixin





