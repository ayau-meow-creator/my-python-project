# Ата-аналық класс
class Transport:
    def move(self):
        print("Көлік қозғалды")

# Туынды класс
class Car(Transport):
    def honk(self):
        print(" Бип-бип!")

car = Car()
car.move()   # Transport класынан алды
car.honk()   # Өзінің әдісі

#2

class Teacher:
    def role(self):
        print("Мен мұғаліммін")

class Student(Teacher):
    def study(self):
        print("Мен сабақ оқып жатырмын")

st = Student()
st.role()
st.study()


#Әдісті қайта анықтау (override)
class Device:
    def info(self):
        print("Бұл құрылғы")

class Phone(Device):
    def info(self):   # қайта анықтау
        print("Бұл телефон")

p = Phone()
p.info()

#  4 super ата аналық кластың әдістерін туынды класс ішінде шақыруға мүмкіндік береді
class Person:
    def __init__(self, name):
        self.name = name

    def show(self):
        print("Аты:", self.name)

class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)   # ата-аналық конструкторды шақыру
        self.grade = grade

    def show(self):
        super().show()           # ата-аналық show()
        print("Сынып:", self.grade)

s = Student("Айгүл", 10)
s.show()


#5-6 Полиморфизм – әртүрлі кластарда бірдей атаулы әдістердің әртүрлі әрекет етуі.
class Bus:
    def transport(self):
        print("Автобус жолаушы тасиды")

class Truck:
    def transport(self):
        print("Жүк машинасы жүк тасиды")

vehicles = [Bus(), Truck()]

for v in vehicles:
    v.transport()   # Әрқайсысы өз жұмысын орындайды



#  7-8 abc модулі арқылы абстрактілі класс
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, a):
        self.a = a

    def area(self):
        return self.a * self.a
#Shape абстрактілі класының ішінде тек әдістің "қаңқасы" бар.
# Туынды класс (Square) міндетті түрде area() әдісін жазады.

#99999  бірдей әдіс ата-аналық кластарда болса,
# қайсысы орындалатынын анықтау керек
class Camera:
    def feature(self):
        print("Фотосурет түсіреді")

class Phone:
    def feature(self):
        print("Қоңырау шалады")

class SmartPhone(Camera, Phone):   # екі класстан мұрагерлік
    pass

sp = SmartPhone()
sp.feature()   # MRO бойынша Camera шақырылады
#Артықшылығы – әртүрлі мүмкіндіктерді бір жерге жинақтауға болады.
# Қиындығы – бірдей әдіс ата-аналық кластарда болса,
# қайсысы орындалатынын анықтау керек болады.


# 10mro() әдісі қай кластар кезекпен тексерілетінін көрсетеді.
# Бұл әдіс іздеу тәртібін түсінуге көмектеседі.
# алдымен ағымдағы класс тексеріледі,
# Содан кейін солдан оңға қарай ата-аналық кластар,
#  Соңында object класына дейін барады
print(SmartPhone.mro())
[SmartPhone, Camera, Phone, object]


#11   Полиморфизм + интерфейстер
#Course интерфейсі арқылы әртүрлі пәндер (Physics, History) қосылады.
from abc import ABC, abstractmethod
class Course(ABC):
    @abstractmethod
    def info(self): pass

class Physics(Course):
    def info(self): print("Физика курсы")

class History(Course):
    def info(self): print("Тарих курсы")

courses = [Physics(), History()]

for c in courses:
    c.info()

class Course(ABC):
    @abstractmethod
    def info(self):
        pass

class Math(Course):
    def info(self):
        print("Бұл математика курсы")

m = Math()
m.info()
#Жүйеге жаңа объект қосу үшін бар кодты өзгертудің қажеті жоқ.
# Жаңа класс жазып, интерфейстегі әдістерді жүзеге асырсақ жеткілік
