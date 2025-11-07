import numpy as np
import matplotlib.pyplot as plt
import csv
import os
import random

# ====================================================
# 🎓 STUDENT PERFORMANCE ANALYSIS & VISUALIZATION SYSTEM
# ====================================================

def create_sample_csv(filename="student_data.csv"):
    """Create a sample CSV file with 30 entries if it doesn't exist."""
    if not os.path.exists(filename):
        students = [
            "Amit", "Priya", "Ravi", "Neha", "Rohan", "Sneha", "Karan", "Isha", "Vikram", "Tina",
            "Raj", "Meena", "Sahil", "Nisha", "Arjun", "Pooja", "Rahul", "Diya", "Mohit", "Simran",
            "Ankit", "Kavya", "Manish", "Aarav", "Shruti", "Dev", "Ananya", "Harsh", "Ritika", "Aditya"
        ]
        subjects = ["Math", "Science", "English", "Computer"]

        # Generate realistic random marks (between 60 and 100)
        sample_data = [["Name"] + subjects]
        for name in students:
            marks = [random.randint(60, 100) for _ in subjects]
            sample_data.append([name] + marks)

        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(sample_data)

        print(f"\n✅ Sample CSV '{filename}' with 30 entries created successfully!\n")
    else:
        print(f"\n📁 '{filename}' already exists — loading existing data...\n")


def load_from_csv(filename="student_data.csv"):
    """Load student names, marks, and subjects from CSV."""
    students = []
    marks_list = []
    subjects = []

    with open(filename, mode='r') as file:
        reader = csv.reader(file)
        rows = list(reader)

        if not rows:
            raise ValueError("❌ CSV file is empty or invalid!")

        subjects = rows[0][1:]  # Exclude 'Name'

        for row in rows[1:]:
            try:
                students.append(row[0])
                marks_list.append([float(x) for x in row[1:]])
            except ValueError:
                print(f"⚠️ Skipping invalid data row: {row}")

    return students, np.array(marks_list), subjects


def enter_data_manually():
    """Allow user to manually input student data."""
    subjects = input("Enter subjects (comma-separated): ").strip().split(',')
    subjects = [s.strip().title() for s in subjects if s.strip()]

    if not subjects:
        print("❌ No subjects entered. Aborting manual entry.")
        return [], np.array([]), []

    students = []
    marks_list = []

    while True:
        name = input("\nEnter student name (or 'done' to finish): ").strip()
        if name.lower() == 'done':
            break
        if not name:
            print("⚠️ Name cannot be empty!")
            continue

        student_marks = []
        for subj in subjects:
            while True:
                try:
                    mark = float(input(f"Enter marks for {subj}: "))
                    if 0 <= mark <= 100:
                        student_marks.append(mark)
                        break
                    else:
                        print("⚠️ Enter marks between 0 and 100.")
                except ValueError:
                    print("⚠️ Invalid input! Please enter a number.")

        students.append(name)
        marks_list.append(student_marks)

    if not students:
        print("⚠️ No student data entered.")
        return [], np.array([]), []

    return students, np.array(marks_list), subjects


def analyze_data(students, marks, subjects):
    """Perform analysis and print student + class statistics."""
    totals = np.sum(marks, axis=1)
    averages = np.mean(marks, axis=1)
    std_dev = np.std(marks, axis=1)

    print("\n📊 --- Student Analysis ---")
    for i, name in enumerate(students):
        print(f"{name}: Total = {totals[i]:.2f}, Average = {averages[i]:.2f}, Std Dev = {std_dev[i]:.2f}")

    print("\n🏫 --- Class Analysis ---")
    for j, subj in enumerate(subjects):
        print(f"{subj} Average: {np.mean(marks[:, j]):.2f}")

    top_index = np.argmax(totals)
    low_index = np.argmin(totals)
    print(f"\n🏆 Top Performer: {students[top_index]} with {totals[top_index]:.2f} marks")
    print(f"⚠️ Lowest Performer: {students[low_index]} with {totals[low_index]:.2f} marks")

    # Additional overall stats
    print(f"\n📈 Overall Class Average: {np.mean(averages):.2f}")
    print(f"Highest Average: {np.max(averages):.2f}")
    print(f"Lowest Average: {np.min(averages):.2f}")

    return totals, averages, std_dev


def plot_total_marks(students, totals):
    """Bar chart showing total marks for each student."""
    plt.figure(figsize=(12, 6))
    colors = plt.cm.viridis(np.linspace(0.2, 0.8, len(students)))
    plt.bar(students, totals, color=colors, edgecolor='black')
    plt.xlabel("Students")
    plt.ylabel("Total Marks")
    plt.title("Total Marks of Students")
    plt.xticks(rotation=90)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()


def plot_subject_trends(subjects, marks):
    """Bar chart showing average marks per subject."""
    averages_per_subject = np.mean(marks, axis=0)
    plt.figure(figsize=(8, 5))
    plt.bar(subjects, averages_per_subject, color='lightgreen', edgecolor='black')
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")
    plt.title("Average Marks per Subject")
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()


def plot_pie_chart(student_name, student_marks, subjects):
    """Pie chart showing distribution of marks for a specific student."""
    plt.figure(figsize=(6, 6))
    plt.pie(student_marks, labels=subjects, autopct='%1.1f%%', startangle=140)
    plt.title(f"Marks Distribution for {student_name}")
    plt.show()


def save_to_csv(students, marks, subjects, filename="student_data.csv"):
    """Save updated student data back to CSV."""
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Name"] + subjects)
        for i, name in enumerate(students):
            writer.writerow([name] + list(marks[i]))
    print(f"\n💾 Data saved to '{filename}' successfully!\n")


# ====================================================
# MAIN PROGRAM
# ====================================================

def main():
    print("🎓 STUDENT PERFORMANCE ANALYSIS & VISUALIZATION SYSTEM")
    filename = "student_data.csv"

    # --- Choose Data Input Mode ---
    print("\nChoose Data Source:")
    print("1️⃣  Load from CSV")
    print("2️⃣  Enter data manually")

    choice = input("Enter your choice (1 or 2): ").strip()

    if choice == '1':
        create_sample_csv(filename)
        try:
            students, marks, subjects = load_from_csv(filename)
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            return
    elif choice == '2':
        students, marks, subjects = enter_data_manually()
        if len(students) == 0:
            print("❌ No data entered. Exiting program.")
            return
    else:
        print("❌ Invalid choice. Exiting.")
        return

    # --- Analysis & Visualization ---
    totals, averages, std_dev = analyze_data(students, marks, subjects)

    # 📊 Bar charts for better comparison
    plot_total_marks(students, totals)
    plot_subject_trends(subjects, marks)

    # 🥧 Optional Pie Chart
    while True:
        student_name = input("\nEnter student name for pie chart (or 'no' to skip): ").strip()
        if student_name.lower() == 'no':
            break
        if student_name in students:
            index = students.index(student_name)
            plot_pie_chart(student_name, marks[index], subjects)
        else:
            print("⚠️ Student not found! Try again.")

    # --- Optional Save ---
    save_choice = input("\nDo you want to save data to CSV? (yes/no): ").lower()
    if save_choice == 'yes':
        save_to_csv(students, marks, subjects, filename)

    input("\n✅ Press Enter to exit...")


# ====================================================
# RUN PROGRAM
# ====================================================

if __name__ == "__main__":
    main()
