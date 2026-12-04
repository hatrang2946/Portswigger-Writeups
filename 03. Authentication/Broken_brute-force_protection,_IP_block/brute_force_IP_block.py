print('-----------This is the list of username-----------')
for i in range (150):
    if i % 3:
        print('carlos')
    else:
        print('wiener')

print('NOTES: brute_force,IP_block.py and passwords.txt must be in the same directory')

print('-----------This is the list of password-----------')
with open('passwords.txt', encoding='utf-8') as file:
    lines=file.readlines()
i=0
for pwd in lines:
    if i%3:
        print(pwd.strip('\n'))
    else:
        print('peter')
        print(pwd.strip('\n'))
        i=i+1
    i=i+1
