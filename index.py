# Student Management System

students = []
running = True

print("===== Student Management System =====")
print("1. Add Student")
print("2. View Students")
print("3. Search Student")
print("4. Update Student")
print("5. Delete Student")
print("6. Save & Exit")

while running:
    choice = input("\nEnter your choice: ")
    
    if choice not in ['1','2','3','4','5','6']:
        print("Invalid choice. Please try again.")
        continue
    
    elif choice == '1':
        # Add Student
        row = []
        id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        age = input("Enter Student Age: ")
        course = input("Enter Student Course: ")
        marks = input("Enter Student Marks: ")
        
        row.append(id)
        row.append(name)
        row.append(age)
        row.append(course)
        row.append(marks)
        
        students.append(row)
        print("Student added successfully!")
    
    elif choice == '2':
        # View Students
        if not students:
            print("No students to display.")
        else:
            print("\nID\tName\tAge\tCourse\tMarks")
            for student in students:
                print(f"{student[0]}\t{student[1]}\t{student[2]}\t{student[3]}\t{student[4]}")
    
    elif choice == '3':
        # Search Student
        search_name = input("Enter the name of the student to search: ")
        searched_user = []
        is_found = False
        
        for student in students:
            if student[1].lower() == search_name.lower():
                searched_user.append(student)
                is_found = True
        
        if not is_found:
            print("Student not found.")
        else:
            print("\nID\tName\tAge\tCourse\tMarks")
            for student in searched_user:
                print(f"{student[0]}\t{student[1]}\t{student[2]}\t{student[3]}\t{student[4]}")
    
    elif choice == '4':
        # Update Student
        update_id = input("Enter Student ID to update: ")
        is_found = False
        
        for student in students:
            if student[0] == update_id:
                is_found = True
                print("What do you want to update?")
                print("1. Name  2. Age  3. Course  4. Marks")
                update_choice = input("Enter choice: ")
                
                if update_choice == '1':
                    student[1] = input("Enter new Name: ")
                elif update_choice == '2':
                    student[2] = input("Enter new Age: ")
                elif update_choice == '3':
                    student[3] = input("Enter new Course: ")
                elif update_choice == '4':
                    student[4] = input("Enter new Marks: ")
                else:
                    print("Invalid choice.")
                    break
                
                print("Student details updated successfully!")
                break
        
        if not is_found:
            print("Invalid Student ID.")
    
    elif choice == '5':
        # Delete Student
        delete_id = input("Enter Student ID to delete: ")
        is_found = False
        
        for i, student in enumerate(students):
            if student[0] == delete_id:
                students.pop(i)
                is_found = True
                print("Student deleted successfully!")
                break
        
        if not is_found:
            print("Invalid Student ID.")
    
    elif choice == '6':
        # Save & Exit
        print("Saving data and exiting...")
        running = False

print("Program ended.")
