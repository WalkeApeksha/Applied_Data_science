
# ==========================================
# PYTHON DATA SCIENCE BASICS
# ==========================================

# 1. PYTHON DATA TYPES
print("\n--- PYTHON DATA TYPES ---")

a = 10
b = 10.5
name = "Apeksha"
is_student = True
c = 2 + 3j

print("Integer:", a, type(a))
print("Float:", b, type(b))
print("String:", name, type(name))
print("Boolean:", is_student, type(is_student))
print("Complex:", c, type(c))


# 2. PYTHON LIST
print("\n--- PYTHON LIST ---")

fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Original List:", fruits)
print("First Element:", fruits[0])

fruits.append("Grapes")
print("After Adding:", fruits)

fruits.remove("Banana")
print("After Removing:", fruits)

fruits[1] = "Papaya"
print("After Updating:", fruits)

print("List Elements:")
for fruit in fruits:
    print(fruit)


# 3. PYTHON TUPLE
print("\n--- PYTHON TUPLE ---")

numbers = (10, 20, 30, 40, 50)

print("Tuple:", numbers)
print("First Element:", numbers[0])
print("Length:", len(numbers))
print("Count of 20:", numbers.count(20))
print("Index of 30:", numbers.index(30))

print("Tuple Elements:")
for num in numbers:
    print(num)


# 4. PYTHON DICTIONARY
print("\n--- PYTHON DICTIONARY ---")

student = {
    "name": "Apeksha",
    "age": 20,
    "course": "Data Science",
    "marks": 90
}

print("Original Dictionary:", student)
print("Student Name:", student["name"])

student["city"] = "Ahilyanagar"
student["marks"] = 95

print("Updated Dictionary:", student)

student.pop("age")

print("After Removing Age:", student)

for key, value in student.items():
    print(key, ":", value)


# 5. PYTHON WHILE LOOP
print("\n--- WHILE LOOP ---")

i = 1

while i <= 5:
    print(i)
    i += 1


# 6. PYTHON FOR LOOP
print("\n--- FOR LOOP ---")

for i in range(1, 6):
    print(i)

print("Fruits using For Loop:")

for fruit in fruits:
    print(fruit)


# 7. PYTHON OPERATORS
print("\n--- PYTHON OPERATORS ---")

x = 10
y = 5

# Arithmetic Operators
print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Modulus:", x % y)
print("Power:", x ** y)
print("Floor Division:", x // y)

# Comparison Operators
print("Greater Than:", x > y)
print("Less Than:", x < y)
print("Equal:", x == y)
print("Not Equal:", x != y)

# Logical Operators
print("AND:", x > 5 and y < 10)
print("OR:", x > 15 or y < 10)
print("NOT:", not(x > y))

# Assignment Operators
z = 10
z += 5
print("Assignment:", z)

# Membership Operators
print("Apple in Fruits:", "Apple" in fruits)
print("Banana not in Fruits:", "Banana" not in fruits)


# 8. PYTHON OOP
print("\n--- PYTHON OOP ---")

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Creating Object
s1 = Student("Apeksha", 20)

# Calling Method
s1.display()


# OOP INHERITANCE
print("\n--- INHERITANCE ---")

class Animal:

    def sound(self):
        print("Animal makes sound")


class Dog(Animal):

    def bark(self):
        print("Dog barks")


d = Dog()
d.sound()
d.bark()


print("\n--- ALL PROGRAMS EXECUTED SUCCESSFULLY ---")
