# Python Basics
# Pick a lesson, read the short explanation, and see the code run.


def show(code):
    """Print the example code, then run it so you can see the output."""
    print("\nCODE:")
    for line in code.strip().split("\n"):
        print("    " + line)
    print("\nOUTPUT:")
    exec(code)


def lesson_print():
    print("\n=== LESSON 1: PRINT ===")
    print("print() shows text on the screen. Put text inside quotes.")
    show('''
print("Hello, World!")
print("Python is fun")
''')


def lesson_variables():
    print("\n=== LESSON 2: VARIABLES ===")
    print("A variable stores a value. Use = to give it a value.")
    print("Common types: str (text), int (whole number), float (decimal).")
    show('''
name = "Venn"
age = 18
height = 5'3ft

print(name)
print(age)
print(height)
print("Hello,", name)
''')


def lesson_operators():
    print("\n=== LESSON 3: OPERATORS ===")
    print("Operators do math and comparisons.")
    print("+  add   -  subtract   *  multiply   /  divide")
    print("== equal   != not equal   >  greater   <  less")
    show('''
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)

print(a > b)
print(a == b)
''')


def lesson_conditionals():
    print("\n=== LESSON 4: IF / ELSE ===")
    print("if checks a condition. The indented code runs only if it is True.")
    print("elif = 'else if', else = 'none of the above'.")
    show('''
grade = 85

if grade >= 90:
    print("Excellent!")
elif grade >= 75:
    print("Passed!")
else:
    print("Failed.")
''')


def lesson_loops():
    print("\n=== LESSON 5: LOOPS ===")
    print("A loop repeats code.")
    print("for loop = repeat a set number of times.")
    print("while loop = repeat as long as a condition is True.")
    show('''
for i in range(1, 6):
    print(i)

count = 1
while count <= 3:
    print("Count is", count)
    count = count + 1
''')


def lesson_lists():
    print("\n=== LESSON 6: LISTS ===")
    print("A list stores many items in one variable. Counting starts at 0.")
    show('''
fruits = ["Apple", "Mango", "Banana"]

print(fruits)
print(fruits[0])

fruits.append("Orange")
print(fruits)

fruits.remove("Mango")
print(fruits)
''')


def lesson_functions():
    print("\n=== LESSON 7: FUNCTIONS ===")
    print("A function is reusable code. Define it with def, then call it.")
    show('''
def greet(name):
    print("Hello,", name)

def add(a, b):
    return a + b

greet("Thea")
print(add(2, 3))
''')


def main():
    lessons = {
        "1": ("Print", lesson_print),
        "2": ("Variables", lesson_variables),
        "3": ("Operators", lesson_operators),
        "4": ("If / Else", lesson_conditionals),
        "5": ("Loops", lesson_loops),
        "6": ("Lists", lesson_lists),
        "7": ("Functions", lesson_functions),
    }

    print("Welcome to the Python Basics Tutorial!")

    while True:
        print("\n--- MENU ---")
        for number, (title, _) in lessons.items():
            print(f"{number}. {title}")
        print("0. Exit")

        choice = input("Pick a lesson (0-7): ").strip()

        if choice == "0":
            print("Thanks for learning! Goodbye!")
            break
        elif choice in lessons:
            lessons[choice][1]()
            input("\nPress Enter to go back to the menu...")
        else:
            print("Please pick a number from 0 to 7.")


main()
