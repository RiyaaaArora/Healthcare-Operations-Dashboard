"""generate_data.py — Healthcare Operations & Patient Analytics"""
import random
import numpy as np
import pandas as pd
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
Faker.seed(33); random.seed(33); np.random.seed(33)
OUT = "../data"

DEPARTMENTS = ["Cardiology", "Orthopedics", "General Medicine", "Pediatrics", "Neurology", "Emergency"]
DEPT_W = [0.18, 0.15, 0.22, 0.15, 0.12, 0.18]

# Doctors
N_DOCTORS = 40
doctors = []
for did in range(1, N_DOCTORS + 1):
    dept = np.random.choice(DEPARTMENTS, p=DEPT_W)
    doctors.append({
        "doctor_id": did, "doctor_name": f"Dr. {fake.last_name()}",
        "department": dept, "years_experience": random.randint(2, 30),
    })
doctors_df = pd.DataFrame(doctors)

# Beds
N_BEDS = 150
beds = []
for bid in range(1, N_BEDS + 1):
    beds.append({"bed_id": bid, "department": np.random.choice(DEPARTMENTS, p=DEPT_W), "ward_type": np.random.choice(["General", "Semi-Private", "Private", "ICU"], p=[0.45,0.25,0.2,0.1])})
beds_df = pd.DataFrame(beds)

# Admissions
N_ADMISSIONS = 8000
month_w = {1:0.95,2:0.9,3:0.95,4:0.9,5:0.95,6:1.0,7:1.05,8:1.0,9:0.95,10:1.0,11:1.1,12:1.15}
def wdate():
    year = random.choice([2023, 2024])
    month = random.choices(list(month_w.keys()), weights=list(month_w.values()))[0]
    day = random.randint(1, 28)
    return datetime(year, month, day)

ADMISSION_TYPE = ["Emergency", "Elective", "Referral"]
ADMISSION_W = [0.4, 0.45, 0.15]

rows = []
for aid in range(1, N_ADMISSIONS + 1):
    dept = np.random.choice(DEPARTMENTS, p=DEPT_W)
    doc = doctors_df[doctors_df["department"] == dept].sample(1).iloc[0]
    admit_date = wdate()
    los_days = int(np.clip(np.random.exponential(3.5), 1, 30))  # length of stay
    discharge_date = admit_date + timedelta(days=los_days)
    admission_type = np.random.choice(ADMISSION_TYPE, p=ADMISSION_W)
    waiting_time_min = int(np.clip(np.random.exponential(35), 5, 240)) if admission_type == "Emergency" else int(np.clip(np.random.exponential(18), 5, 120))
    bed_charge_per_day = {"General": 2500, "Semi-Private": 4500, "Private": 8000, "ICU": 15000}
    ward_type = np.random.choice(["General", "Semi-Private", "Private", "ICU"], p=[0.45,0.25,0.2,0.1])
    revenue = round(bed_charge_per_day[ward_type] * los_days * np.random.uniform(0.9, 1.15), 2)
    satisfaction = int(np.clip(np.random.normal(4.0, 0.9), 1, 5))

    rows.append({
        "admission_id": aid, "patient_name": fake.name(),
        "patient_age": int(np.clip(np.random.normal(45, 20), 0, 95)),
        "patient_gender": np.random.choice(["Male", "Female"]),
        "department": dept, "doctor_id": doc["doctor_id"], "doctor_name": doc["doctor_name"],
        "admission_type": admission_type, "ward_type": ward_type,
        "admission_date": admit_date.date(), "discharge_date": discharge_date.date(),
        "length_of_stay_days": los_days, "waiting_time_minutes": waiting_time_min,
        "revenue": revenue, "patient_satisfaction": satisfaction,
    })

admissions_df = pd.DataFrame(rows)

doctors_df.to_csv(f"{OUT}/doctors.csv", index=False)
beds_df.to_csv(f"{OUT}/beds.csv", index=False)
admissions_df.to_csv(f"{OUT}/admissions.csv", index=False)

print(f"doctors: {len(doctors_df)} | beds: {len(beds_df)} | admissions: {len(admissions_df)}")
