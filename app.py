from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import pandas as pd  # Use pandas to fix the "Feature Names" warning
import numpy as np

app = Flask(__name__)
CORS(app)

# --- STATE MANAGEMENT VARIABLES ---
# In a real app, use a database. For this demo, we use global dictionaries.
active_missions = {}      # { driver_id: mission_details }
hospital_notifications = {} # { hospital_id: [list of incoming drivers] }

# 1. LOAD THE ADVANCED BRAIN
try:
    with open('advanced_hospital_ai.pkl', 'rb') as f:
        model = pickle.load(f)
    print("✅ AI Brain Loaded Successfully!")
except FileNotFoundError:
    print("❌ Error: 'advanced_hospital_ai.pkl' not found.")
    exit()

@app.route('/predict_eta', methods=['POST'])
def predict_eta():
    data = request.json
    distance = float(data.get('distance', 5))
    
    # 2. PREPARE DATA AS DATAFRAME (Fixes the UserWarning)
    # Ensure these column names match exactly what you used in your training script
    feature_names = ['distance', 'traffic', 'icu_beds', 'ventilators', 'specialists', 'severity']
    
    # Simulating data as you did before
    live_data = [[distance, 5.5, 2, 1, 1, 3]]
    
    features_df = pd.DataFrame(live_data, columns=feature_names)
    
    # 3. ASK THE AI
    score = model.predict(features_df)[0]
    ai_eta_minutes = round(60 - (score / 2)) 

    return jsonify({
        'eta_minutes': max(5, ai_eta_minutes), # Ensure ETA isn't negative
        'ai_score': round(score, 2)
    })

# --- NEW: LOCK DRIVER & NOTIFY HOSPITAL ---
@app.route('/accept_mission', methods=['POST'])
def accept_mission():
    data = request.json
    driver_id = data.get('driver_id')
    hospital_name = data.get('hospital_name')
    
    # Check if driver is already busy
    if driver_id in active_missions:
        return jsonify({'status': 'denied', 'message': 'Driver already on a ride!'}), 400

    # Create the mission
    mission = {
        'driver_id': driver_id,
        'hospital': hospital_name,
        'status': 'In Transit',
        'patient_type': 'Emergency'
    }
    
    # Update State
    active_missions[driver_id] = mission
    
    if hospital_name not in hospital_notifications:
        hospital_notifications[hospital_name] = []
    hospital_notifications[hospital_name].append(mission)
    
    print(f"🚨 Notification sent to {hospital_name}: Ambulance {driver_id} is coming!")
    return jsonify({'status': 'success', 'message': 'Mission locked and hospital notified.'})

# --- NEW: HOSPITAL DASHBOARD ENDPOINT ---
@app.route('/get_hospital_updates/<hospital_name>', methods=['GET'])
def get_updates(hospital_name):
    # This is what the hospital.html will call every 3 seconds
    arrivals = hospital_notifications.get(hospital_name, [])
    return jsonify({'incoming': arrivals})

# --- NEW: COMPLETE MISSION (Unlocks Driver) ---
@app.route('/complete_mission', methods=['POST'])
def complete_mission():
    driver_id = request.json.get('driver_id')
    if driver_id in active_missions:
        mission = active_missions.pop(driver_id)
        # Remove from hospital list too
        h_name = mission['hospital']
        hospital_notifications[h_name] = [m for m in hospital_notifications[h_name] if m['driver_id'] != driver_id]
        return jsonify({'status': 'success', 'message': 'Driver is now free.'})
    return jsonify({'status': 'error', 'message': 'No active mission found.'}), 404

if __name__ == '__main__':
    app.run(port=5000, debug=True)