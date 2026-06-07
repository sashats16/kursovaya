import pickle
from config import MODEL_PATH

def calculate_risk_score(db, request_id, k_reliability, n_delays, egru_data=None):
    """
    Алгоритм 4: Расчёт интегрального индекса риска
    Учитывает внешние данные (ЕГРЮЛ) и внутреннюю историю
    """
    print("\n🤖 Расчёт индекса риска...")
    
    # === Формируем признаки для модели ===
    
    # 1. Статус из ЕГРЮЛ (внешний признак)
    if egru_data:
        status = egru_data.get('status', 'ACTIVE').upper()
        if status == 'ACTIVE':
            x1_status = 0
        elif status == 'LIQUIDATED':
            x1_status = 1
        elif status == 'BANKRUPT':
            x1_status = 2
        else:
            x1_status = 2
    else:
        x1_status = 2
    
    # 2-5. Остальные внешние признаки (пока заглушки)
    x2_proceedings = 0  # ФССП
    x3_debt = 0
    x4_cases = 0        # КАД
    x5_claims = 0
    
    # 6-7. Внутренние признаки
    x6_k_reliability = k_reliability
    x7_n_delays = n_delays
    
    # 8-10. Дополнительные признаки
    x8_age = 10
    x9_capital = 0.1
    x10_employees = 100
    
    # Вектор признаков
    features = [[x1_status, x2_proceedings, x3_debt, x4_cases, x5_claims,
                 x6_k_reliability, x7_n_delays, x8_age, x9_capital, x10_employees]]
    
    print(f"   Признаки: {features[0]}")
    
    # === Применяем модель Random Forest ===
    try:
        with open(MODEL_PATH, 'rb') as f:
            model = pickle.load(f)
        
        probability = model.predict_proba(features)[0][1]
        risk_score = int(probability * 100)
        print(f"   ✅ Модель применима")
        
    except FileNotFoundError:
        print("   ⚠️  Модель не найдена, используем формулу")
        # Упрощенная формула
        risk_score = int((1 - k_reliability) * 50 + x1_status * 30)
    
    # Ограничиваем 0-100
    risk_score = max(0, min(100, risk_score))
    
    # Определяем категорию
    if risk_score <= 25:
        category = 'Низкий'
    elif risk_score <= 50:
        category = 'Средний'
    elif risk_score <= 75:
        category = 'Высокий'
    else:
        category = 'Критический'
    
    print(f"   Результат: {risk_score}/100 → {category}")
    
    # Сохраняем в БД
    category_id = db.get_category_id(category)
    db.save_risk_report(request_id, risk_score, category_id)
    
    return risk_score, category