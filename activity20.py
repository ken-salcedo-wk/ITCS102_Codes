from getpass import getpass

isLogin = False

while isLogin == False:
    username = input("Input username :")
    password = getpass("Input password :")

    if username == 'user1' and password == 'pogiako123':
        print("access granted")
        isLogin = True
    else:
        print("access denied")
        isLogin = False