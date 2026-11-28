REQUEST_TIMEOUT = 30

ORDER_PAYLOAD = {
    'firstName': 'Naruto',
    'lastName': 'Uchiha',
    'address': 'Konoha, 142 apt.',
    'metroStation': 4,
    'phone': '+7 800 355 35 35',
    'rentTime': 5,
    'deliveryDate': '2026-12-06',
    'comment': 'Saske, come back to Konoha',
}

# Сообщения из документации
NOT_ENOUGH_DATA_TO_CREATE = 'Недостаточно данных для создания учетной записи'
NOT_ENOUGH_DATA_TO_LOGIN = 'Недостаточно данных для входа'

# Этих ответов нет в тексте документации: сверьте их с реальным сервером
LOGIN_ALREADY_USED_CODE = 409
LOGIN_ALREADY_USED = 'Этот логин уже используется. Попробуйте другой.'
ACCOUNT_NOT_FOUND_CODE = 404
ACCOUNT_NOT_FOUND = 'Учетная запись не найдена'
