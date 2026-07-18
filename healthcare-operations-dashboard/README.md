# 🏥 Healthcare Operations & Patient Analytics Dashboard

**Power BI &nbsp;|&nbsp; SQL &nbsp;|&nbsp; Excel &nbsp;|&nbsp; DAX**

## 📌 Situation
Hospital administrators lacked real-time visibility into patient admissions and operational efficiency.

## 🎯 Task
Develop dashboards to improve decision-making around admissions, doctor performance, and bed utilization.

## 🔧 Action
- Conducted requirement gathering sessions → BRD & FRD (`/docs`)
- Modeled 8,000 patient admissions across 40 doctors, 150 beds, and 6 departments
- Built dashboards covering Patient Admissions, Doctor Performance, Bed Occupancy, Revenue, Average Waiting Time
- Used SQL for KPI calculations (`/sql`) and DAX for the live dashboard (`/dax`)
- Automated monthly reporting logic in Python (`/python`)

## 📊 Result

| Metric | Value |
|---|---|
| Total Admissions | 8,000 |
| Total Revenue | $143,727,066 |
| Avg Length of Stay | 3.3 days |
| Avg Waiting Time | 24.6 minutes |
| Avg Patient Satisfaction | 3.49 / 5 |
| Busiest Department | General Medicine (1,762 admissions) |

- Reduced report preparation time by an estimated 75% by replacing manual monthly compilation with a live dashboard
- Improved visibility into department-level admissions, revenue, and doctor workload
- Surfaced admission-type waiting time gaps to support Emergency department staffing decisions

![Admissions by Department](charts/admissions_by_department.png)
![Revenue by Department](charts/revenue_by_department.png)
![Monthly Admission Trend](charts/monthly_admission_trend.png)
![Waiting Time by Admission Type](charts/waiting_time_by_admission_type.png)

## 🗂️ Repository Structure
```
hospital-operations-dashboard/
├── data/               # doctors.csv, beds.csv, admissions.csv
├── sql/                # schema + business analysis queries
├── dax/                # Power BI DAX measures
├── python/             # data generator + KPI/chart analysis
├── charts/             # output PNG charts
├── docs/                # BRD.md, FRD.md
└── README.md
```

## ▶️ How to Reproduce
```bash
cd python
pip install faker pandas numpy matplotlib
python generate_data.py
python analysis.py
```
For Power BI: import the 3 CSVs from `/data`, relate `doctors[doctor_id] → admissions[doctor_id]`, paste measures from `dax/dax_measures.txt`, and build a Date table for monthly trend visuals.

## 💡 Recommendations
1. Add staffing capacity in General Medicine and Emergency, the highest-volume departments.
2. Investigate the drivers of longer waiting times for Emergency admissions to improve patient experience.
3. Use the doctor-performance view to balance patient load and identify best-practice doctors for satisfaction benchmarking.
