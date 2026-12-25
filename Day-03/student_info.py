#Create a dictionary of student information

Student_info = {
    "fullName" : "Amina Bello",
    "regNo" : "ABC/OO/XYZ/00000",
    "department" : "Information Technology",
    "phoneNo" : "00000000000",
    "email_address" : "student@example.come"
}

for key, value in Student_info.items():
    print(f"{key}: {value}")