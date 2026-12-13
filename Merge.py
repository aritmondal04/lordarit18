s=input('Enter the string:')
flag=True
for i in range(0,len(s)//2):
    flag=False
    print('NOT a plaindrome')
    break
if flag:
    print('Palindrome')