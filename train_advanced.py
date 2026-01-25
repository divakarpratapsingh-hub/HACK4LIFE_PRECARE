import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

# 1. LOAD THE DATA (The "Textbook")
# This reads the 5000 scenarios you just generated
try:
    df = pd.read_csv('hospital_training_data.csv')
    print("✅ Successfully loaded 'hospital_training_data.csv'")
except FileNotFoundError:
    print("❌ Error: Could not find 'hospital_training_data.csv'. Did you run make_data.py?")
    exit()

# 2. SEPARATE QUESTIONS (Inputs) AND ANSWERS (Output)
# Inputs: Distance, Traffic, Beds, Vents, Specialist, Severity
features = ['distance_km', 'traffic_density', 'icu_beds', 'ventilators', 'specialist_present', 'patient_severity']
X = df[features]

# Output: The Score (0-100)
y = df['suitability_score']

# 3. SPLIT DATA
# We use 80% of data to train, and keep 20% hidden to test the AI later
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. TRAIN THE BRAIN (Random Forest)
print("🧠 Training the AI model... (This might take a second)")
model = RandomForestRegressor(n_estimators=200, max_depth=10, random_state=42)
model.fit(X_train, y_train)

# 5. TEST THE BRAIN
# We ask the AI to take the final exam (the 20% hidden data)
accuracy = model.score(X_test, y_test)
print(f"🎯 Model Accuracy Score: {accuracy * 100:.2f}%")

# 6. SAVE THE TRAINED MODEL
# This creates the .pkl file that your website will use
with open('advanced_hospital_ai.pkl', 'wb') as f:
    pickle.dump(model, f)

print("📂 Success! Saved AI brain as 'advanced_hospital_ai.pkl'")