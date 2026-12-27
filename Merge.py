L1=[1,2,3,4,5,1]
L2=[2,3,5,7,8]

union=[]

for i in L1:
    if i not in union:
        union.append(i)

for j in L2:
    if j not in union:
        union.append(j)

print(union)