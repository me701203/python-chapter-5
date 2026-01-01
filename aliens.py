#alien color
alien_color = 'green'
if alien_color == 'green':
    print("you earned 5 points")

alien_color = 'red'
if alien_color == 'green':
    print("you earned 5 points")
else:
    print("you just earned 10 points")

alien_color = 'yellow'
if alien_color == 'green':
    print("5 points")
elif alien_color == 'yellow':
    print('10 points')
elif alien_color == 'red':
    print('15 points')

#human age

age = 65
if age < 2:
    print("newborn")
elif 2 <= age < 4:
    print("toddler")
elif 4 <= age < 13:
    print("kid")
elif 13 <= age < 20:
    print('teenager')
elif 20 <= age < 65:
    print('adult')
elif 65 <= age:
    print('elder')

#fruits
favorite_fruits = ['apple','orange','banana']
if 'banana' in favorite_fruits:
    print("you really like bananas")
if 'apple' in favorite_fruits:
    print('you really like apples')
if 'kiwi' in favorite_fruits:
    print('you really like kiwis')
else:
    print("oh, you don't like kiwi? wow")

if 'tangerine' not in favorite_fruits:
    print("oh, you don't like tangerin too?")
else:
    print('you really like tangerines')