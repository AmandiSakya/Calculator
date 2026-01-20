#TODO: Write the functions for arithmatic operations here

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("float division by zero")
        return None

def power(a, b):
    return a ** b

def remainder(a, b):
    return a % b

#TODO: Write the select_op(choice) function here. Operation Selection and Result Display

def select_op(choice):
    if choice == '#':
        return -1
    elif choice == '$':
        return 0
    elif choice in ('+', '-', '*', '/', '^', '%'):
        while True:
            num1_str = input("Enter first number: ")
            print(num1_str) 
            if '$' in num1_str:
                return 0
            if "#" in num1_str:
                return -1
            try:
                num1 = float(num1_str)
                break
            except ValueError:
                print("Not a valid number,please enter again")

        while True:
            num2_str = input("Enter second number: ")
            print(num2_str) 
            if '$' in num2_str:
                return 0
            if '#' in num2_str:
                return -1
            try:
                num2 = float(num2_str)
                break
            except ValueError:
                print("Not a valid number,please enter again")

        # Perform operations and display results
        if choice == '+':
            print(f"{num1} + {num2} = {add(num1, num2)}")
        elif choice == '-':
            print(f"{num1} - {num2} = {subtract(num1, num2)}")
        elif choice == '*':
            print(f"{num1} * {num2} = {multiply(num1, num2)}")
        elif choice == '/':
            result = divide(num1, num2)
            print(f"{num1} / {num2} = {result}")
        elif choice == '^':
            print(f"{num1} ^ {num2} = {power(num1, num2)}")
        elif choice == '%':
            print(f"{num1} % {num2} = {remainder(num1, num2)}")
    else:
        print("Unrecognized operation")
    
    return 1



#End the select_op(choice) function here

while True:
  print("Select operation.")
  print("1.Add      : + ")
  print("2.Subtract : - ")
  print("3.Multiply : * ")
  print("4.Divide   : / ")
  print("5.Power    : ^ ")
  print("6.Remainder: % ")
  print("7.Terminate: # ")
  print("8.Reset    : $ ")
  

  # take input from the user
  choice = input("Enter choice(+,-,*,/,^,%,#,$): ")
  print(choice)
  
  status = select_op(choice)
  if status == -1:
    #program ends here
    print("Done. Terminating")
    exit()
  elif status == 0:
      continue
