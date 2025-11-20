# main.py
from student_module import Student

# Объектілер құру
s1 = Student("Аяулым", 18)
s2 = Student("Айберік", 17)
s3 = Student("Аяулым", 18)

# __str__ және __eq__ тексеру
print(s1)
print(s1 == s3)
print(s1 == s2)

# Инкапсуляция пайдалану
print(s1.get_name()) #алу
s1.set_age(19)  #өзгерту
print(s1.get_age())

# Магиялық әдістер
print(len(s1))        # 19 (__len__)
print(s1 + s2)        # 36 (__add__)
print(s1[0])          # "Аяулым" (__getitem__)
print(s1[1])          # 19 (__getitem__)
