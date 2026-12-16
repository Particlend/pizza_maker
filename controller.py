import json

is_login = False

baned_sim = {
    " ", "!", "@", "#", "$", "%", "^", "&", "*", "(", ")",
    "+", "=", "{", "}", "[", "]", "|", "\\", ":", ";", "\"",
    "'", "<", ">", ",", "?", "/", "~", "`", "§", "±", "№"
}

def write_json(data):
    with open("data.json", 'w', encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def read_json():
    with open("data.json", 'r', encoding="utf-8") as f:
        return json.load(f)

def check_user():
    username = input("Введите юзернейм: ")

    if set(username) & baned_sim:
        return False
    elif not (3 <= len(username) <= 20):
        return False

    return username

def check_password():
    password = input("Введите пароль: ")

    if not (8 <= len(password) <= 20):
        return False

    return password

def registration():
    global is_login
    data = read_json()
    input_username = check_user()

    if not input_username:
        return
    
    if input_username in data:
        print("Пользователь с таким именем уже существует")
        return

    if is_login:
        print("Вы уже вошли в аккаунт")
        return
    
    input_password = check_password()
    if not input_password:
        return
    data[input_username] = input_password
    write_json(data)
    print("Регистрация прошла успешно")
    is_login = True

def login():
    global is_login
    input_username = check_user()
    input_password = check_password()

    data = read_json()

    if input_username not in data:
        print("Такого пользователя не существует")
    if data[input_username] != input_password:
        print("Неверный пароль")
    if is_login:
        print("Вы уже вошли в аккаунт")
        return

    print("Вы успешно вошли в систему")
    is_login = True




