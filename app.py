"""
AI-Based Early Disease Detection in Livestock
Flask Backend Application

Author: Livestock Disease Detection Team    
Description: Backend API for animal health monitoring using Isolation Forest
"""

from flask import Flask, render_template, jsonify, request, redirect, url_for, flash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from sklearn.ensemble import IsolationForest
import pandas as pd
import numpy as np
import pickle
import os
from datetime import datetime

# User class for Flask-Login
class User(UserMixin):
    def __init__(self, id, username, password):
        self.id = id
        self.username = username
        self.password = password

# In-memory user storage (for demo)
users = {}

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change in production

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return users.get(int(user_id))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = next((u for u in users.values() if u.username == username and u.password == password), None)
        if user:
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Invalid credentials')
    return render_template('login.html')

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']
    if username in [u.username for u in users.values()]:
        flash('Username already exists')
        return redirect(url_for('login'))
    user_id = len(users) + 1
    users[user_id] = User(user_id, username, password)
    login_user(users[user_id])
    return redirect(url_for('dashboard'))

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# Configuration
DATA_PATH = 'data/sensor_data.csv'
MODEL_PATH = 'models/isolation_forest_model.pkl'
SCALER_PATH = 'models/scaler.pkl'

# Health thresholds (configurable)
HR_LOWER = 60        # lower bound for heart rate (bpm)
HR_UPPER = 100       # upper bound for heart rate (bpm)
TEMP_LOWER = 37.0    # lower bound for temperature (°C)
TEMP_UPPER = 39.5    # upper bound for temperature (°C)
MOVEMENT_LOWER = 20  # lower bound for movement (steps/min)
MOVEMENT_UPPER = 80  # upper bound for movement (steps/min)

# Forced at-risk animal IDs (for manual override)
FORCED_RISK_IDS = []

# Forced healthy animal IDs (override to healthy)
FORCED_HEALTHY_IDS = ['COW004', 'COW044', 'COW033', 'COW013', 'COW043', 'COW028', 'COW003', 'COW023', 'COW038', 'COW008']

# Global variables
df = None
model = None
animals_data = None
health_indices = None


def calculate_health_index(row):
    """
    Calculate Health Index for an animal based on sensor readings.
    
    Formula: Health Index = 0.4*heart_rate + 0.35*temperature + 0.25*movement
    
    Normalized values are used (0-1 scale):
    - heart_rate: normalized to 0-1 (baseline: 60-100 bpm)
    - temperature: normalized to 0-1 (baseline: 38-39.5°C)
    - movement: normalized to 0-1 (baseline: 0-100 steps/min)
    """
    # Normalize values to 0-1 scale
    heart_rate_normalized = min(max((row['heart_rate'] - 60) / 40, 0), 1)
    temperature_normalized = min(max((row['temperature'] - 37) / 3, 0), 1)
    movement_normalized = min(max(row['movement'] / 100, 0), 1)
    
    # Calculate weighted health index
    health_index = (0.4 * heart_rate_normalized + 
                   0.35 * temperature_normalized + 
                   0.25 * movement_normalized)
    
    return health_index


def load_data():
    """Load sensor data from CSV file."""
    global df
    if not os.path.exists(DATA_PATH):
        print(f"Error: {DATA_PATH} not found!")
        return False
    
    df = pd.read_csv(DATA_PATH)
    print(f"✓ Loaded {len(df)} sensor records")
    return True


def train_model():
    """
    Train Isolation Forest on health indices.
    
    Isolation Forest uses random forests to identify anomalies.
    Animals with health_index > 0.7 are marked as ABNORMAL.
    """
    global model, health_indices, animals_data
    
    if df is None or df.empty:
        print("Error: No data to train model")
        return False
    
    # Calculate health index for each record
    df['health_index'] = df.apply(calculate_health_index, axis=1)
    
    # Prepare data for training
    X = df[['health_index']].values
    
    # Train Isolation Forest
    # contamination: expected proportion of anomalies (5%)
    model = IsolationForest(contamination=0.05, random_state=42)
    df['anomaly'] = model.fit_predict(X)
    
    # Convert anomaly labels: -1 (anomaly) -> 1 (abnormal), 1 (normal) -> 0 (normal)
    df['is_abnormal'] = (df['anomaly'] == -1).astype(int)
    
    # Group by animal and get latest readings
    animals_data = df.groupby('animal_id').tail(1).reset_index(drop=True)
    animals_data = animals_data.sort_values('health_index', ascending=False)
    
    # Save model
    os.makedirs('models', exist_ok=True)
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(model, f)
    
    print(f"✓ Model trained on {len(df)} records")
    print(f"✓ Detected {df['is_abnormal'].sum()} abnormal animals")
    
    return True


@app.route('/')
@login_required
def dashboard():
    """Render main dashboard."""
    return render_template('index.html')


@app.route('/api/animals', methods=['GET'])
def get_animals():
    """
    API endpoint to get all animals with health status.
    
    Response format:
    {
        "animals": [
            {
                "animal_id": "COW001",
                "heart_rate": 85,
                "temperature": 38.5,
                "movement": 45,
                "health_index": 0.65,
                "status": "Normal",
                "alert": false,
                "timestamp": "2025-01-19 10:30:00"
            },
            ...
        ],
        "stats": {
            "total_animals": 50,
            "abnormal_count": 3,
            "normal_count": 47,
            "average_health_index": 0.52
        }
    }
    """
    if animals_data is None:
        return jsonify({"error": "Model not trained"}), 400
    
    animals_list = []
    for idx, row in animals_data.iterrows():
        # detect threshold violations
        threshold_violation = (
            float(row['heart_rate']) < HR_LOWER or
            float(row['heart_rate']) > HR_UPPER or
            float(row['temperature']) < TEMP_LOWER or
            float(row['temperature']) > TEMP_UPPER or
            float(row['movement']) < MOVEMENT_LOWER or
            float(row['movement']) > MOVEMENT_UPPER
        )

        model_abnormal = bool(row['is_abnormal'])
        forced_risk = row['animal_id'] in FORCED_RISK_IDS
        combined_alert = model_abnormal or threshold_violation or forced_risk
        
        # Override to healthy if in forced healthy list
        if row['animal_id'] in FORCED_HEALTHY_IDS:
            combined_alert = False

        animals_list.append({
            'animal_id': row['animal_id'],
            'heart_rate': float(row['heart_rate']),
            'temperature': float(row['temperature']),
            'movement': float(row['movement']),
            'health_index': float(round(row['health_index'], 3)),
            'status': 'Abnormal' if model_abnormal else 'Normal',
            'model_alert': model_abnormal,
            'threshold_violation': bool(threshold_violation),
            'forced_risk': forced_risk,
            'forced_healthy': row['animal_id'] in FORCED_HEALTHY_IDS,
            'alert': bool(combined_alert),
            'timestamp': row['timestamp']
        })

    total = len(animals_list)
    abnormal_count = int(sum(1 for a in animals_list if a['alert']))
    normal_count = total - abnormal_count

    stats = {
        'total_animals': total,
        'abnormal_count': abnormal_count,
        'normal_count': normal_count,
        'average_health_index': float(round(animals_data['health_index'].mean(), 3)),
        'thresholds': {
            'heart_rate': {'lower': HR_LOWER, 'upper': HR_UPPER},
            'temperature': {'lower': TEMP_LOWER, 'upper': TEMP_UPPER},
            'movement': {'lower': MOVEMENT_LOWER, 'upper': MOVEMENT_UPPER}
        }
    }

    return jsonify({
        'animals': animals_list,
        'stats': stats
    })


@app.route('/api/animal/<animal_id>', methods=['GET'])
def get_animal_detail(animal_id):
    """Get detailed health history for a specific animal."""
    if df is None or df.empty:
        return jsonify({"error": "No data available"}), 400
    
    animal_records = df[df['animal_id'] == animal_id].sort_values('timestamp')
    
    if animal_records.empty:
        return jsonify({"error": f"Animal {animal_id} not found"}), 404
    
    records = []
    for idx, row in animal_records.iterrows():
        records.append({
            'timestamp': row['timestamp'],
            'heart_rate': float(row['heart_rate']),
            'temperature': float(row['temperature']),
            'movement': float(row['movement']),
            'health_index': float(round(row['health_index'], 3)),
            'is_abnormal': bool(row['is_abnormal'])
        })
    
    return jsonify({
        'animal_id': animal_id,
        'records': records,
        'total_readings': len(records)
    })


@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get overall system statistics."""
    if df is None or df.empty:
        return jsonify({"error": "No data available"}), 400
    
    stats = {
        'total_readings': len(df),
        'total_unique_animals': len(df['animal_id'].unique()),
        'abnormal_readings': int(df['is_abnormal'].sum()),
        'abnormal_percentage': float(round(df['is_abnormal'].sum() / len(df) * 100, 2)),
        'avg_health_index': float(round(df['health_index'].mean(), 3)),
        'min_health_index': float(round(df['health_index'].min(), 3)),
        'max_health_index': float(round(df['health_index'].max(), 3)),
        'avg_heart_rate': float(round(df['heart_rate'].mean(), 2)),
        'avg_temperature': float(round(df['temperature'].mean(), 2)),
        'avg_movement': float(round(df['movement'].mean(), 2))
    }
    
    return jsonify(stats)


@app.route('/api/train', methods=['POST'])
def train():
    """Train the model on current data."""
    try:
        if load_data() and train_model():
            return jsonify({'message': 'Model trained successfully'}), 200
        else:
            return jsonify({'error': 'Failed to train model'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    print("=" * 60)
    print("AI-Based Early Disease Detection in Livestock")
    print("=" * 60)
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Starting application...")
    
    # Initialize application
    if load_data() and train_model():
        print("\n✓ Application ready!")
        print("\nStarting Flask server on http://localhost:5000")
        print("Dashboard: http://localhost:5000/")
        print("\nPress Ctrl+C to stop\n")
        app.run(debug=True, host='localhost', port=5000)
    else:
        print("✗ Failed to initialize application")
