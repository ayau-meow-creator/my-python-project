#статистикалық әдістер 4 сро

class Math:
    @staticmethod  # Статикалық әдіс
    def add(a, b):
        # Бұл әдіс объект пен класстың ешқандай қасиетін қолданбайды
        # логикасы классқа байланысты,бірақ класқа керегі жоқ
        return a + b

print(Math.add(2, 3))  # 5

#2
class Test:
    @classmethod
    def info(cls):
        # cls — класс өзіне сілтеме, класстың атрибуттарына
        # қол жеткізуге мүмкіндік береді
        print("Класс аты:", cls.__name__)

    @staticmethod
    def greet():
        # Статикалық әдіс, объект пен класстың атрибуттарына қатынаспайды
        print("Сәлем!")

#3
class Person:
    def __init__(self, name, age):
        # негізгі конструк
        self.name = name
        self.age = age

    @classmethod
    def from_birth_year(cls, name, birth_year):
        # Альтернативті Класстың әдісі
        # арқылы бірнеше түрлі тәсілмен объектіні жасау

        age = 2025 - birth_year

        return cls(name, age)

p = Person.from_birth_year("Аyau", 2006)
print(p.name)
print(p.age)

#4
class Test:
    x = 5

    @staticmethod
    def foo():
        # Статикалық әдіс self немесе cls параметрін алмайды,
        # сондықтан класстың атрибуттарына қол жеткізе алмайды.
        # print(self.x) десек қате
        return "Класс атрибуттарына қолжетімсіз"

print(Test.foo())
  #5
class Example:
    @classmethod
    def cl_method(cls):
        # Класс әдісі, cls арқылы класстың атауын немесе атрибуттарын алуға болады
        print("Класс аты:", cls.__name__)

    @staticmethod
    def st_method():
        # Статикалық әдіс, ешқандай параметр алмайды және класс күйін қолданбайды
        print("Статикалық әдіс")
#6 @staticmethod — қарапайым және объектінің күйіне тәуелді емес
# функцияларды топтастыруға мүмкіндік береді.

#classmethod — класстың жалпы күйін басқаруға,
# атрибуттарын оқып, жаңартуға мүмкіндік береді.

#7
class Utils:
    @staticmethod
    def say_hello(name):
        # Пайдаланушыға сәлем жолдайды
        return f"Сәлем, {name}!"

    @classmethod
    def info(cls): 
        # Класс туралы ақпарат қайтарады
        return f"{cls.__name__} — утилиталық класс"

print(Utils.say_hello("ayau"))
print(Utils.info())

#8
class Counter:
    count = 0  # Барлық объектілер үшін ортақ айнымалы

    def __init__(self):
        # Әр жаңа объект пайда болғанда, санды көбейтеміз
        Counter.count += 1

    @classmethod
    def get_count(cls):
        # Жалпы объектілер санын қайтарады
        return cls.count

a = Counter()
b = Counter()
print(Counter.get_count())  # 2 - екі объект жасалды



