# QUESTION 1

# write functions for the operations
# use while loop
# handle errors using try, except

def add(a, b):  # add
    return a + b

def subtract(a, b): #subtract
    return a - b

def multiply(a, b): #multiply
    return a * b

def divide(a, b):   #divide
    if b != 0:
        return a / b
    return "Error: Cannot divide by zero!\n"


while True:
    try:
        first_number = int(input("Enter first number: "))
        second_number = int(input("Enter second number: "))
        choice = input("Choose operation (+, -, *, /) or type 'exit' to quit: ").lower()
        if choice == "+":
            print(add(first_number, second_number))
        elif choice == "-":
            print(subtract(first_number, second_number))
        elif choice == "*":
            print(multiply(first_number, second_number))
        elif choice == "/":
            print(divide(first_number, second_number))
        elif choice == "exit":
            print("Exiting calculator... Goodbye!")
            break
        else:
            print("You entered a wrong input, choose from the options given above!")


    except Exception as e:
        print("Error: Enter numbers instead!\n", e)    





# QUESTION 2

# I completed missing parts of this program.
while True:
    user_input = input("Enter a number (or type 'exit' to quit): ").lower()
    if user_input == "exit":
        print("Goodbye!")
        break        # break out of loop
    
    num = int(user_input)   # convert to integer
    
    if num % 2 == 0:
        print("The number is even")
    elif num % 2 == 1:
        print("The number is odd")





# QUESTION 3

# I debugged the code below and fixed its errors
while True:
    age = input("Enter your age (or type exit to quit): ").lower()
    if age == "exit":
        print("Goodbye!")
        break
    
    try:
        if int(age) >= 18:
            print("You can vote")
        else:
            print("You cannot vote")
    except Exception as e:
        print(f"Invalid input. Please enter a number.")