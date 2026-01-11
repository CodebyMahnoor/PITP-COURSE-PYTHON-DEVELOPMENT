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

number = random.randint(1, 10)
guess = 0

print("Number Guessing Game")
print("Guess a number between 1 and 10")

while guess != number:
    guess = int(input("Enter your guess: "))

    if guess < number:
        print("Too low")
    elif guess > number:
        print("Too high")
    else:
        print("Correct! You guessed the right number 🎉")




