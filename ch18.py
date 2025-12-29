class employee:
    def __init__(self, name, salary):
     #   self.name= name this is a public anyone can change.
     # self._name this is acessing by conversation.
     self.__name= name
     self.__salary = salary

    def get_name(self):
       return self.__name
    def get_salary(self):
       return self.__salary
    def set_salary(self, euro):
       if 0 <= euro <= 2000:
        self.__salary = euro
       else:
          print("Then You are not a student.")
e= employee()
    