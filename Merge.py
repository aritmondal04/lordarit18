def factorial(n):
    fact=1

    for i in range(1,n+1):
        fact=fact*i

    return fact
num=int(input('Enter a numebr:'))
if num<0:
    print('Number is not defined for negative numbers')
else:
    print('Factorial=', factorial(num))