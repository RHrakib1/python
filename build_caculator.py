a = int(input("1st num :"))
b = int(input("2ns num :"))
op = input("Enter your oparator (+,-,*,/,**,%) : ")

if op == '+':
    print(a+b)
elif op == '-':
    print(a-b)
elif op == '*':
    print(a*b)
elif op == '/':
    print(a/b)
elif op == '**':
    print(a**b)
elif op == '%':
    print(a%b)
else:
    print("Invalid Oparations")