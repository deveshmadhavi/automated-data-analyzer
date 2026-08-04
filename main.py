from utils import (
    load_data,
    calculate_average,
    get_top_performers,
    identify_at_risk,
    calculate_department_averages
)


data = load_data("data.csv")


while True:

    print("\n========================================")
    print("       AUTOMATED DATA ANALYZER")
    print("========================================")
    print("1. Display Summary Statistics")
    print("2. View Top Performers")
    print("3. View At-Risk Students")
    print("4. View Department Averages")
    print("5. Export Report")
    print("6. Exit")

    choice = input("\nEnter your choice: ")


    if choice == "1":

        average = calculate_average(data)

        print("\n----- SUMMARY STATISTICS -----")
        print("Total Students:", len(data))
        print("Average Score:", round(average, 2))


    elif choice == "2":

        top_students = get_top_performers(data)

        print("\n----- TOP PERFORMERS -----")

        for student in top_students:
            print(student["Name"], "-", student["Score"])


    elif choice == "3":

        at_risk = identify_at_risk(data)

        print("\n----- AT-RISK STUDENTS -----")

        for student in at_risk:
            print(
                student["Name"],
                "- Score:",
                student["Score"],
                "- Attendance:",
                student["Attendance"]
            )


    elif choice == "4":

        department_averages = calculate_department_averages(data)

        print("\n----- DEPARTMENT AVERAGES -----")

        for department, average in department_averages.items():
            print(department, "-", round(average, 2))


    elif choice == "5":

        average = calculate_average(data)
        top_students = get_top_performers(data)
        at_risk = identify_at_risk(data)
        department_averages = calculate_department_averages(data)

        with open("summary_report.txt", "w") as file:

            file.write("========================================\n")
            file.write("       AUTOMATED DATA ANALYZER\n")
            file.write("========================================\n\n")

            file.write("SUMMARY STATISTICS\n")
            file.write("----------------------------------------\n")
            file.write(f"Total Students: {len(data)}\n")
            file.write(f"Average Score: {round(average, 2)}\n\n")

            file.write("TOP PERFORMERS\n")
            file.write("----------------------------------------\n")

            for student in top_students:
                file.write(
                    f"{student['Name']} - {student['Score']}\n"
                )

            file.write("\nAT-RISK STUDENTS\n")
            file.write("----------------------------------------\n")

            for student in at_risk:
                file.write(
                    f"{student['Name']} - "
                    f"Score: {student['Score']} - "
                    f"Attendance: {student['Attendance']}\n"
                )

            file.write("\nDEPARTMENT AVERAGES\n")
            file.write("----------------------------------------\n")

            for department, average in department_averages.items():
                file.write(
                    f"{department} - {round(average, 2)}\n"
                )

        print("\nReport exported successfully!")


    elif choice == "6":

        print("\nThank you for using Automated Data Analyzer.")
        break


    else:

        print("\nInvalid choice. Please enter 1-6.")

        