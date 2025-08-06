class Student:
    def __init__(self, name, course, country="Nepal"):  # constructor
        self.name = name
        self.course = course
        self.country = country

    def greet(self):
        return f"Hello I am {self.name}"


palsang = Student("Palsang", "Python")
asutosh = Student("Asutosh", "Java", "UK")

print(palsang.course, palsang.name, palsang.country)
print(asutosh.name, asutosh.country)
print(asutosh.greet())


# inheritance


class People:  # Parent class
    def __init__(self, name, dob):
        self.name = name
        self.dob = dob

    @property  # as a attribute instead of doing function {.age() } you can do .age
    def age(self):
        return 2024 - self.dob

    def greet(self):
        return f"Hello I am {self.name} and I am {self.age} years old"


class Student(People):  # Child Class  #single Inheritance
    def __init__(self, name, dob, course):
        super().__init__(name, dob)  # super = parent bata inherit gareko
        self.course = course


abhishu = Student("Abhishu", 2000, "Python")
asutosh = People("Asutosh", 1999)


print(abhishu.age)


class Player:
    def __init__(self, country):
        self.country = country

    def play(self):
        return f"Playing for {self.country} "


class Footballer(
    People, Player
):  # Multiple Inheritance # parent multiple xa tei bhaera super use nagareko
    def __init__(self, name, dob, country, club):
        People.__init__(self, name, dob)
        Player.__init__(self, country)
        self.club = club

    def shoot(self):
        return f"{self.name} is shooting"


a = Footballer("Abhishu", 2003, "Nepal", "Manchester United")

print(a.shoot())


class Captain(Footballer):  # multi-level inheritance captain>Footballer>People,PLayer
    pass


# Polymorphism


class American:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello {self.name}"


class Nepali:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Namaste {self.name}"


def talk(obj):
    return obj.greet()


harry = American("Harry")
hari = Nepali("Hari")

print(talk(harry))
print(talk(hari))


# operator overloading

print(5 + 2)
print("5" + "2")  # "+" le multiple kaam garyo


class People:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):  # __str__ = print()
        return f"{self.name} is {self.age} year"

    def __gt__(self, other):  # __gt__ = greaterthan (>)
        return self.age > other.age


rabin = People("Rabin", 25)
alisan = People("Alisan", 24)

if rabin < alisan:
    print(rabin)
else:
    print(alisan)


class Account:
    def __init__(self, name, number, balance=0):
        self.name = name
        self.number = number
        self.__balance = balance  # __balance = private

    def get_balance(self):
        return self.__balance

    def set_balance(self, new_balance):
        self.__balance = new_balance


account_1 = Account("Rabindra", "0890sfd", 10000)
print(account_1)
