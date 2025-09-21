class Teacher:
    def __init__(self,name,subject):
        self.name = name
        self.subject = subject

    def introduce(self):
        print(f"Hello my name is {self.name} and I teach {self.subject}")


class MathTeacher(Teacher):
    def __init__(self,name,solving_problems):
        super().__init__(name,subject="Math")
        self.solving_problems = solving_problems

    def solving_problems(self):
        print("Solving math problems")

    def introduce(self):
        super().introduce()
        print("I am a Math teacher")


teacher1 = Teacher("Alice","Math")
teacher1.introduce()

    