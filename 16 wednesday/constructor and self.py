class Student:
    # Constructor
    def __init__(self, name, roll_no, department, mark):
        self.name = name
        self.roll_no = roll_no
        self.department = department
        self.mark = mark

    # Display student details
    def display(self):
        print("\n--- Student Details ---")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Department:", self.department)
        print("Mark:", self.mark)

        if self.mark >= 50:
            print("Result: Pass")
        else:
            print("Result: Fail")

    # Update student mark
    def update_mark(self, new_mark):
        self.mark = new_mark
        print("Mark updated successfully!")


# Create objects
student1 = Student("Priya", 101, "CSE IoT", 85)
student2 = Student("Ramya", 102, "CSE", 45)

# Display details
student1.display()
student2.display()

# Update mark
student2.update_mark(75)

# Display updated details
student2.display()
