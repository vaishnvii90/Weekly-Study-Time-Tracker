
# ============================================
# WEEKLY STUDY TIME TRACKER
# Phase 1 and Phase 2
# ============================================

import csv
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# CSV file name
CSV_FILE = "study_log.csv"

# Days of the week
DAYS = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}


# ============================================
# STUDY SESSION CLASS
# ============================================

class StudySession:

    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def display(self):
        print(
            f"{DAYS[self.day]:<12} "
            f"{self.subject:<18} "
            f"{self.minutes:>8}"
        )


# ============================================
# CSV FILE FUNCTIONS
# ============================================

def create_csv():

    if not os.path.exists(CSV_FILE):

        with open(CSV_FILE, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["day", "subject", "minutes"])


def add_sample_data():

    create_csv()

    with open(CSV_FILE, "r", newline="") as file:
        records = list(csv.DictReader(file))

    if records:
        return

    sample_sessions = [
        StudySession(1, "Python", 45),
        StudySession(1, "Mathematics", 30),
        StudySession(2, "HTML", 60),
        StudySession(2, "Python", 40),
        StudySession(3, "Mathematics", 50),
        StudySession(3, "HTML", 35),
        StudySession(4, "Python", 70),
        StudySession(5, "HTML", 45),
        StudySession(6, "Mathematics", 90),
        StudySession(7, "Python", 60)
    ]

    with open(CSV_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        for session in sample_sessions:

            writer.writerow([
                session.day,
                session.subject,
                session.minutes
            ])


def save_session(session):

    create_csv()

    with open(CSV_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            session.day,
            session.subject,
            session.minutes
        ])


def load_sessions():

    create_csv()

    sessions = []

    with open(CSV_FILE, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            session = StudySession(
                int(row["day"]),
                row["subject"],
                int(row["minutes"])
            )

            sessions.append(session)

    return sessions


# ============================================
# DISPLAY SAVED SESSIONS
# ============================================

def view_saved_sessions():

    sessions = load_sessions()

    print("\n" + "=" * 45)
    print("             SAVED STUDY SESSIONS")
    print("=" * 45)

    if not sessions:

        print("No study sessions found.")
        return

    print(f"{'Day':<12} {'Subject':<18} {'Minutes':>8}")
    print("-" * 45)

    for session in sessions:

        session.display()

    print("-" * 45)
    print(f"Total sessions: {len(sessions)}")


# ============================================
# ADD NEW STUDY SESSION
# ============================================

def add_study_session():

    print("\n--- ADD STUDY SESSION ---")

    try:

        print("\nDays of the week:")

        for number, day in DAYS.items():

            print(f"{number}. {day}")

        day = int(input("\nEnter day number (1-7): "))

        if day not in DAYS:

            print("Invalid day! Please enter a number from 1 to 7.")
            return

        subject = input("Enter subject name: ").strip()

        if not subject:

            print("Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied: "))

        if minutes <= 0:

            print("Minutes must be a positive whole number.")
            return

        session = StudySession(day, subject, minutes)

        save_session(session)

        print("\nStudy session saved successfully!")

    except ValueError:

        print("\nInvalid input! Please enter numbers where required.")


# ============================================
# OTHER FEATURES - UPCOMING PHASES
# ============================================


# ============================================
# STUDY TIME ANALYSIS - PHASE 3
# ============================================

def show_study_summary():

    print("\n" + "=" * 50)
    print("              STUDY TIME SUMMARY")
    print("=" * 50)

    try:

        # Read study records from CSV
        df = pd.read_csv(CSV_FILE)

        if df.empty:
            print("\nNo study records available for analysis.")
            return

        # Convert minutes column into a NumPy array
        minutes_array = df["minutes"].to_numpy()

        # Calculate statistics using NumPy
        total_minutes = np.sum(minutes_array)

        average_minutes = np.mean(minutes_array)

        longest_session = np.max(minutes_array)

        # Find the longest session details
        longest_record = df.loc[df["minutes"].idxmax()]

        # Display overall statistics
        print("\nOVERALL STUDY STATISTICS")
        print("-" * 50)

        print(f"Total study time       : {total_minutes} minutes")
        print(f"Total study hours      : {total_minutes / 60:.2f} hours")
        print(f"Average per session    : {average_minutes:.2f} minutes")
        print(f"Longest study session  : {longest_session} minutes")

        print(
            f"Longest session details: "
            f"{longest_record['subject']} on "
            f"{DAYS[int(longest_record['day'])]}"
        )

        # Group total minutes by subject using Pandas
        subject_summary = (
            df.groupby("subject")["minutes"]
            .sum()
            .sort_values(ascending=False)
        )

        print("\nSTUDY TIME BY SUBJECT")
        print("-" * 50)

        for subject, total in subject_summary.items():

            print(f"{subject:<20}: {total:>5} minutes")

        # Group total minutes by day using Pandas
        daily_summary = (
            df.groupby("day")["minutes"]
            .sum()
            .reindex(range(1, 8), fill_value=0)
        )

        print("\nSTUDY TIME BY DAY")
        print("-" * 50)

        for day_number, total in daily_summary.items():

            print(f"{DAYS[day_number]:<20}: {total:>5} minutes")

        print("\n" + "=" * 50)
        print("          ANALYSIS COMPLETED SUCCESSFULLY")
        print("=" * 50)

    except FileNotFoundError:

        print("\nError: Study CSV file was not found.")

    except (ValueError, KeyError) as error:

        print(f"\nError while analysing study data: {error}")




# ============================================
# DATA VISUALIZATION - PHASE 4
# ============================================

import matplotlib.pyplot as plt


def display_charts():

    print("\nGenerating study time charts...")

    try:

        # Read data from CSV
        df = pd.read_csv(CSV_FILE)

        if df.empty:
            print("No study data available for charts.")
            return

        # Create charts folder if it does not exist
        os.makedirs("charts", exist_ok=True)

        # ====================================
        # CHART 1: SUBJECT-WISE BAR CHART
        # ====================================

        subject_data = (
            df.groupby("subject")["minutes"]
            .sum()
            .sort_values(ascending=False)
        )

        plt.figure(figsize=(9, 5))

        bars = plt.bar(
            subject_data.index,
            subject_data.values
        )

        plt.title(
            "Weekly Study Time by Subject",
            fontsize=16,
            fontweight="bold"
        )

        plt.xlabel("Subjects", fontsize=12)
        plt.ylabel("Total Study Time (Minutes)", fontsize=12)

        plt.bar_label(bars, padding=4)

        plt.grid(axis="y", linestyle="--", alpha=0.4)

        plt.tight_layout()

        plt.savefig(
            "charts/subject_study_chart.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.show()

        # ====================================
        # CHART 2: DAILY STUDY LINE CHART
        # ====================================

        daily_data = (
            df.groupby("day")["minutes"]
            .sum()
            .reindex(range(1, 8), fill_value=0)
        )

        day_names = [
            DAYS[day] for day in daily_data.index
        ]

        plt.figure(figsize=(10, 5))

        plt.plot(
            day_names,
            daily_data.values,
            marker="o",
            linewidth=2,
            markersize=7
        )

        plt.title(
            "Daily Study Time Throughout the Week",
            fontsize=16,
            fontweight="bold"
        )

        plt.xlabel("Days of the Week", fontsize=12)
        plt.ylabel("Total Study Time (Minutes)", fontsize=12)

        plt.grid(True, linestyle="--", alpha=0.4)

        plt.xticks(rotation=30)

        plt.tight_layout()

        plt.savefig(
            "charts/daily_study_chart.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.show()

        print("\nBoth charts generated successfully!")

        print("Saved in the charts folder:")
        print("1. subject_study_chart.png")
        print("2. daily_study_chart.png")

    except FileNotFoundError:

        print("Error: Study CSV file was not found.")

    except (ValueError, KeyError) as error:

        print(f"Error generating charts: {error}")



# ============================================
# MAIN MENU
# ============================================

def display_menu():

    print("\n" + "=" * 45)
    print("          WEEKLY STUDY TIME TRACKER")
    print("=" * 45)

    print("1. Add Study Session")
    print("2. View Saved Sessions")
    print("3. Show Study Summary")
    print("4. Display Charts")
    print("5. Exit")

    print("=" * 45)


def main():

    print("\nWelcome to Weekly Study Time Tracker!")

    add_sample_data()

    while True:

        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":

            add_study_session()

        elif choice == "2":

            view_saved_sessions()

        elif choice == "3":

            show_study_summary()

        elif choice == "4":

            display_charts()

        elif choice == "5":

            print("\nThank you for using Weekly Study Time Tracker!")
            print("Keep learning and keep growing!")
            break

        else:

            print("\nInvalid choice! Enter a number between 1 and 5.")


# ============================================
# PROGRAM START
# ============================================

if __name__ == "__main__":

    main()
