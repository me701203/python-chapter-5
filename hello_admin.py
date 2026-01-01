usernames = ['admin','hi1','bYe1','blank','username']

if usernames:
    for username in usernames:
        if (username == 'admin'):
            print("Wow admin is here, what's up?")
        else:
            print(f"Hi {username.title()}, how are you doing?")
else:
    print("we need to find some new users")

current_users = usernames[:]
current_users_lowercase = [current_user.lower() for current_user in current_users]
print(f"{current_users}\n")

new_users = ['hi1','hi2','bye1','bye2','notblank']

if new_users:
    for new_user in new_users:
        if new_user.lower() in current_users_lowercase:
            print(f"Hi dear, you need to find a new username, this username: {new_user} is taken")
        else:
            print(f"Hi, the username {new_user} is available")

# ordinal numbers

numbers = list(range(1,10))
print(numbers)
for number in numbers:
    if number == 1:
        print("1st")
    elif number == 2:
        print("2nd")
    elif number == 3:
        print("3rd")
    else:
        print(f"{number}th")
