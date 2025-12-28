class programmer:
    def __init__(self, name, salary, language, field):
        self.name=name
        self.salary = salary
        self.language= language
        self.field=field
    def Details(self):
        
        print(f"Your name is {self.name} and you know very well the programming language{self.language}, your salary is {self.salary} and you are currently working in {self.field}")
p1=programmer("Om", 60000, "Python", "Computer Science")
p1.Details()