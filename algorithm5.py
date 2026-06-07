def output_result(risk_score, category, egru_data, history):
    """Алгоритм 5: Формирование результата"""
    recommendations = {
        'Низкий': '✅ Рекомендуется аккредитовать',
        'Средний': '⚠️ Требуется дополнительная проверка',
        'Высокий': '❌ Не рекомендуется аккредитовать',
        'Критический': '🚫 Внести в стоп-лист'
    }
    
    return {
        'risk_score': risk_score,
        'category': category,
        'recommendation': recommendations.get(category, 'Неизвестно'),
        'egru_status': egru_data.get('status', 'Нет данных') if egru_data else 'Нет данных',
        'egru_name': egru_data.get('name', 'Нет данных') if egru_data else 'Нет данных',
        'registration_date': egru_data.get('registration_date', 'Нет данных') if egru_data else 'Нет данных',
        'capital': egru_data.get('capital', 0) if egru_data else 0,
        'n_contracts': history['n_contracts'],
        'n_delays': history['n_delays'],
        'k_reliability': history['k_reliability']
    }