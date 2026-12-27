num1=[23,45,67,78,34,67]
num2=[34,89,55,56,39,67,67]

common=[]

for i in num1:
    for i in num2:
        if i not in common:
            common.append(i)
print(common)