import pandas as pd
import os

# ===================================================
# INPUT & OUTPUT PATHS
# ===================================================

INPUT_PATH =r"C:\Users\JANU\Desktop\main project - Copy\data\student_data.xlsx"

OUTPUT_FOLDER =r"C:/Users/JANU/Desktop/main project - Copy/output"

OUTPUT_PATH = r"C:\Users\JANU\Desktop\main project - Copy\output\updated_student_report.xlsx"

# ===================================================
# CREATE OUTPUT FOLDER
# ===================================================

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ===================================================
# LOAD EXCEL FILE
# ===================================================

print("📂 Loading Student Data...")

df = pd.read_excel(INPUT_PATH)

# ===================================================
# CLEAN COLUMN NAMES
# ===================================================

df.columns = df.columns.str.strip()

df.rename(columns={"Persentage%": "Percentage"}, inplace=True)

# ===================================================
# PERFORMANCE PREDICTION
# ===================================================

def calculate_performance(p):

    if p >= 75:
        return "Excellent"

    elif p >= 60:
        return "Good"

    elif p >= 50:
        return "Average"

    else:
        return "Poor"

df["Performance"] = df["Percentage"].apply(
    calculate_performance
)

# ===================================================
# SUGGESTIONS
# ===================================================

def suggestion(perf):

    if perf == "Excellent":
        return "Keep up the performance 🎯"

    elif perf == "Good":
        return "Focus on weak subjects 📘"

    elif perf == "Average":
        return "Increase study time ⚠️"

    else:
        return "Revise basics and practice daily ❗"

df["Suggestion"] = df["Performance"].apply(
    suggestion
)

# ===================================================
# TIMETABLE
# ===================================================

def timetable(perf):

    if perf == "Poor":
        return "Study 4 hrs/day"

    elif perf == "Average":
        return "Study 3 hrs/day"

    elif perf == "Good":
        return "Study 2 hrs/day"

    else:
        return "Study 1-2 hrs/day"

df["Timetable"] = df["Performance"].apply(
    timetable
)

# ===================================================
# BEHAVIOR ANALYSIS
# ===================================================

def behavior(row):

    if row["StudyTime"] < 2 and row["Internet"] > 3:
        return "High distraction"

    elif row["StudyTime"] >= 3:
        return "Good discipline"

    else:
        return "Needs improvement"

df["Behavior"] = df.apply(
    behavior,
    axis=1
)

# ===================================================
# SAVE OUTPUT
# ===================================================

df.to_excel(OUTPUT_PATH, index=False)

print("✅ Output File Created Successfully")
print("📁 Saved At:", OUTPUT_PATH)

# ===================================================
# AUTO OPEN OUTPUT FILE
# ===================================================

os.startfile(OUTPUT_PATH)
