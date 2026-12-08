# TXON Internship - Week 01: Command-Line Calculator & Unit Converter

# --- 1. CALCULATOR FUNCTIONS ---
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b


# --- 2. UNIT CONVERTER FUNCTIONS ---
def c_to_f(c):
    return (c * 9 / 5) + 32

def f_to_c(f):
    return (f - 32) * 5 / 9

def km_to_miles(km):
    return km * 0.621

def miles_to_km(miles):
    return miles / 0.621

def kg_to_pounds(kg):
    return kg * 2.204

def pounds_to_kg(lbs):
    return lbs / 2.204


# --- 3. MAIN PROGRAM LOOP ---
print("\nWelcome to Command-Line Calculator & Unit Converter!")

while True:
    print("\n--- MAIN MENU ---")
    print("1. Calculator")
    print("2. Unit Converter")
    print("3. Exit")

    choice = input("Enter your choice (1, 2, or 3): ")

    # OPTION 1: CALCULATOR
    if choice == "1":
        print("\n--- CALCULATOR ---")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        
        op = input("Choose operation (1-10): ")

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if op == "1":
                print("\nResult:", add(num1, num2))
            elif op == "2":
                print("\nResult:", subtract(num1, num2))
            elif op == "3":
                print("\nResult:", multiply(num1, num2))
            elif op == "4":
                print("\nResult:", divide(num1, num2))
            else:
                print("Wrong operation selected!")

        except ValueError:
            print("Error: Please enter numbers only!")
        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")

    # OPTION 2: UNIT CONVERTER
    elif choice == "2":
        print("\n--- UNIT CONVERTER ---")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Kilometers to Miles")
        print("4. Miles to Kilometers")
        print("5. Kilograms to Pounds")
        print("6. Pounds to Kilograms")

        conv = input("Choose conversion (1-6): ")

        try:
            val = float(input("Enter value to convert: "))

            if conv == "1":
                print("Fahrenheit:", round(c_to_f(val), 2))
            elif conv == "2":
                print("Celsius:", round(f_to_c(val), 2))
            elif conv == "3":
                print("Miles:", round(km_to_miles(val), 2))
            elif conv == "4":
                print("Kilometers:", round(miles_to_km(val), 2))
            elif conv == "5":
                print("Pounds:", round(kg_to_pounds(val), 2))
            elif conv == "6":
                print("Kilograms:", round(pounds_to_kg(val), 2))
            else:
                print("Wrong conversion selected!")

        except ValueError:
            print("Error: Please enter a valid number!")

    # OPTION 3: EXIT
    elif choice == "3":
        print("Program closed. Goodbye!")
        break

    # WRONG MAIN MENU CHOICE
    else:
        print("Invalid choice! Please type 1, 2, or 3.")