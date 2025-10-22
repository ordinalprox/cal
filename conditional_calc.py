# num = input(f"type a number \n")
# num =  int(num)
# if num % 2 == 0:
#     print(f"{num} is an even number.")
# elif num % 5== 0:
#     print(f"{num} is dividable by 5.")
# else:
#     print(f"{num} is an odd number.")
# print('done')
num1 = input('please input your first number without any commas \n')
op= input ('please type an operator.\n'
    'for addition enter +\n'
    'for subtraction enter -\n'
    'for multiplication enter *\n'
    'for division enter /\n')
num2 = input('please input your second number without any commas \n')

num1 =int(num1)
num2 =int(num2)

if op == '+':
    print(f'{num1} + {num2} = {num1 + num2}')
elif op == '-':
    print(f'{num1} - {num2} = {num1 - num2}')
elif op == '*':
    print(f'{num1} * {num2} = {num1 * num2}')
elif op == '/':
    print(f'{num1} / {num2} = {num1 / num2}')

