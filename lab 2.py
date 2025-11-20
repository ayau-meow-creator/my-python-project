class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self, other):
        return self.name == other.name and self.age == other.age

# Объектілер құру
s1 = Student("Ali", 20)
s2 = Student("Ali", 20)
s3 = Student("Dana", 22)

print(s1 == s2)
print(s1 == s3)  