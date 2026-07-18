-- Hospital Operations Dashboard — Schema & Business Analysis Queries

DROP TABLE IF EXISTS admissions;
DROP TABLE IF EXISTS beds;
DROP TABLE IF EXISTS doctors;

CREATE TABLE doctors (
    doctor_id         INT PRIMARY KEY,
    doctor_name        VARCHAR(100),
    department          VARCHAR(50),
    years_experience     INT
);

CREATE TABLE beds (
    bed_id     INT PRIMARY KEY,
    department  VARCHAR(50),
    ward_type    VARCHAR(20)
);

CREATE TABLE admissions (
    admission_id          INT PRIMARY KEY,
    patient_name            VARCHAR(100),
    patient_age              INT,
    patient_gender            VARCHAR(10),
    department                 VARCHAR(50),
    doctor_id                  INT REFERENCES doctors(doctor_id),
    doctor_name                 VARCHAR(100),
    admission_type                VARCHAR(20),
    ward_type                      VARCHAR(20),
    admission_date                  DATE,
    discharge_date                    DATE,
    length_of_stay_days                INT,
    waiting_time_minutes                 INT,
    revenue                               DECIMAL(10,2),
    patient_satisfaction                    INT
);

-- Import order: doctors -> beds -> admissions

-- ============================================================
-- BUSINESS ANALYSIS QUERIES
-- ============================================================

-- 1. Total Admissions, Revenue, Avg Length of Stay
SELECT
    COUNT(*) AS total_admissions,
    ROUND(SUM(revenue),2) AS total_revenue,
    ROUND(AVG(length_of_stay_days),2) AS avg_length_of_stay
FROM admissions;

-- 2. Department-wise Admissions & Revenue
SELECT department,
    COUNT(*) AS admissions,
    ROUND(SUM(revenue),2) AS revenue,
    ROUND(AVG(waiting_time_minutes),1) AS avg_wait_minutes
FROM admissions
GROUP BY department ORDER BY revenue DESC;

-- 3. Doctor Performance (patients handled, avg satisfaction)
SELECT doctor_name, department,
    COUNT(*) AS patients_handled,
    ROUND(AVG(patient_satisfaction),2) AS avg_satisfaction,
    ROUND(SUM(revenue),2) AS revenue_generated
FROM admissions
GROUP BY doctor_name, department
ORDER BY patients_handled DESC LIMIT 15;

-- 4. Bed Occupancy by Ward Type
SELECT b.ward_type,
    COUNT(DISTINCT b.bed_id) AS total_beds,
    COUNT(a.admission_id)    AS admissions_using_ward_type
FROM beds b
LEFT JOIN admissions a ON a.ward_type = b.ward_type
GROUP BY b.ward_type;

-- 5. Average Waiting Time by Admission Type
SELECT admission_type, ROUND(AVG(waiting_time_minutes),1) AS avg_wait_minutes, COUNT(*) AS n
FROM admissions GROUP BY admission_type ORDER BY avg_wait_minutes DESC;

-- 6. Monthly Admission Trend
SELECT DATE_TRUNC('month', admission_date) AS month, COUNT(*) AS admissions, ROUND(SUM(revenue),2) AS revenue
FROM admissions GROUP BY DATE_TRUNC('month', admission_date) ORDER BY month;

-- 7. Patient Age Distribution by Department
SELECT department,
    CASE WHEN patient_age < 18 THEN 'Pediatric'
         WHEN patient_age < 60 THEN 'Adult'
         ELSE 'Senior' END AS age_group,
    COUNT(*) AS patients
FROM admissions GROUP BY department, age_group ORDER BY department;

-- 8. Average Revenue per Admission by Ward Type
SELECT ward_type, ROUND(AVG(revenue),2) AS avg_revenue_per_admission, COUNT(*) AS admissions
FROM admissions GROUP BY ward_type ORDER BY avg_revenue_per_admission DESC;
