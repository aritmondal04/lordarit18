s='code practise quiz geeks'
L=[]

for i in s.split():
    L.append(i)
L=L[::-1]
print(" ".join(L))