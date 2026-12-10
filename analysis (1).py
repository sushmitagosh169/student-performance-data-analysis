"""
Student Performance Data Analysis
A beginner-friendly project using pandas and matplotlib.

Run:
    pip install -r requirements.txt
    python analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "student_data.csv"

def main():
    # Load the dataset
    df = pd.read_csv(DATA_FILE)

    print("\n--- First five records ---")
    print(df.head())

    print("\n--- Dataset information ---")
    print(df.info())

    print("\n--- Descriptive statistics ---")
    print(df.describe())

    print("\n--- Missing values ---")
    print(df.isnull().sum())

    # Calculate useful summary measures
    print("\nAverage study hours:", round(df["study_hours"].mean(), 2))
    print("Average attendance (%):", round(df["attendance_percent"].mean(), 2))
    print("Average final score:", round(df["final_score"].mean(), 2))
    print("Highest final score:", df["final_score"].max())
    print("Lowest final score:", df["final_score"].min())

    # Explore relationship between study hours and final score
    correlation = df["study_hours"].corr(df["final_score"])
    print("Correlation (study hours vs final score):", round(correlation, 3))

    # Create a simple visualization
    plt.scatter(df["study_hours"], df["final_score"])
    plt.title("Study Hours vs Final Score")
    plt.xlabel("Study Hours")
    plt.ylabel("Final Score")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("study_hours_vs_final_score.png")
    print("\nChart saved as study_hours_vs_final_score.png")

if __name__ == "__main__":
    main()
