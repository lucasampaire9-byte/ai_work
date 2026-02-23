#PLAN
#Enter the first number
#Operator
#Enter the second number
#Press enter to get the number
while True :
    num1 = float(input('Enter number :'))
    op = input('Enter operator(+,-,/,*):')
    num2 = float(input('Enter number:'))
    if op == '+':
        result = num1 + num2
        print('result:',result)
    elif op =='-':
        result = num1 - num2
        print('result:',result)
    elif op =='*':
        result = num1 * num2
        print('result:',result)
    elif op == '/':
        if num2 !=0:
            result = num1 / num2
        else:
            print('Error:division by zero is not allowed')
    else:
        print('invalid operator')