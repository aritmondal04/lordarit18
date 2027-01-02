def fibonacci(n):
    a=0
    b=1

    for i in range(n):
        print(a,end='')
        a,b=b,a+b
num=int(input('Enter a number:'))
if num<0:
    print('Enter a non-zero number')
else:
    print('Fibonacci=', fibonacci(num))