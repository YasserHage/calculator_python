#!/usr/bin/env python3

def main():
    while True:
        expression = input("Enter a mathematical expression: ").strip()
        if expression == "exit":
            return
        
        result = calculator(expression)
        print(f"Result: {result}")
        

def calculator(expression):
    l, r = 0, 0
    numbers, operators = [], []
    valid_operators = ["*", "/", "+", "-"]
    valid_digits = [".", " ", "(", ")"]
    parentheses = 0
    while r < len(expression):
        curr = expression[r]
        if curr == ")":
            if parentheses == 0:
                raise Exception("Expression is not valid. Unmatched parentheses.")
            parentheses = parentheses - 1
        if curr == "(":
            parentheses = parentheses + 1
        if not curr.isdigit() and not curr in valid_digits:
            if parentheses != 0:
                r = r + 1
                continue
            numbers.append(get_number(expression, l, r))
            if curr in valid_operators:
                operators.append(curr)
            else:
                 raise Exception(f"Expression is not valid. Invalid character: {curr} at position {r}")
            l = r + 1
        r = r + 1

    if parentheses != 0:
        raise Exception("Expression is not valid. Unmatched parentheses.")
    
    numbers.append(get_number(expression, l, r))
    multiply_divide(numbers, operators)
    add_sub(numbers, operators)
    return numbers[0]

def get_number(expression, l, r):
    print
    if expression[l] == "(" and expression[r - 1] == ")":
        return calculator(expression[l+1:r-1])
    else:
        return float(expression[l:r])


def multiply_divide(numbers, operators):
        i = 0
        while i < len(operators):
            o = operators[i]
            if o == "*":
                numbers[i] = numbers[i] * numbers[i + 1]
                numbers.pop(i+1)
                operators.pop(i)
                continue
            if o == "/":
                numbers[i] = numbers[i] / numbers[i + 1]
                numbers.pop(i+1)
                operators.pop(i)
                continue
            i = i + 1

def add_sub(numbers, operators):
        i = 0
        while i < len(operators):
            o = operators[i]
            if o == "+":
                numbers[i] = numbers[i] + numbers[i + 1]
                numbers.pop(i+1)
                operators.pop(i)
                continue
            if o == "-":
                numbers[i] = numbers[i] - numbers[i + 1]
                numbers.pop(i+1)
                operators.pop(i)
                continue
            i = i + 1



if __name__ == "__main__":
    main()