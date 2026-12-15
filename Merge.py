amount=float(input('Enter purchase amount:'))
member=input('Enter membership(Premium/Regular):')

if amount<1000:
    discount=0
else:
    if amount<5000:
        if member.lower()=='premium':
            discount=amount*0.10
        else:
            discount=amount*0.05
    else:
        if member.lower()=='premium':
            discount=amount*0.20
        else:
            discount=amount*0.10

Final_amount=amount-discount
if Final_amount>10000:
    delivery=0
else:
    delivery=100

Final_amount=Final_amount+delivery

print('Discount=', discount)
print('Delivery Charge=', delivery)
print('Final_amount=', Final_amount)