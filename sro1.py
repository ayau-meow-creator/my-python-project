# 1. Класс пен объект
class Student:
    def __init__(self, name):
        self.name = name

s = Student("Aruzhan")
print(s.name)
# Класс үлгі, объект нақты экземпляры


# 2. Python-да класс жариялау
class Car:
    def __init__(self, model):
        self.model = model

c = Car("BMW")
print(c.model)
# class кілт сөзі қолданылады


# 3. Атрибуттар
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person("Ayaulym", 18)
print(p.name, p.age)
# Атрибут – объектінің , бәріне ортвқ кластын қасиеті ,экзем тек бір обектіге арналған


# 4. Метод рөлі
class Math:
    def square(self, x):
        return x * x

m = Math()
print(m.square(5))
# Метод – объект орындайтын әрекет, деф арқылы анықталады


# 5. Конструктор инит обект құрылғанда автоматты түрде атриб иннициализациялау
class Book:
    def __init__(self, title):
        self.title = title

b = Book("Python")
print(b.title)
# __init__ бастапқы мәнді береді


# 6. Объект құру және атрибуттарды инициализациялау
class Animal:
    def __init__(self, kind, age):
        self.kind = kind
        self.age = age

a = Animal("Dog", 3)
print(a.kind, a.age)
# Объект құрып, мән береміз


# 7. Неге ООП пайдалы
class Phone:
    def __init__(self, model):
        self.model = model
    def call(self, number):
        print(f"{self.model} is calling {number}")

ph = Phone("iPhone")
ph.call("87771234567")
# Қайта қолдануға ыңғайлы,түсінікті бағдарлама қүрылымын жасауға болады





# 9. Объект өмірлік циклі
class Temp:
    def __init__(self):
        print("Object created")
    def __del__(self):
        print("Object deleted")

t = Temp()
del t
# Туу -> қолдану -> жою


# 10.  класс тиімді бір рет жазып бір неше рет қолдана беруге болады ,
class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h

r = Rectangle(5, 4)
print("Area:", r.area())
# қасиеттері бірдей лбектілерді қайталап жасау керек болғанда

# 11. Қайталануды азайту
class Worker:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def info(self):
        return f"{self.name} earns {self.salary}"

w1 = Worker("Ali", 200000)
w2 = Worker("Dana", 250000)
print(w1.info())
print(w2.info())
# Бірдей үлгідегі кодты қысқартады