# Student Performance Data Analysis

## Project Overview
This beginner-level data science project explores a small sample dataset of student study habits and academic performance. It uses Python and pandas to inspect the data, calculate summary statistics, and explore the relationship between study hours and final scores.

## Dataset
`student_data.csv` contains sample records with these columns:
- `student_id`: anonymized sample record number
- `study_hours`: hours spent studying
- `attendance_percent`: attendance percentage
- `previous_score`: previous assessment score
- `final_score`: final assessment score

The dataset is synthetic and created for learning and demonstration. It does not contain real student records.

## Tools and Concepts
- Python
- pandas
- matplotlib
- CSV data loading
- Data inspection and missing-value checks
- Mean, minimum, maximum, and descriptive statistics
- Correlation and scatter plot visualization

## How to Run
1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the analysis:

   ```bash
   python analysis.py
   ```

The script prints summaries in the terminal and saves a chart named `study_hours_vs_final_score.png`.

## Key Learning Outcomes
- Load and inspect tabular data with pandas.
- Calculate descriptive statistics.
- Check for missing values.
- Calculate correlation between two numeric variables.
- Create and save a scatter plot with matplotlib.

## Important Note
The dataset is synthetic and small. Any observed relationship is for practice only and should not be treated as evidence about real students or as proof of causation.
