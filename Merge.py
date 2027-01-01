def analyze_strings(s):
    vowels=0
    constants=0

    for ch in s.lower():
        if ch.isalpha():
            if ch in 'aeiou':
                vowels+=1
            else:
                constants+=1

    cleaned=" ".join(ch.lower() for ch in s if ch.isalnum())
    if cleaned==cleaned[::-1]:
        palindrome='Yes'
    else:
        palindrome='No'

    return vowels, constants, palindrome
text=input('Enter a string:')
v,c,p=analyze_strings(text)
print('Number of vowels=', v)
print('Number of constants=', c)
print('Palindrome yes or no=', p)