import csv
import random

# Options
diseases = ["Fever", "Covid", "Diabetes", "Heart", "Asthma"]
feedbacks = [
    "Good service",
    "Excellent treatment",
    "Long waiting time",
    "Bad experience",
    "Very satisfied",
    "Average service",
    "Quick recovery",
    "Helpful staff",
    "Poor facilities",
    "Friendly nurses"
]

# Create CSV
with open("patients.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow([
        "PatientID", "Age", "Gender", "Disease",
        "WaitingTime", "Rating", "RecoveryDays", "Feedback"
    ])

    # Generate 1000 rows
    for i in range(1, 1001):
        age = random.randint(18, 70)
        gender = random.choice(["M", "F"])
        disease = random.choice(diseases)
        waiting = random.randint(10, 120)
        rating = random.randint(1, 5)
        recovery = random.randint(3, 30)
        feedback = random.choice(feedbacks)

        writer.writerow([
            1000 + i, age, gender, disease,
            waiting, rating, recovery, feedback
        ])

print("patients.csv with 1000 rows created successfully!")