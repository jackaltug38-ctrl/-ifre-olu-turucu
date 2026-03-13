import random

characters = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

lenght = int(input('şifrenizin uzunluğu ne kadar olsun?'))
password = ''

for i in range(lenght):
    selected = random.choice(characters)
    password += selected

print('Yeni Şifre :', password)
