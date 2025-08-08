# WAP a python program for a student to store its name, registration number, and marks in 5 subjects.
# getpercent() and getResult() methods to calculate percentage and result respectively.

class student:
    def __init__(self, name, reg_no):
        self.name = name
        self.reg_no = reg_no
        self.marks = []


    def add_marks(self, marks):
        if len(marks) != 5:
            self.marks.append(marks)

    def get_percent(self):
        if not self.marks:
            return "No marks available to calculate percentage."
        else:
            total_marks = sum(self.marks)
            percentage = (total_marks / 500) * 100
            return f"Percentage: {percentage:.2f}%"
        
    def get_result(self):
        if not self.marks:
            return "No marks available to determine result."
        else:
            if all(mark >= 40 for mark in self.marks):
                return "Result: Pass"
            else:
                return "Result: Fail"


o = student("John Doe", "12345")
o.add_marks([85, 90, 78, 88, 92])

if __ name == "__main__":
    print(f"Student Name: {o.name}")
    print(f"Registration Number: {o.reg_no}")
    print(o.get_percent())
    print(o.get_result())