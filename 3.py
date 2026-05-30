def login(username, password):

    assert username == "admin" and password == "123", "Невірне ім'я користувача або пароль"
    print("Вхід виконано успешно")

login("admin", "123")