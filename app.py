from flask import Flask, render_template, request
from database import Database
from algorithm1 import validate_inn
from algorithm2 import collect_external_data
from algorithm3 import analyze_internal_history
from algorithm4 import calculate_risk_score

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None

    if request.method == 'POST':
        inn = request.form['inn'].strip()
        name = request.form['name'].strip()

        try:
            # Алгоритм 1: Валидация
            is_valid, error_msg = validate_inn(inn)
            if not is_valid:
                error = error_msg
            else:
                db = Database()
                try:
                    # Создание заявки
                    request_id = db.create_request(inn, name)
                    
                    # Алгоритм 2: Сбор внешних данных
                    egru_data, fssp_data, kad_data = collect_external_data(db, request_id, inn)
                    
                    # Алгоритм 3: Анализ внутренней истории
                    history = analyze_internal_history(db, inn)
                    
                    # Алгоритм 4: Расчет риска (ПЕРЕДАЕМ ВСЕ НУЖНЫЕ ДАННЫЕ!)
                    risk_score, category = calculate_risk_score(
                        db, 
                        request_id, 
                        history['k_reliability'],  # коэффициент надежности
                        history['n_delays'],        # количество срывов
                        egru_data                   # данные из ЕГРЮЛ
                    )
                    
                    # Алгоритм 5: Формирование рекомендации
                    recommendations = {
                        'Низкий': '✅ Рекомендуется аккредитовать',
                        'Средний': '⚠️ Требуется дополнительная проверка',
                        'Высокий': '❌ Не рекомендуется аккредитовать',
                        'Критический': '🚫 Внести в стоп-лист'
                    }
                    
                    result = {
                        'inn': inn,
                        'name': egru_data['name'] if egru_data else name,
                        'status': egru_data['status'] if egru_data else 'Нет данных',
                        'registration_date': egru_data['registration_date'] if egru_data else 'Нет данных',
                        'fssp': fssp_data,
                        'kad': kad_data,
                        'risk_score': risk_score,
                        'category': category,
                        'recommendation': recommendations.get(category, 'Неизвестно'),
                        'n_contracts': history['n_contracts'],
                        'n_delays': history['n_delays'],
                        'k_reliability': history['k_reliability']
                    }
                finally:
                    db.close()
        except Exception as e:
            error = f"Ошибка: {str(e)}"
            import traceback
            traceback.print_exc()

    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    print("🚀 Запуск сайта...")
    print("📍 Откройте: http://127.0.0.1:5000")
    app.run(debug=True)