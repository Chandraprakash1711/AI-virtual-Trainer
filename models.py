from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)
    
    # Physical Stats
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    height = db.Column(db.Float, nullable=False) # cm
    weight = db.Column(db.Float, nullable=False) # kg
    goal = db.Column(db.String(50), nullable=False) # 'loss', 'maintain', 'gain'
    activity_level = db.Column(db.String(50), nullable=False)
    preference = db.Column(db.String(20), default='Veg') # Veg/Non-Veg

    # Tracking
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class WorkoutSession(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    exercise_name = db.Column(db.String(100))
    reps = db.Column(db.Integer)
    calories = db.Column(db.Float)  # <--- NEW COLUMN
    date = db.Column(db.DateTime, default=datetime.utcnow)

class DietHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    plan_data = db.Column(db.Text) # Storing JSON string of the plan
    date = db.Column(db.DateTime, default=datetime.utcnow)