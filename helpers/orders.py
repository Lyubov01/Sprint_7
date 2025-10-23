def make_order_body(colors=None):
    body = {
        "firstName": "Иван",
        "lastName": "Иванов",
        "address": "Ленина, 1",
        "metroStation": 4,
        "phone": "+7 123 456 78 98",
        "rentTime": 5,
        "deliveryDate": "2025-12-31",
        "comment": "Позвонить",
    }
    if colors is not None:
        body["color"] = colors
    return body