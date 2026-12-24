# Accept student details from the user with appropriate type conversions
name = input("Enter student name: ")
reg_no = int(input("Enter register number: "))
age = int(input("Enter age: "))
department = input("Enter department: ")
cgpa = float(input("Enter CGPA: "))
scholarship_input = input("Scholarship eligible (True/False): ")
scholarship = scholarship_input.strip().lower() == "true"

# Display the student profile
print("--------- STUDENT PROFILE ---------")
print("Student Name:", name)
print("Register Number:", reg_no)
print("Age:", age)
print("Department:", department)
print("CGPA:", cgpa)
print("Scholarship Eligible:", scholarship)

# Display the data types of each variable
print("--------- DATA TYPES ---------")
print("Name:", type(name))
print("Register Number:", type(reg_no))
print("Age:", type(age))
print("Department:", type(department))
print("CGPA:", type(cgpa))
print("Scholarship:", type(scholarship))
#INPUT
Enter student name: Asha
Enter register number: 240101
Enter age: 20
Enter department: CSE
Enter CGPA: 8.75
Scholarship eligible (True/False): True
#OUTPUT
--------- STUDENT PROFILE ---------
Student Name: Asha
Register Number: 240101
Age: 20
Department: CSE
CGPA: 8.75
Scholarship Eligible: True
--------- DATA TYPES ---------
Name: <class 'str'>
Register Number: <class 'int'>
Age: <class 'int'>
Department: <class 'str'>
CGPA: <class 'float'>
Scholarship: <class 'bool'>
