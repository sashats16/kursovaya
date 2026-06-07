def validate_inn(inn):
    """Алгоритм 1: Валидация ИНН"""
    if len(inn) not in [10, 12]:
        return False, f"ИНН должен содержать 10 или 12 цифр (сейчас {len(inn)})"
    
    if not inn.isdigit():
        return False, "ИНН должен содержать только цифры"
    
    if len(inn) == 10:
        coefficients = [2, 4, 10, 3, 5, 9, 4, 6, 8]
        n10 = sum(int(inn[i]) * coefficients[i] for i in range(9)) % 11
        if n10 == 10:
            n10 = 0
        if int(inn[9]) != n10:
            return False, f"Неверная контрольная сумма ИНН"
    
    return True, None