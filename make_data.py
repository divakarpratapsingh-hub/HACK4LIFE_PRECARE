import pandas as pd
import numpy as np

# 1. SETUP: We will generate 5000 fake emergency scenarios
np.random.seed(42)
n_samples = 5000

# 2. GENERATE RANDOM INPUTS
data = {
    'distance_km': np.random.uniform(1, 25, n_samples),       # 1km to 25km away
    'traffic_density': np.random.uniform(1, 10, n_samples),   # 1 (Clear) to 10 (Jam)
    'icu_beds': np.random.randint(0, 10, n_samples),          # 0 to 10 beds available
    'ventilators': np.random.randint(0, 5, n_samples),        # 0 to 5 vents available
    'specialist_present': np.random.randint(0, 2, n_samples), # 0 = No, 1 = Yes
    'patient_severity': np.random.randint(1, 4, n_samples)    # 1=Minor, 2=Serious, 3=Critical
}

df = pd.DataFrame(data)

# 3. DEFINE THE "GROUND TRUTH" LOGIC (The Rules of the Game)
# We calculate a "Suitability Score" (0 to 100). Higher is better.

def calculate_score(row):
    score = 100
    
    # Rule A: Distance hurts the score (longer travel = bad)
    # Heavy traffic makes distance worse
    travel_penalty = (row['distance_km'] * 1.5) + (row['traffic_density'] * 2)
    score -= travel_penalty

    # Rule B: CRITICAL PATIENTS (Severity 3)
    if row['patient_severity'] == 3:
        # If no ICU beds, massive penalty (Hospital is useless)
        if row['icu_beds'] == 0:
            score -= 50
        # If no Ventilator, massive penalty
        if row['ventilators'] == 0:
            score -= 40
        # If no Specialist, penalty
        if row['specialist_present'] == 0:
            score -= 20
            
    # Rule C: SERIOUS PATIENTS (Severity 2)
    elif row['patient_severity'] == 2:
        if row['icu_beds'] == 0:
            score -= 30
        if row['specialist_present'] == 0:
            score -= 10

    # Rule D: Add noise (Real life is messy)
    score += np.random.normal(0, 2)
    
    # Clamp score between 0 and 100
    return max(0, min(100, score))

# Apply the logic to generate labels
df['suitability_score'] = df.apply(calculate_score, axis=1)

# 4. SAVE TO CSV
df.to_csv('hospital_training_data.csv', index=False)
print("✅ Database Generated: 'hospital_training_data.csv' with 5000 records.")
print(df.head())