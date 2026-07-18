"""analysis.py — Healthcare Operations & Patient Analytics"""
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["figure.dpi"] = 110
plt.style.use("seaborn-v0_8-whitegrid")

DATA, CHARTS = "../data", "../charts"

admissions = pd.read_csv(f"{DATA}/admissions.csv", parse_dates=["admission_date", "discharge_date"])

total_admissions = len(admissions)
total_revenue = admissions["revenue"].sum()
avg_los = admissions["length_of_stay_days"].mean()
avg_wait = admissions["waiting_time_minutes"].mean()

print("=" * 55)
print("KEY METRICS")
print("=" * 55)
print(f"Total Admissions:        {total_admissions:,}")
print(f"Total Revenue:           ${total_revenue:,.2f}")
print(f"Avg Length of Stay:      {avg_los:.1f} days")
print(f"Avg Waiting Time:        {avg_wait:.1f} minutes")
print(f"Avg Patient Satisfaction: {admissions['patient_satisfaction'].mean():.2f} / 5")

dept_admissions = admissions.groupby("department")["admission_id"].count().sort_values(ascending=False)
print(f"\nBusiest department: {dept_admissions.index[0]} ({dept_admissions.iloc[0]:,} admissions)")

# Chart 1: Admissions by department
fig, ax = plt.subplots(figsize=(7, 5))
dept_admissions.sort_values().plot(kind="barh", ax=ax, color="#2E86AB")
ax.set_xlabel("Admissions"); ax.set_title("Admissions by Department")
plt.tight_layout(); plt.savefig(f"{CHARTS}/admissions_by_department.png"); plt.close()

# Chart 2: Revenue by department
dept_rev = admissions.groupby("department")["revenue"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(7, 5))
dept_rev.sort_values().plot(kind="barh", ax=ax, color="#F18F01")
ax.set_xlabel("Revenue ($)"); ax.set_title("Revenue by Department")
plt.tight_layout(); plt.savefig(f"{CHARTS}/revenue_by_department.png"); plt.close()

# Chart 3: Monthly admission trend
monthly = admissions.set_index("admission_date").resample("MS")["admission_id"].count()
fig, ax = plt.subplots(figsize=(10, 5))
monthly.plot(ax=ax, marker="o", color="#A23B72")
ax.set_ylabel("Admissions"); ax.set_title("Monthly Admission Trend")
plt.tight_layout(); plt.savefig(f"{CHARTS}/monthly_admission_trend.png"); plt.close()

# Chart 4: Avg waiting time by admission type
wait_by_type = admissions.groupby("admission_type")["waiting_time_minutes"].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(7, 5))
wait_by_type.plot(kind="bar", ax=ax, color="#3B1F2B")
ax.set_ylabel("Avg Waiting Time (min)"); ax.set_title("Average Waiting Time by Admission Type")
plt.xticks(rotation=0); plt.tight_layout()
plt.savefig(f"{CHARTS}/waiting_time_by_admission_type.png"); plt.close()

print("\nCharts saved to ../charts/")
