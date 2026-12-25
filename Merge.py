A='apple banana mango'
B='banana fruits mango'

L=[]

for i in A.split():
    if i not in B and i not in L:
        L.append(i)

for j in B.split():
    if j not in A and j not in L:
        L.append(j)

print(L)