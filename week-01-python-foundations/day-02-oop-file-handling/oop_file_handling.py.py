class Student:
    def __init__(self, name , marks):
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 90 : return "A"
        if self.marks >= 75 : return "B"
        if self.marks >= 60 : return "C"
        return "D"
    
    def __str__(self):
        return f"{self.name} has score {self.marks} and get ({self.grade()})"
    
class Datastudent(Student):
        def __init__(self,name , marks ,skill):
            super().__init__(name, marks)
            self.skill = skill
        def __str__(self):
            return f"{super().__str__()} | skill: {self.skill}"

students = [Student("asha" , 61), Student("onkar",95), Student("raj",75),Student("sham",79), Datastudent("Onkar", 85, "Python")]

with open("student.txt", "w") as f:
            for s in students:
                f.write(str(s) + "\n")

with open("student.txt", "r") as f:
            print(f.read())
