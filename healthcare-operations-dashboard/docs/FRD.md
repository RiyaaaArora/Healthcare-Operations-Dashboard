# Functional Requirement Document (FRD)
**Project:** Healthcare Operations & Patient Analytics Dashboard | **Linked BRD:** BRD.md

## 1. Data Sources
| Table | Grain |
|---|---|
| doctors.csv | 1 row per doctor |
| beds.csv | 1 row per bed |
| admissions.csv | 1 row per patient admission |

## 2. Data Model
`doctors 1—* admissions` (relate on doctor_id). `beds` relates conceptually via `ward_type` for occupancy analysis.

## 3. Data Cleaning (Power Query)
1. Enforce date types on admission/discharge dates
2. Calculated column: `length_of_stay_days = discharge_date - admission_date`
3. Standardize department/ward_type labels

## 4. Dashboard Pages
- **Operations Overview** — KPI cards (Admissions, Revenue, Avg LOS, Avg Wait Time)
- **Department Performance** — admissions/revenue by department
- **Doctor Performance** — patient load, satisfaction, revenue generated
- **Bed & Ward Analysis** — bed count and utilization by ward type

## 5. DAX Measures Required
See `dax/dax_measures.txt`: Total Admissions, Total Revenue, Avg Length of Stay, Avg Waiting Time, Bed Utilization Ratio, Patients per Doctor.

## 6. Filters / Slicers
Department, Admission Type, Ward Type, Date range.

## 7. Non-Functional Requirements
Load time < 5s; daily scheduled refresh.
