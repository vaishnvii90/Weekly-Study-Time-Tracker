
# Weekly Study Time Tracker

## Project Overview

Weekly Study Time Tracker is a menu-driven
Python application designed to help students
record, manage, analyse and visualize their
weekly study time.

The application stores study sessions in a CSV
file and uses NumPy, Pandas and Matplotlib
for data analysis and visualization.

## Features

- Add new study sessions
- View previously saved sessions
- Store records permanently using CSV
- Calculate total study time
- Calculate average study time per session
- Identify the longest study session
- Analyse study time by subject
- Analyse study time by day
- Generate subject-wise bar charts
- Generate daily study line charts
- Handle invalid input and missing files

## Technologies Used

- Python
- Object-Oriented Programming
- CSV
- NumPy
- Pandas
- Matplotlib

## Project Structure

Weekly_Study_Time_Tracker/
- main.py
- study_log.csv
- program_plan.md
- observations.md
- README.md
- charts/
  - subject_study_chart.png
  - daily_study_chart.png

## Installation

Install the required libraries:

python3 -m pip install numpy pandas matplotlib

## How to Run

1. Download or clone the repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

python3 main.py

5. Select an option from the menu.

## Sample Data

The project includes 10 initial sample
study sessions across three subjects:
Python, Mathematics and HTML.

The sample records cover all seven days
of the week.

## Testing Results

| Test | Expected Result | Status |
|------|-----------------|--------|
| Valid study entry | Session saved | Passed |
| Invalid minutes input | Error message displayed | Passed |
| Missing CSV file | File not found message | Passed |

## Chart Observations

1. Python recorded the highest subject-wise
   study time with 270 minutes.

2. Tuesday recorded the highest daily
   study time with 155 minutes.

## Author

Vaishnavi Pandey

B.Tech CSE
Specialisation: Full-Stack Development
K.R. Mangalam University
