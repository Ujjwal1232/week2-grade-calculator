# Student Grade Calculator
# Week 2 Project - Control Flow & Data Structures
# Name: Ujjwal Patel

from colorama import Fore, Style, init
init(autoreset=True)

# Grade calculation
def calculate_grade(avg):
    if avg >= 90:
        return 'A', 'Excellent!'
    elif avg >= 80:
        return 'B', 'Very Good!'
    elif avg >= 70:
        return 'C', 'Good'
    elif avg >= 60:
        return 'D', 'Needs Improvement'
    else:
        return 'F', 'Failed'

# Color mapping
def get_color(grade):
    if grade == 'A':
        return Fore.GREEN
    elif grade == 'B':
        return Fore.CYAN
    elif grade == 'C':
        return Fore.YELLOW
    else:
        return Fore.RED

# Input validation
def get_valid_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            else:
                print(Fore.RED + "Enter marks between 0 and 100")
        except:
            print(Fore.RED + "Invalid input! Enter a number.")

def main():
    print("=" * 50)
    print("     STUDENT GRADE CALCULATOR")
    print("=" * 50)

    # Number of students
    while True:
        try:
            n = int(input("Enter number of students: "))
            if n > 0:
                break
            else:
                print(Fore.RED + "Enter a positive number!")
        except:
            print(Fore.RED + "Invalid input!")

    names = []
    results = []

    # Collect data
    for i in range(n):
        print(f"\n--- Student {i+1} ---")

        name = input("Enter name: ")
        while name.strip() == "":
            print(Fore.RED + "Name cannot be empty!")
            name = input("Enter name: ")

        m1 = get_valid_number("Math: ")
        m2 = get_valid_number("Science: ")
        m3 = get_valid_number("English: ")

        avg = (m1 + m2 + m3) / 3
        grade, comment = calculate_grade(avg)

        names.append(name)
        results.append({
            "average": avg,
            "grade": grade,
            "comment": comment
        })

    # Display table
    print("\n" + "=" * 60)
    print("RESULT SUMMARY")
    print("=" * 60)
    print(f"{'Name':<15} {'Avg':>6} {'Grade':>8}   Comment")
    print("-" * 60)

    for i in range(n):
        color = get_color(results[i]['grade'])
        print(f"{names[i]:<15} {results[i]['average']:>6.1f} "
              f"{color}{results[i]['grade']:>8}{Style.RESET_ALL}   {results[i]['comment']}")

    # Statistics
    averages = [r['average'] for r in results]

    class_avg = sum(averages) / len(averages)
    highest = max(averages)
    lowest = min(averages)

    high_index = averages.index(highest)
    low_index = averages.index(lowest)

    print("\n" + "=" * 50)
    print(Fore.MAGENTA + "CLASS STATISTICS")
    print("=" * 50)

    print(f"Total Students: {n}")
    print(Fore.BLUE + f"Class Average: {class_avg:.2f}")
    print(Fore.GREEN + f"Highest: {highest:.2f} ({names[high_index]})")
    print(Fore.RED + f"Lowest: {lowest:.2f} ({names[low_index]})")

    print("\nThank you for using the program!")

if __name__ == "__main__":
    main()