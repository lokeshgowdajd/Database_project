
import sqlite3
import pandas as pd
import numpy as np

DB_NAME = r"C:\Users\lokesh gowda.LAPTOP-JLPKIQ6N\Documents\Database_project\Main_data_base\Data_base.db"

def main():
    try:
        conn = sqlite3.connect(DB_NAME)
        print("Connected to", DB_NAME)

        students = pd.read_sql_query("SELECT * FROM StudentDetails", conn)
        scores = pd.read_sql_query("SELECT * FROM StudentScores", conn)

        print("\nStudentDetails\n", students)
        print("\nStudentScores\n", scores)

        df = pd.merge(students, scores, on="id", how="inner")

        print("\nMerged Data\n", df)

        df["location"] = df["location"].astype(str).str.title()
        df["name"] = df["name"].astype(str).str.title()
        df["subject"] = df["subject"].astype(str).str.title()
        df["email"] = df["email"].astype(str).str.lower()
        df["join_Date"] = pd.to_datetime(df["join_Date"], errors="coerce")

        print("\nShape:", df.shape)
        print("\nInfo:")
        print(df.info())
        print("\nMissing Values:\n", df.isnull().sum())
        print("\nDuplicates:", df.duplicated().sum())

        marks = df["marks"].to_numpy()

        print("\nAverage:", np.mean(marks))
        print("Maximum:", np.max(marks))
        print("Minimum:", np.min(marks))
        print("Median:", np.median(marks))
        print("Std Dev:", np.std(marks))
        print("Variance:", np.var(marks))

        avg = np.mean(marks)
        print("\nAbove Average\n", df[df["marks"] > avg])
        print("\nBelow Average\n", df[df["marks"] < avg])

        print("\nTopper\n", df.loc[df["marks"].idxmax()])
        print("\nLowest\n", df.loc[df["marks"].idxmin()])

        print("\nTop 5\n", df.nlargest(5, "marks"))
        print("\nBottom 5\n", df.nsmallest(5, "marks"))

        print("\nSubject Average\n", df.groupby("subject")["marks"].mean())
        print("\nLocation Average\n", df.groupby("location")["marks"].mean())

        df["Grade"] = np.select(
            [
                df["marks"] >= 90,
                df["marks"] >= 75,
                df["marks"] >= 60,
                df["marks"] >= 35
            ],
            ["A", "B", "C", "Pass"],
            default="Fail"
        )

        df["Rank"] = df["marks"].rank(ascending=False, method="dense")

        print("\nGrades\n", df[["name","marks","Grade","Rank"]])

        passed = (df["marks"] >= 35).sum()
        print(f"\nPass Percentage: {passed/len(df)*100:.2f}%")

        q1 = np.percentile(marks,25)
        q3 = np.percentile(marks,75)
        iqr = q3-q1
        outliers = df[(df["marks"] < q1-1.5*iqr) | (df["marks"] > q3+1.5*iqr)]
        print("\nOutliers\n", outliers)

        current_year = int(df["join_Date"].dt.year.max())
        print(f"\nStudents Joined in {current_year}\n",
              df[df["join_Date"].dt.year == current_year])

        df.to_csv("Student_Report.csv", index=False)
        print("\nCSV exported.")

        try:
            import openpyxl
            df.to_excel("Student_Report.xlsx", index=False)
            print("Excel exported.")
        except ImportError:
            print("openpyxl not installed. Run: pip install openpyxl")

        print("\nSummary\n", df.describe(include="all"))

        conn.close()
        print("\nDatabase connection closed.")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
