s = input('matn kirinting: ')
n = int(input('son kiriting: '))

print(s[len(s)-n:]) if len(s) > n else print('.'*(n-len(s))+s[:n])
