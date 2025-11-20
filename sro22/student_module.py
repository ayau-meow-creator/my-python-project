

class Student:
    def __init__(self, name, age):
        # Инкапсуляция – деректерді жасыру
        self.__name = name   # private
        self.__age = age     # private

    # Getter
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    # Setter
    def set_age(self, new_age):
        if new_age > 0:
            self.__age = new_age
        else:
            print("Жас қате!")

    # __eq__ салыстыру
    def __eq__(self, other):
        return self.__name == other.__name and self.__age == other.__age

    # __str__ шығару
    def __str__(self):
        return f"Студент: {self.__name}, жас: {self.__age}"

    #  арнайы әдістер
    def __len__(self):
        return self.__age

    # қосу
    def __add__(self, other):
        return self.__age + other.__age

    # индекс арқылы
    def __getitem__(self, index):
        return (self.__name, self.__age)[index]
