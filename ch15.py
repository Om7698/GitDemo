'''
create a class employee with attributes with the name is 

'''



class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department=department
    
    def display(self):
        print(f"manager: {self.name} \n salary: {self.salary} \n Department {self.department}")

        '''
        polymorphyism:


        object of different classes to be treated as a object of a common super class
        
        1. duck typing
        2. method overriding
        3. method overloading
        4. operator method
        
        
        '''