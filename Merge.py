s=input('Enter the email:')
term=input('What would you like to search for?:')

counter=0
for i in s:
    if i==term:
        counter+=1

print('Frequency=', counter)