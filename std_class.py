class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def display_info(self):
        print(f"Name: {self.name}, Roll: {self.roll_number}, Marks: {self.marks}")


s1 = Student("Alice", 101, 85)
s1.display_info()
