class students:
    student_score = 0
    def __init__(self, fullname, lastname, student_score):
        self.fullname = input("Enter full name: ")
        self.lastname = input("Enter last name: ")
        self.student_score = student_score
        
    def details(self):
        return f"Full Name: {self.fullname}\nLast Name: {self.lastname}\nStudent Score: {self.student_score}"
    def add_score(self, score):
        self.student_score += score
        return f"New Score for {self.fullname} {self.lastname}: {self.student_score}"
    def total_score(self):
        return f"Total Score for {self.fullname} {self.lastname}: {self.student_score}"
    def highest_score(self):
        return f"Highest Score for {self.fullname} {self.lastname}: {self.student_score}"
    def lowest_score(self):
        return f"Lowest Score for {self.fullname} {self.lastname}: {self.student_score}"

fullname = input("Enter full name: ")
lastname = input("Enter last name: ")
student_score = int(input("Enter student score: "))
students = students(fullname, lastname, student_score)

print("Student Score Details")
print(students.add_score)
print(students.total_score)
print(students.highest_score)
print(students.lowest_score)

print("Full Name:", students.details())
print("Total Score:", students.total_score())
print("Highest Score:", students.highest_score())
print("Lowest Score:", students.lowest_score())