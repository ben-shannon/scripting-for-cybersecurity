def student_info(student_name, student_id, module_name="Scripting for Cyber"):
    print(f"Name: {student_name}")
    print(f"ID: {student_id}")
    print(f"Module: {module_name}")


# Get values from the user
name = input("Enter your name: ")
sid = input("Enter your student ID: ")

# Print what was entered
print("\nYou entered:")
print(f"Name: {name}")
print(f"Student ID: {sid}")
student_info(student_id=sid, student_name=name)