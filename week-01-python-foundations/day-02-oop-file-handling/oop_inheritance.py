class Employee:
    def __init__(self, name , salary):
        self.name = name
        self.salary = salary

    def show(self):
        print(f"{self.name} has {self.salary} salary")

class Manager(Employee):
    def __init__(self, name , salary, team_size):
        super().__init__(name , salary)
        self.team_size  = team_size

    def show(self):
        print(f"{self.name} has {self.salary} salary and team size is {self.team_size}.")


o = Manager("onkar", 500000, 5)
y = Manager("yash", 500000, 8)
s = Manager("sujit", 500000, 6)


o.show()
s.show()
y.show()


with open("notes.txt", "w") as f:
    f.write("Python is easy\n")
    f.write("OOP is powerful\n")
    f.write("Practice daily\n")

with open("notes.txt") as f:
    lines = f.readlines()
    for i, line in enumerate(lines, 1):
        print(f"{i}. {line.strip()}")

    

with open("notes.txt") as f:
    lines = f.readlines()
    print(len(lines))


with open("data.csv", "w") as f:
    f.write("name,marks\n")
    f.write("Asha,92\n")
    f.write("Rahul,71\n")
    f.write("Onkar,85\n")

with open("data.csv") as f:
    lines = f.readlines()[1:]  # header skip karo
    for line in lines:
        name, marks = line.strip().split(",")
        print(name)