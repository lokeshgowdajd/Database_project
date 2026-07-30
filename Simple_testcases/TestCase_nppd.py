import sqlite3
import pandas as pd
import numpy as np

# ==========================================
# STEP 1: Connect to SQLite Database
# ==========================================
DB_NAME = r"C:\Users\lokesh gowda.LAPTOP-JLPKIQ6N\Documents\Database_project\Main_data_base\Data_base.db"

conn = sqlite3.connect(DB_NAME)

print("✅ Connected to SQLite Database")

# ==========================================
# STEP 2: Read Tables
# ==========================================

student_df = pd.read_sql_query(
    "SELECT * FROM StudentDetails",
    conn
)

score_df = pd.read_sql_query(
    "SELECT * FROM StudentScores",
    conn
)

print("\n========== Student Details ==========")
print(student_df)

print("\n========== Student Scores ==========")
print(score_df)

# ==========================================
# STEP 3: Merge Tables
# ==========================================

merged_df = pd.merge(
    student_df,
    score_df,
    on="id",
    how="inner"
)

print("\n========== Merged Data ==========")
print(merged_df)

# ==========================================
# STEP 4: Data Information
# ==========================================

print("\n========== Data Info ==========")
print(merged_df.info())

print("\n========== Data Types ==========")
print(merged_df.dtypes)

print("\n========== Shape ==========")
print(merged_df.shape)

print("\n========== Columns ==========")
print(merged_df.columns)

# ==========================================
# STEP 5: Missing Values
# ==========================================

print("\n========== Missing Values ==========")
print(merged_df.isnull().sum())

# ==========================================
# STEP 6: Duplicate Records
# ==========================================

print("\n========== Duplicate Rows ==========")
print(merged_df.duplicated().sum())

# ==========================================
# STEP 7: Student Count
# ==========================================

print("\nTotal Students :", len(student_df))

# ==========================================
# STEP 8: Average Marks
# ==========================================

print("\nAverage Marks :", merged_df["marks"].mean())

# ==========================================
# STEP 9: Maximum Marks
# ==========================================

print("Maximum Marks :", merged_df["marks"].max())

# ==========================================
# STEP 10: Minimum Marks
# ==========================================

print("Minimum Marks :", merged_df["marks"].min())

# ==========================================
# STEP 11: Median
# ==========================================

print("Median :", merged_df["marks"].median())

# ==========================================
# STEP 12: Standard Deviation
# ==========================================

print("Standard Deviation :", merged_df["marks"].std())

# ==========================================
# STEP 13: Students Above Average
# ==========================================

average = merged_df["marks"].mean()

print("\n========== Above Average ==========")

print(
    merged_df[
        merged_df["marks"] > average
    ]
)

# ==========================================
# STEP 14: Students Below Average
# ==========================================

print("\n========== Below Average ==========")

print(
    merged_df[
        merged_df["marks"] < average
    ]
)

# ==========================================
# STEP 15: Topper
# ==========================================

print("\n========== Topper ==========")

print(
    merged_df.loc[
        merged_df["marks"].idxmax()
    ]
)

# ==========================================
# STEP 16: Lowest Scorer
# ==========================================

print("\n========== Lowest Marks ==========")

print(
    merged_df.loc[
        merged_df["marks"].idxmin()
    ]
)

# ==========================================
# STEP 17: Top 5 Students
# ==========================================

print("\n========== Top 5 Students ==========")

print(
    merged_df.nlargest(5, "marks")
)

# ==========================================
# STEP 18: Bottom 5 Students
# ==========================================

print("\n========== Bottom 5 Students ==========")

print(
    merged_df.nsmallest(5, "marks")
)

# ==========================================
# STEP 19: Sort by Marks
# ==========================================

print("\n========== Sorted ==========")

print(
    merged_df.sort_values(
        by="marks",
        ascending=False
    )
)

# ==========================================
# STEP 20: Location Wise Students
# ==========================================

print("\n========== Students by Location ==========")

print(
    merged_df["location"].value_counts()
)

# ==========================================
# STEP 21: Subject Wise Average
# ==========================================

print("\n========== Subject Wise Average ==========")

print(
    merged_df.groupby("subject")["marks"].mean()
)

# ==========================================
# STEP 22: Location Wise Average
# ==========================================

print("\n========== Location Wise Average ==========")

print(
    merged_df.groupby("location")["marks"].mean()
)

# ==========================================
# STEP 23: Grade Calculation
# ==========================================

merged_df["Grade"] = np.where(
    merged_df["marks"] >= 90,
    "A",
    np.where(
        merged_df["marks"] >= 75,
        "B",
        np.where(
            merged_df["marks"] >= 60,
            "C",
            np.where(
                merged_df["marks"] >= 35,
                "Pass",
                "Fail"
            )
        )
    )
)

print("\n========== Grades ==========")

print(
    merged_df[
        ["name", "subject", "marks", "Grade"]
    ]
)

# ==========================================
# STEP 24: Rank Students
# ==========================================

merged_df["Rank"] = merged_df["marks"].rank(
    ascending=False,
    method="dense"
)

print("\n========== Rank ==========")

print(
    merged_df[
        ["name", "marks", "Rank"]
    ]
)

# ==========================================
# STEP 25: Pass Percentage
# ==========================================

passed = merged_df[
    merged_df["marks"] >= 35
]

percentage = (
    len(passed) /
    len(merged_df)
) * 100

print("\nPass Percentage : {:.2f}%".format(percentage))

# ==========================================
# STEP 26: NumPy Operations
# ==========================================

marks = merged_df["marks"].to_numpy()

print("\n========== NumPy ==========")

print("Mean :", np.mean(marks))
print("Max :", np.max(marks))
print("Min :", np.min(marks))
print("Median :", np.median(marks))
print("Variance :", np.var(marks))
print("Std :", np.std(marks))
print("90 Percentile :", np.percentile(marks, 90))

# ==========================================
# STEP 27: Find Outliers
# ==========================================

Q1 = np.percentile(marks, 25)
Q3 = np.percentile(marks, 75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = merged_df[
    (merged_df["marks"] < lower) |
    (merged_df["marks"] > upper)
]

print("\n========== Outliers ==========")
print(outliers)

# ==========================================
# STEP 28: Students Joined in 2024
# ==========================================

merged_df["join_Date"] = pd.to_datetime(
    merged_df["join_Date"]
)

print("\n========== Joined in 2024 ==========")

print(
    merged_df[
        merged_df["join_Date"].dt.year == 2024
    ]
)

# ==========================================
# STEP 29: Export CSV
# ==========================================

merged_df.to_csv(
    "Student_Report.csv",
    index=False
)

print("\n✅ CSV Exported Successfully")

# ==========================================
# STEP 30: Export Excel
# ==========================================

merged_df.to_excel(
    "Student_Report.xlsx",
    index=False
)

print("✅ Excel Exported Successfully")

# ==========================================
# STEP 31: Summary Statistics
# ==========================================

print("\n========== Summary ==========")

print(
    merged_df.describe(
        include="all"
    )
)

# ==========================================
# STEP 32: Close Database
# ==========================================

conn.close()

print("\n✅ Database Closed")