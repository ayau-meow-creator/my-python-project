

# Employee klassy
class Employee:
    def __init__(self, name, rate):
        self.name = name        # aty
        self._rate = rate       # sagat bagasy (protected)
        self.__hours = 0        # jymysta sagat (private)

    # getter - sagat alu ushin
    def get_hours(self):
        return self.__hours

    # setter - sagat beru ushin
    def set_hours(self, h):
        if h >= 0:
            self.__hours = h

    # aiylyqty esepteu ushin metod
    def calculate_salary(self):
        return self._rate * self.__hours


# Manager klassy - Employee-den murager
class Manager(Employee):
    def __init__(self, name, rate, bonus):
        super().__init__(name, rate)  # Employee qasietterin alu
        self.bonus = bonus            # kosymsha bonus

    # polimorfizm - metodty qayta jazu
    def calculate_salary(self):
        return super().calculate_salary() + self.bonus
