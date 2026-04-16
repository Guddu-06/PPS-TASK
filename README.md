# PPS Laboratory Task Submission
**Student:** Saswat Rath  
**Roll Number:** 25951A66F0  
**Branch & Section:** CSM - C  
**Course:** Programming for Problem-Solving Laboratory (ACSE07)  
**Institution:** Institute of Aeronautical Engineering, Hyderabad  
**Date:** 09-04-2026

---

## Repository Structure

```
├── Task1_StudentGradeCalculator/
│   └── task1_student_grade_calculator.py
├── Task2_CropYieldPrediction/
│   └── task2_crop_yield_prediction.py
├── Task3_HospitalBedPredictor/
│   └── task3_hospital_bed_predictor.py
└── README.md
```

---

## Task 1 — Student Grade Calculator

**Domain:** Education  

**Problem Statement:**  
In educational institutions, calculating student grades manually can be time-consuming and prone to errors. This system accepts marks for multiple subjects, calculates the total and average marks, and assigns a letter grade based on predefined criteria.

**Modules & Concepts Applied:**  
- Functions, loops, conditionals  
- Input validation with try-except  
- Arithmetic operations  

**Grade Scale:**

| Average | Grade |
|---------|-------|
| 90–100  | O     |
| 80–89   | A     |
| 70–79   | B     |
| 60–69   | C     |
| 50–59   | D     |
| < 50    | F     |

**How to Run:**
```bash
python task1_student_grade_calculator.py
```

**Sample Output:**
```
----- Student Grade Calculator -----
Enter number of subjects: 5
Enter marks for subject 1: 85
...
Total Marks: 421.0
Average Marks: 84.2
Grade: A
```

---

## Task 2 — Crop Yield Prediction System

**Domain:** Agriculture  

**Problem Statement:**  
Accurate crop yield estimation helps farmers plan harvesting, storage, and market supply. This system collects historical yield data and current season parameters (rainfall, fertilizer) and predicts yield using a weighted multiplier formula, classifying it as Low, Medium, or High.

**Modules & Concepts Applied:**  
- Functions, loops, conditionals  
- Weighted formula calculation  
- Input validation with try-except  
- Float arithmetic  

**How to Run:**
```bash
python task2_crop_yield_prediction.py
```

**Sample Output:**
```
===== Crop Yield Prediction System =====
Enter crop name: Maize
...
Crop             : Maize
Predicted Yield  : 4.84 tons/hectare
Yield Category   : High
```

---

## Task 3 — Hospital Bed Availability Predictor

**Domain:** Healthcare  

**Problem Statement:**  
Hospitals must efficiently manage bed availability to handle patient inflow. This system collects daily admission and discharge counts over a monitoring period and classifies bed availability as Available, Limited, or Critical Shortage using average net occupancy trends.

**Modules & Concepts Applied:**  
- Functions, loops, conditionals  
- Average and rate-based classification  
- Input validation with try-except  
- Integer arithmetic  

**How to Run:**
```bash
python task3_hospital_bed_predictor.py
```

**Sample Output:**
```
===== Hospital Bed Availability Predictor =====
Enter total number of beds (50-1000): 300
...
Total Beds                           : 300
Average Daily Net Occupancy Increase : 15.0
Bed Availability Status              : Critical Shortage
```

---

## Requirements
- Python 3.x
- No external libraries needed — pure Python only

## Video Demonstration
[Link to be added after recording]
