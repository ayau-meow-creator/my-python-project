from employee import Employee, Manager

# Jalpy jumysshy
print("EMPLOYEE")
n = input("name: ")
r = int(input("rate: "))
h = int(input("hours: "))

e = Employee(n, r)    # object jasau
e.set_hours(h)        # sagat ornatamyz
print("salary:", e.calculate_salary())

# Manager
print("\nMANAGER")
n = input("name: ")
r = int(input("rate: "))
h = int(input("hours: "))
b = int(input("bonus: "))

m = Manager(n, r, b)  # object jasau
m.set_hours(h)        # sagat ornatamyz
print("salary:", m.calculate_salary())

