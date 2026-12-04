
# PYTHON PRACTICALS - PROGRAMS 1 TO 10

def program_1():
    print("\nPROGRAM 1: VARIABLES AND INPUT/OUTPUT")
    name = input("Enter employee name: ")
    basic = float(input("Enter basic salary: "))

    hra = basic * 0.20
    da = basic * 0.15
    pf = basic * 0.12
    gross = basic + hra + da
    net = gross - pf

    print("Employee:", name)
    print("Basic Salary:", basic)
    print("HRA:", hra)
    print("DA:", da)
    print("PF:", pf)
    print("Gross Salary:", gross)
    print("Net Salary:", net)


def program_2():
    print("\nPROGRAM 2: OPERATORS")
    marks = []

    for i in range(5):
        marks.append(float(input("Enter mark: ")))

    total = sum(marks)
    average = total / 5
    percentage = total / 500 * 100

    print("Total:", total)
    print("Average:", average)
    print("Percentage:", percentage)

    if all(mark >= 35 for mark in marks):
        print("PASS")
    else:
        print("FAIL")


def program_3():
    print("\nPROGRAM 3: ELECTRICITY BILL")
    units = float(input("Enter units: "))

    if units < 0:
        print("Invalid units")
        return

    if units <= 100:
        bill = units * 1.50
    elif units <= 200:
        bill = 150 + (units - 100) * 2.50
    elif units <= 300:
        bill = 400 + (units - 200) * 4
    else:
        bill = 800 + (units - 300) * 6

    print("Electricity Bill:", bill)


def program_4():
    print("\nPROGRAM 4: PRIME NUMBERS")
    start = int(input("Enter starting number: "))
    end = int(input("Enter ending number: "))

    for n in range(max(2, start), end + 1):
        prime = True

        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                prime = False
                break

        if prime:
            print(n, end=" ")

    print()


def program_5():
    print("\nPROGRAM 5: FUNCTIONS")
    name = input("Enter student name: ")
    n = int(input("Enter number of subjects: "))

    if n <= 0:
        print("Invalid number of subjects")
        return

    marks = []

    for i in range(n):
        marks.append(float(input("Enter mark: ")))

    def total_marks(m):
        return sum(m)

    def average_marks(m):
        return sum(m) / len(m)

    def grade(avg):
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        elif avg >= 50:
            return "E"
        else:
            return "F"

    avg = average_marks(marks)

    print("Student:", name)
    print("Total:", total_marks(marks))
    print("Average:", avg)
    print("Grade:", grade(avg))


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def program_6():
    print("\nPROGRAM 6: FIBONACCI SERIES")
    n = int(input("Enter number of terms: "))

    if n <= 0:
        print("Enter a positive number")
        return

    for i in range(n):
        print(fibonacci(i), end=" ")

    print()


def program_7():
    print("\nPROGRAM 7: NUMPY MATRIX OPERATIONS")

    try:
        import numpy as np
    except ImportError:
        print("NumPy is not installed.")
        print("Run: %pip install numpy")
        return

    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])

    print("Matrix A:")
    print(A)

    print("Matrix B:")
    print(B)

    print("Matrix Addition:")
    print(A + B)

    print("Matrix Multiplication:")
    print(np.dot(A, B))


def program_8():
    print("\nPROGRAM 8: STRING OPERATIONS")
    text = input("Enter a string: ")

    clean = text.replace(" ", "").lower()

    if clean == clean[::-1]:
        print("Palindrome")
    else:
        print("Not a palindrome")

    vowels = 0
    consonants = 0

    for ch in text.lower():
        if ch in "aeiou":
            vowels += 1
        elif ch.isalpha():
            consonants += 1

    words = len(text.split())

    print("Vowels:", vowels)
    print("Consonants:", consonants)
    print("Words:", words)


def program_9():
    print("\nPROGRAM 9: LIST OPERATIONS")
    n = int(input("Enter number of students: "))

    if n <= 0:
        print("Invalid number")
        return

    marks = []

    for i in range(n):
        marks.append(float(input("Enter mark: ")))

    print("Maximum:", max(marks))
    print("Minimum:", min(marks))
    print("Average:", sum(marks) / n)

    marks.sort(reverse=True)
    print("Descending order:", marks)


def program_10():
    print("\nPROGRAM 10: TUPLE OPERATIONS")
    n = int(input("Enter number of employees: "))

    if n <= 0:
        print("Invalid number")
        return

    employees = []

    for i in range(n):
        emp_id = input("Enter employee ID: ")
        name = input("Enter employee name: ")
        salary = float(input("Enter salary: "))

        employees.append((emp_id, name, salary))

    search_id = input("Enter ID to search: ")

    found = False

    for emp in employees:
        if emp[0] == search_id:
            print("Employee found:", emp)
            found = True
            break

    if not found:
        print("Employee not found")

    employees.sort(key=lambda x: x[2])

    print("Employees sorted by salary:")

    for emp in employees:
        print(emp)


def run():
    while True:
        print("\n===== PYTHON PRACTICALS =====")

        for i in range(1, 11):
            print(i, ". Program", i)

        print("11. Run all programs")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        programs = {
            "1": program_1,
            "2": program_2,
            "3": program_3,
            "4": program_4,
            "5": program_5,
            "6": program_6,
            "7": program_7,
            "8": program_8,
            "9": program_9,
            "10": program_10
        }

        if choice == "0":
            print("Thank you!")
            break

        elif choice == "11":
            for function in programs.values():
                function()

        elif choice in programs:
            programs[choice]()

        else:
            print("Invalid choice")


if __name__ == "__main__":
    run()
      
