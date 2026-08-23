from flask import Flask, render_template, request, redirect, url_for, flash, Response, jsonify
from flask_login import LoginManager, login_user, current_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config
from models import db, User, WorkoutSession, DietHistory
from utils.diet_engine import calculate_bmr, generate_plan
from utils.trainer import AITrainer
import cv2
from sqlalchemy import func
from datetime import datetime

app = Flask(__name__)
app.config.from_object(Config)

# Initialize Extensions
db.init_app(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    # Modern SQLAlchemy 2.0 syntax
    return db.session.get(User, int(user_id))

# --- GLOBAL VARIABLES ---
trainer = None
active_exercise_name = "Freestyle" 

# Exercise Database with Working Images
# Exercise Database
# Exercise Database
EXERCISES = {
    'bicep_curl': {
        'title': 'Bicep Curls',
        'desc': 'Hold dumbbells. Curl upwards using biceps. Keep elbows still.',
        'img': 'https://images.unsplash.com/photo-1581009146145-b5ef050c2e1e?q=80&w=600&auto=format&fit=crop'
    },
    'squats': {
        'title': 'Squats',
        'desc': 'Feet shoulder-width apart. Lower hips back and down like sitting.',
        'img': 'https://images.pexels.com/photos/1552249/pexels-photo-1552249.jpeg'
    },
    'pushups': {
        'title': 'Pushups',
        'desc': 'Plank position. Lower chest to floor. Push back up.',
        'img': 'https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?q=80&w=600&auto=format&fit=crop'
    },
    # --- NEW EXERCISES (Fixed Images) ---
    'shoulder_press': {
        'title': 'Shoulder Press',
        'desc': 'Hold weights at shoulder height. Push up until arms are straight.',
        # Image: Man doing overhead press
        'img': 'https://images.unsplash.com/photo-1583454110551-21f2fa2afe61?q=80&w=600&auto=format&fit=crop'
    },
    'lunges': {
        'title': 'Lunges',
        'desc': 'Step forward with one leg and lower your hips until both knees are bent.',
        # Image: Woman doing a lunge
        'img': "https://images.pexels.com/photos/999257/pexels-photo-999257.jpeg"
    }
}
# --- SMART WORKOUT SCHEDULE DATABASE (LARGE) ---
WORKOUT_PLANS = {
    'Weight Loss': {
        'Monday': ['squats', 'pushups', 'lunges'],          # Full Body Burn
        'Tuesday': ['lunges', 'squats'],                    # Lower Body Focus
        'Wednesday': ['Rest Day'],
        'Thursday': ['pushups', 'shoulder_press'],          # Upper Body Focus
        'Friday': ['squats', 'lunges', 'bicep_curl'],       # Full Body Circuit
        'Saturday': ['pushups', 'squats'],                  # Active Recovery
        'Sunday': ['Rest Day']
    },
    'Muscle Gain': {
        'Monday': ['pushups', 'shoulder_press'],            # Push Day (Chest/Shoulders)
        'Tuesday': ['bicep_curl'],                          # Pull Day (Biceps)
        'Wednesday': ['squats', 'lunges'],                  # Leg Day
        'Thursday': ['Rest Day'],
        'Friday': ['pushups', 'shoulder_press'],            # Push Day 2
        'Saturday': ['bicep_curl', 'squats'],               # Arms & Legs
        'Sunday': ['Rest Day']
    },
    'Strength': {
        'Monday': ['squats', 'pushups'],                    # Heavy Compound
        'Tuesday': ['Rest Day'],
        'Wednesday': ['shoulder_press', 'lunges'],          # Heavy Compound
        'Thursday': ['Rest Day'],
        'Friday': ['squats', 'bicep_curl'],                 # Power Day
        'Saturday': ['Rest Day'],
        'Sunday': ['Rest Day']
    },
    'Endurance': {
        'Monday': ['squats', 'lunges', 'pushups'],          # High Volume
        'Tuesday': ['bicep_curl', 'shoulder_press'],        # High Volume
        'Wednesday': ['squats', 'lunges'],                  # Lower Volume
        'Thursday': ['pushups', 'shoulder_press'],          # Upper Volume
        'Friday': ['squats', 'lunges', 'pushups', 'bicep_curl'], # Total Body Gauntlet
        'Saturday': ['Rest Day'],
        'Sunday': ['Rest Day']
    },
    'Beginner': {
        'Monday': ['squats'],                               # Intro to Legs
        'Tuesday': ['pushups'],                             # Intro to Chest
        'Wednesday': ['Rest Day'],
        'Thursday': ['lunges'],                             # Intro to Balance
        'Friday': ['bicep_curl', 'shoulder_press'],         # Intro to Arms
        'Saturday': ['Rest Day'],
        'Sunday': ['Rest Day']
    }
}

# --- AUTH ROUTES ---

@app.route('/')
def home():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        if User.query.filter_by(email=request.form['email']).first():
            flash('Email already registered!', 'danger')
            return redirect(url_for('signup'))

        hashed_pw = generate_password_hash(request.form['password'])
        new_user = User(
            name=request.form['name'],
            email=request.form['email'],
            password=hashed_pw,
            age=int(request.form['age']),
            gender=request.form['gender'],
            height=float(request.form['height']),
            weight=float(request.form['weight']),
            goal=request.form['goal'],
            activity_level=request.form['activity'],
            preference=request.form['preference']
        )
        db.session.add(new_user)
        db.session.commit()
        flash('Account created! Please login.', 'success')
        return redirect(url_for('login'))
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(email=request.form['email']).first()
        if user and check_password_hash(user.password, request.form['password']):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Login failed. Check details.', 'danger')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# --- MAIN ROUTES ---

@app.route('/dashboard')
@login_required
def dashboard():
    bmr = calculate_bmr(current_user)
    bmi = round(current_user.weight / ((current_user.height/100)**2), 2)
    
    # 1. Fetch History (Last 5 workouts)
    recent_workouts = WorkoutSession.query.filter_by(user_id=current_user.id).order_by(WorkoutSession.date.desc()).limit(5).all()
    
    # 2. Fetch Chart Data (Group by Exercise Name)
    stats = db.session.query(
        WorkoutSession.exercise_name, 
        func.sum(WorkoutSession.reps)
    ).filter_by(user_id=current_user.id).group_by(WorkoutSession.exercise_name).all()
    
    # Separate data for Chart.js
    ex_names = [s[0] for s in stats]
    ex_values = [s[1] for s in stats]
    
    return render_template('dashboard.html', 
                           user=current_user, 
                           bmr=bmr, 
                           bmi=bmi, 
                           recent_workouts=recent_workouts,
                           ex_names=ex_names, 
                           ex_values=ex_values)

@app.route('/diet')
@login_required
def diet():
    target_cal = calculate_bmr(current_user)
    plan = generate_plan(current_user, target_cal)
    return render_template('diet.html', plan=plan, target_cal=target_cal)

# --- WORKOUT & AI ROUTES ---

@app.route('/workouts')
@login_required
def workout_menu():
    """Shows the selection menu."""
    return render_template('workout_plan.html', exercises=EXERCISES)

@app.route('/workout/<type_id>')
@login_required
def workout(type_id):
    """Initializes the AI trainer for a specific exercise."""
    if type_id not in EXERCISES:
        return redirect(url_for('workout_menu'))
    
    global trainer, active_exercise_name
    trainer = AITrainer()  # Reset the counter
    active_exercise_name = EXERCISES[type_id]['title'] # Set global name for saving
    
    exercise_info = EXERCISES[type_id]
    return render_template('workout.html', type_id=type_id, info=exercise_info)

@app.route('/get_status')
@login_required
def get_status():
    """API Endpoint: Returns current stats to the frontend JS (AJAX)."""
    global trainer
    if trainer:
        return jsonify({
            'reps': trainer.counter,
            'feedback': trainer.feedback,
            'stage': trainer.stage,
            'progress': int(trainer.progress)
        })
    return jsonify({'reps': 0, 'feedback': 'Waiting...', 'stage': '-', 'progress': 0})

def gen_frames(type_id):
    global trainer
    if trainer is None:
        trainer = AITrainer()

    # Try 0 first, then 1. Use DSHOW for Windows speed.
    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not camera.isOpened():
        print("Camera 0 failed, trying Camera 1")
        camera = cv2.VideoCapture(1, cv2.CAP_DSHOW)

    while True:
        success, frame = camera.read()
        if not success:
            break
        
        # --- FIX: FLIP THE FRAME (MIRROR MODE) ---
        frame = cv2.flip(frame, 1) 
        
        try:
            # AI Logic
            frame = trainer.process_frame(frame, exercise_type=type_id)
        except Exception as e:
            print(f"AI Error: {e}")
        
        try:
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        except Exception as e:
            pass
    
    camera.release()
    
@app.route('/video_feed/<type_id>')
@login_required
def video_feed(type_id):
    return Response(gen_frames(type_id), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/save_workout')
@login_required
def save_workout():
    """Saves the session to the database with Calorie Calculation."""
    global trainer, active_exercise_name
    
    if trainer:
        # 1. Define Calorie Burn Factors (Approx calories burned per rep for a 70kg person)
        # Source: Average METs converted to rep-based estimates
        burn_factors = {
            'Bicep Curls': 0.5,
            'Squats': 0.8,   # Harder, burns more
            'Pushups': 0.6,
            'Freestyle': 0.3
        }
        
        # 2. Get the specific factor for current exercise
        # If exercise name isn't found, default to 0.3
        burn_per_rep = burn_factors.get(active_exercise_name, 0.3)
        
        # 3. Adjust for User's Weight
        # Heavier people burn more energy doing the same movement.
        # Formula: (User Weight / Standard 70kg) * Burn Factor
        weight_factor = current_user.weight / 70.0
        
        # 4. Final Calculation
        total_calories = trainer.counter * burn_per_rep * weight_factor
        
        # 5. Save to Database
        session_entry = WorkoutSession(
            user_id=current_user.id, 
            exercise_name=active_exercise_name, 
            reps=trainer.counter,
            calories=round(total_calories, 2) # <--- Save the calculated value
        )
        db.session.add(session_entry)
        db.session.commit()
        
        flash(f'Saved {trainer.counter} reps. You burned {round(total_calories, 1)} kcal! 🔥', 'success')
    else:
        flash('Error: Trainer data not found.', 'danger')
        
    return redirect(url_for('dashboard'))

@app.route('/delete_workout/<int:id>')
@login_required
def delete_workout(id):
    workout = WorkoutSession.query.get_or_404(id)
    
    # Security Check: Ensure user owns this workout
    if workout.user_id == current_user.id:
        db.session.delete(workout)
        db.session.commit()
        flash('Workout deleted successfully.', 'info')
    else:
        flash('Permission denied.', 'danger')
        
    return redirect(url_for('dashboard'))

# --- DAILY PLAN ROUTE ---
@app.route('/daily_plan')
@login_required
def daily_plan():
    # 1. Calculate today's day (e.g., "Monday")
    today = datetime.now().strftime('%A')
    
    # 2. Get user's goal from the DB. Fallback to 'Beginner' if goal isn't in DB.
    user_goal = current_user.goal
    if user_goal not in WORKOUT_PLANS:
        user_goal = 'Beginner' 
        
    # 3. Fetch today's routine array (e.g., ['squats', 'pushups'])
    daily_routine = WORKOUT_PLANS[user_goal].get(today, ['Rest Day'])
    
    # 4. Map the routine keys to our actual EXERCISES dictionary data
    today_exercises = []
    is_rest_day = 'Rest Day' in daily_routine
    
    if not is_rest_day:
        for ex_key in daily_routine:
            if ex_key in EXERCISES:
                # We copy the dictionary so we don't accidentally overwrite the original
                data = EXERCISES[ex_key].copy()
                data['id'] = ex_key # Assign the ID so the HTML button knows where to link
                today_exercises.append(data)
            
    # 5. Send all this processed data to the frontend HTML
    return render_template('daily_plan.html', 
                           today=today, 
                           exercises=today_exercises, 
                           goal=user_goal,
                           is_rest_day=is_rest_day)


# --- START APP ---

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Create database tables
    app.run(debug=True)