class Person:
    def __init__(self, age):
        self.__age = 0
        self.set_age(age)
    def get_age(self):
        return self.__age
    def set_age(self, age):
        if 0 <= age <= 120:
            self.__age = age
        else:
            print("Invalid age")

person = Person(21)
print(person.get_age())
person.set_age(150)
print(person.get_age())
