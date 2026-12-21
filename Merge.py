x=int(input('Enter 1 st number:'))
y=int(input('Enter 2 nd number:'))
if x>y:
    greater=x
else:
    greater=y

while True:
    if (greater%x==0) and (greater%y==0):
        lcm=greater
        break

    greater=greater+1

print(lcm)