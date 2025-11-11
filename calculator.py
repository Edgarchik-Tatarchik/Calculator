def get_num(prompt):
    while True:
        try:
            num = float(input(prompt))
            if num.is_integer:
                return int(num)
            return num
        except ValueError:
            print("The value is not a number! Please, input number!")
            
            


def get_operation():
    message ='''
Choose one math operation:

+ : Addition
- : Distraction
/ : Division
* : Multiplication

Your choice:
'''
    correct_op = '+-*/'
    operation = input(message)
    while operation not in correct_op or operation == '':
        print('Not available operation, try again.')
        operation=input(message)
    return operation

def caclulate_num(number1, number2, operation):
    if operation=='+':
        print('Addition')
        result = number1 + number2
    elif operation=='-':
        print('Distraction')
        result = number1 - number2
    elif operation=='/':
        print('Division')
        try:
            result = number1 / number2
        except ZeroDivisionError:
            result = 'You cannot divide by 0'
    elif operation=='*':
        print('Multiplication')
        result = number1 * number2
    else:
        print('Wrong input. Try again.')
    return result

def main():
    number1 = get_num('Enter the first number: ')
    number2 = get_num('Enter the second number: ')
    operation = get_operation()
    result = caclulate_num(number1,number2, operation)
    print('Result:', result)
    
main()
while True:
    decision = (input('Continue? (y/n) ')).lower()
    if decision == 'y':
        main()
    elif decision == 'n':
        print('Closing calculator')
        break