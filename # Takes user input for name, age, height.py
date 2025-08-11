# Takes user input for name, age, height, favorite number, and favorite quote.
# Uses multiple assignments and type conversions where needed.
# Prints a beautifully formatted personal info card (with all details neatly displayed).
# Shows the type of each piece of information entered by the user.
# Allows the user to swap two of their entered values (example: swap name and quote).
# Outputs the updated info card.

name = input("what is your name?")
age = input("what is your age")
hieght = input("what is your height?")
num = input("what is your favorte number?")
quote = input("what is your favorate quote?")

print(f"hello!,{name}. it seems you are {age} year old. your height seems to be, {hieght}, thats huge, your favprate number is {num}, nice choice. Your favorate quote is {quote}, Thats really enspiring. Fun knowing you.")

print("personal info card".upper())
print("""
name = {name}
age = {age} 
hieght = {hieght}
num = {num}
quote = {quote}""")