#It will create List of students

students = [
    {"roll": "101", "name": "Bunny", "marks": "95"},
    {"roll": "102", "name": "Ravi", "marks": "88"},
    {"roll": "103", "name": "Sneha", "marks": "91"},
    {"roll": "104", "name": "Anil", "marks": "76"},
    {"roll": "105", "name": "Kiran", "marks": "84"},
    {"roll": "106", "name": "Pooja", "marks": "89"},
    {"roll": "107", "name": "Rahul", "marks": "92"},
    {"roll": "108", "name": "Divya", "marks": "78"},
    {"roll": "109", "name": "Arjun", "marks": "85"},
    {"roll": "110", "name": "Neha", "marks": "90"},
    {"roll": "111", "name": "Ramesh", "marks": "67"},
    {"roll": "112", "name": "Sita", "marks": "93"},
    {"roll": "113", "name": "Vikas", "marks": "74"},
    {"roll": "114", "name": "Meena", "marks": "88"},
    {"roll": "115", "name": "Ajay", "marks": "81"},
    {"roll": "116", "name": "Priya", "marks": "95"},
    {"roll": "117", "name": "Karthik", "marks": "79"},
    {"roll": "118", "name": "Lavanya", "marks": "86"},
    {"roll": "119", "name": "Manoj", "marks": "72"},
    {"roll": "120", "name": "Swathi", "marks": "94"}
]   

 # this function to add a new student                                                            

def add_student():
    n = int(input("How many students do you want to add:"))  
    for i in range(n):
        print("\n Enter details for student", i+1)

# take input from user

    roll = input("Enter Roll Number:")
    name = input("Enter Name:")
    marks = input("Enter Marks:")

# create student dictionary

    student = {                     
        "roll": roll,
        "name": name,
        "marks": marks
    }

# add student to list

    students.append(student)
    print("Student added successfully")

# add_student()
# print(students)


# function to diplay all students list
def view_students():

    print("\n--- Student Records ---")

# loop thorugh each student and print thier details
    for student in students:
        print("Roll:", student["roll"])
        print("Name:", student["name"])
        print("Marks:", student["marks"])
        print("****************************")

# view_students()

# function to search a student by roll number
def search_student():

    roll = input("Enter roll number to search: ")

    found = False     # to check if student exists 

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found:")
            print("Roll:", student["roll"])
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            found = True
            break

    if not found:
        print("Student not found")

# function to update marks of a student 
def update_student():

    roll = input("Enter roll number to update marks: ")

    found = False

    for student in students:
        if student["roll"] == roll:

            new_marks = input("Enter new marks: ")

            student["marks"] = new_marks   # here update marks

            print("Marks updated successfully")

            found = True
            break

    if not found:
        print("Student not found")

# function to delete a student 
def delete_student():

    roll = input("Enter roll number to delete: ")

    found = False

    for student in students:
        if student["roll"] == roll:

            students.remove(student) # remove student from list

            print("Student deleted successfully")

            found = True
            break

    if not found:
        print("Student not found")

while True:           # main program loop if we run and click 1 it will add student ,click 2 view student data,click 3 search student
                      # click 4 it will update marks,click 5 we can delete student , click 6 it will exit

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        save_to_file()

    elif choice == "7":
        load_from_file()

    elif choice == "8":
        print("Exiting program...")
        break

    else:
        print("Invalid choice")

# fuction to save data to a file
def save_to_file():

    file = open("students.txt", "w")

    for student in students:
        # it will convert student data into a single line
        line = student["roll"] + "," + student["name"] + "," + student["marks"] + "\n"

        file.write(line)

    file.close()

    print("Data saved successfully")

# function to load data from a file
def load_from_file():

    try:
        file = open("students.txt", "r")

        students.clear()   # it will clear existing data

        for line in file:
            # split the line into roll, name, marks
            roll, name, marks = line.strip().split(",")

            student = {
                "roll": roll,
                "name": name,
                "marks": marks
            }

            students.append(student)

        file.close()

        print("Data loaded successfully")

    except:
        print("No file found")

print("\n===== Student Management System =====")
print("1. Add Student")
print("2. View Students")
print("3. Search Student")
print("4. Update Marks")
print("5. Delete Student")
print("6. Save to File")
print("7. Load from File")
print("8. Exit")
