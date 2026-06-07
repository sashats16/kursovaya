def analyze_internal_history(db, inn):
    """Анализ внутренней истории взаимодействий"""
    print(f"\n📂 Анализ внутренней истории для ИНН {inn}...")
    
    # Получаем данные из БД
    result = db.get_internal_history(inn)
    
    if result and result[0] is not None:
        n_contracts = result[0]
        n_delays = result[1] if result[1] else 0
    else:
        n_contracts = 0
        n_delays = 0
    
    # Рассчитываем коэффициент надежности
    if n_contracts == 0:
        k_reliability = 0.5
    else:
        k_reliability = 1 - (n_delays / n_contracts)
    
    print(f"   Договоров: {n_contracts}, Срывов: {n_delays}, K={k_reliability:.2f}")
    
    # Возвращаем СЛОВАРЬ
    return {
        'n_contracts': n_contracts,
        'n_delays': n_delays,
        'k_reliability': k_reliability
    }