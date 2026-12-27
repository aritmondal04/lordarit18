L=['1ac21','23fg','456','098d','1','kls']
prod_value=[]
for item in L:
    product=1
    for char in item:
        if char.isdigit():
            product=product*int(char)
    prod_value.append(prod_value)

print([i[1] for i in sorted(list(zip(prod_value,L)),reverse=True)])