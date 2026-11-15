"""Calculator"""
import os
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        print("Sorry, division by zero isn`t allowed")
        return 0
operations = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": div,
}
def calculate():
    num_1 = float(input("Please enter first number: "))

    should_continue = True
    while should_continue is True:
        symbol = input("Please enter symbol: ")
        while symbol not in operations:
            symbol = input("Please enter symbol(+, -, *, /): ")
        num_2 = float(input("Please enter second number: "))
        calculation_function = operations[symbol]
        answer = calculation_function(num_1, num_2)
        print( f"{num_1} {symbol} {num_2} = {answer}")
        new_or_not = input("Write 'y' if you want continue with the result, 'n' to restart and 'q' to finish: ")
        while new_or_not not in( "y", "n", "q"):
            new_or_not = input("Please enter only 'y', 'q' or 'n': ")
        if new_or_not == "y":
            num_1 = answer

        elif new_or_not == "n":
            should_continue = False
            os.system("cls")
            calculate()
        elif new_or_not == "q":
            should_continue = False



calculate()