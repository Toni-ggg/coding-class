def findHypot(a,b):
    x = (a**2 + b**2)**0.5
    print(x)
    return(x)

num1 = int(input('please enter a number: '))
num2 = int(input('please enter another number: '))
findHypot(num1,num2)