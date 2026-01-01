car = 'subaru'
print("Is car == 'subaru'? I predict True.")
print(car == 'subaru')
print("\nIs car == 'audi'? I predict False.")
print(car == 'audi')

pizza = 'margarita'
print("is pizza == 'ghormesabzi'? I predict False")
print(pizza == 'ghormesabzi')

print("is pizza =='margarita'? I predict True")
print(pizza == 'margarita')

pizzas = ['margarita','pepPeroni','cat']
if 'margarita' in pizzas:
    print(f"yes margarita is a pizza")

print('margarita' in pizzas)
print('ghormesabzi' not in pizzas)
print('margarita' not in pizzas)

if 'pepperoni' in pizzas:
    print("pepperoni is in pizzas")
else:
    print('try another way')

for pizza in pizzas:
    if 'pepperoni' in pizza.lower():
        print('you did it right, pepperoni is in pizzas')

my_age = 34
if my_age > 50:
    print('you are kinda old')
if 30 < my_age <50:
    print('you still have time')
if my_age < 30:
    print('you are just at the start')
