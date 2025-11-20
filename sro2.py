# 1
class Student:
    def __init__(self, name, age):
        # Инкапсуляция – деректерді жасыру
        self.__name = name   # жеке (private) қасиет
        self.__age = age     # жеке (private) қасиет

    # Getter қол жеткізу)
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    # Setter  деректерді өзгерту
    def set_age(self, new_age):
        if new_age > 0:
            self.__age = new_age
        else:
            print("Жас қате!")

    # __eq__ салыстыру
    def __eq__(self, other):
        return self.__name == other.__name and self.__age == other.__age

    #  шығару
    def __str__(self):
        return f"Студент: {self.__name}, жас: {self.__age}"


# мысал
s1 = Student("Аяулым", 18)
s2 = Student("Айберік", 17)
s3 = Student("Аяулым", 18)

print(s1)
print(s1 == s3)  #__eq__
print(s1 == s2)

# Инкапсуляцияны  қолданамыз
print(s1.get_name())  #алу
s1.set_age(19)        # өзгерту
print(s1.get_age())   # 19





# 3. Арнайы әдістер
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student(name={self.name}, age={self.age})"


    def __len__(self):
        return self.age

    # жастарын қосу
    def __add__(self, other):
        return self.age + other.age

    # Индекс арқылы қол жеткізу
    def __getitem__(self, index):
        return (self.name, self.age)[index]


# Пайдалану
s1 = Student("Aяулым", 19)
s2 = Student("Айберік", 17)

print(s1)
print(len(s1))
print(s1 + s2)  # __add__
print(s1[0])  # __getitem__
print(s1[1])  # __getitem__


   #9 cұрақ
class Student:
    def __init__(self, name):
        self.name = name

s = Student("Ayan")
print(s)       # __repr__ анықталмаған <__main__.Student object at 0x...>

# 10
print("10 dir(), vars() және __dict__ ")
class Student:
    def __init__(self, name, age):
        self.__name = name  # private (инкапсуляция)
        self.age = age

s = Student("Ayan", 20)

print(dir(s))       # Барлық атрибуттар тізімі
print(vars(s))      # {'_Student__name': 'Ayan', 'age': 20}
print(s.__dict__)   # {'_Student__name': 'Ayan', 'age': 20}

# Private атрибутқа да жетуге болады
print(s._Student__name)  # → "Ayan"


# 11
print("11__getattr__, __setattr__, __delattr__ ")
class Student:
    def __init__(self, name):
        self.name = name  # __setattr__ арқылы орнатылады

    def __getattr__(self, attr):
        # Атрибут табылмаса шақырылады
        return f"{attr} деген қасиет жоқ!"

    def __setattr__(self, attr, value):
        # Атрибут орнатылғанда жұмыс істейді
        print(f"{attr} = {value} орнатылды")
        super().__setattr__(attr, value)

    def __delattr__(self, attr):
        # Атрибут өшірілгенде жұмыс істейді
        print(f"{attr} өшірілді")
        super().__delattr__(attr)

s = Student("Ayan")
print(s.age)        # __getattr__ → age деген қасиет жоқ!
s.age = 20          # __setattr__ → age = 20 орнатылды
del s.age           # __delattr__ → age өшірілді
