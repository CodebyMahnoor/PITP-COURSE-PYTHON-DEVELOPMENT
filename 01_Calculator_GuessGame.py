# Simple Calculator in Python

print("Simple Calculator")

num1 = int(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ") # (op) Yahni yaha per hum nai Operator define kiya hai
num2 = int(input("Enter second number: "))

# Conditional Statement
if op == "+":
    print("Result:", num1 + num2)
elif op == "-":
    print("Result:", num1 - num2)
elif op == "*":
    print("Result:", num1 * num2)
elif op == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Cannot divide by zero!")
else:
    print("Invalid Operator") # Agar user koi galat operator dale to ye message show hoga



# Number Guessing Game

import random

print("Welcome to Number Guessing Game!")

secret_number = random.randint(1, 10)   # computer ek number pick karega

guess = None   # guess ko pehle None rakha

while guess != secret_number:   # jab tak guess sahi na ho
    guess = int(input("Guess a number between 1 and 10: "))

    if guess == secret_number:
        print("Correct! You guessed the right number!")
    elif guess > secret_number:
        print("Too high! Try again.")   # zyada ho gaya
    else:
        print("You Guess Wrong Number")    # kam ho gaya

print("Thanks for playing!")




