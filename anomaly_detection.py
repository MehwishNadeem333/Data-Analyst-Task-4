import pandas as pd
from sklearn.ensemble import IsolationForest

# Load dataset
data = pd.read_excel("internship_applications.xlsx")

# Select features
X = data[['Age',
          'GPA',
          'Applications_Per_Day',
          'Time_Between_Applications_Min',
          'Duplicate_Entry',
          'Fake_Email']]

# Train model
model = IsolationForest(
    contamination=0.3,
    random_state=42
)

model.fit(X)

# Predict anomalies
data['Prediction'] = model.predict(X)

# Convert predictions
data['Prediction'] = data['Prediction'].replace({1:0, -1:1})

print(data)

# Save results
data.to_excel("Anomaly_Output.xlsx", index=False)
from sklearn.cluster import KMeans

kmeans = KMeans(n_clusters=2, random_state=42)

data['Cluster'] = kmeans.fit_predict(X)

print(data[['Applicant_ID', 'Cluster']])
for i, row in data.iterrows():
    if row['Prediction'] == 1:
        print("ALERT: Suspicious application detected for Applicant", row['Applicant_ID'])