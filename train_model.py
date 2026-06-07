import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier

def train_model():
    print(" Обучение модели Random Forest (10 признаков)...")
    
    # Данные для обучения (Строка = один контрагент)
    # Признаки:
    # 0: x1_status (0=Active, 1=Liquidated, 2=Bankrupt)
    # 1: x2_proceedings (кол-во исп. производств)
    # 2: x3_debt (сумма долга, упрощенно 0/1)
    # 3: x4_total_cases (кол-во судов)
    # 4: x5_claim_amount (сумма исков, упрощенно 0/1)
    # 5: x6_k_reliability (коэф. надежности 0.0-1.0)
    # 6: x7_n_delays (кол-во срывов)
    # 7: x8_company_age (возраст компании, лет)
    # 8: x9_capital (капитал, млн руб)
    # 9: x10_employees (сотрудники, упрощенно 0/1)
    
    X = np.array([
        # [статус, произв, долг, суды, иски, k_rel, n_delays, возраст, капитал, сотр]
        # Примеры надежных (Active, нет долгов, много договоров, высокий k_rel)
        [0, 0, 0, 0, 0, 1.0, 0, 20, 50.0, 1],   # Надежный 1
        [0, 0, 0, 1, 0, 0.9, 1, 15, 30.0, 1],   # Надежный 2
        [0, 1, 0, 0, 0, 0.8, 1, 10, 10.0, 1],   # Надежный 3
        
        # Примеры средних (Active, есть суды или срывы)
        [0, 2, 0, 3, 1, 0.6, 2, 5, 5.0, 0],     # Средний 1
        [0, 0, 0, 2, 0, 0.5, 1, 8, 2.0, 0],     # Средний 2
        
        # Примеры рисковых (Liquidated/Bankrupt, долги, суды, низкий k_rel)
        [1, 5, 1, 10, 1, 0.2, 5, 2, 0.1, 0],    # Рисковый 1 (Ликвидация)
        [2, 10, 1, 15, 1, 0.1, 8, 1, 0.0, 0],   # Рисковый 2 (Банкротство)
        [1, 3, 1, 5, 1, 0.3, 4, 3, 0.5, 0],     # Рисковый 3
    ])
    
    # Метки: 0 = надежный, 1 = рисковый
    y = np.array([0, 0, 0, 0, 0, 1, 1, 1])
    
    # Создаем и обучаем модель (50 деревьев, как в курсовой)
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)
    
    # Сохраняем модель в файл
    with open('random_forest_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    
    print("✅ Модель обучена и сохранена в random_forest_model.pkl")
    
    # Тестовая проверка
    test_good = np.array([[0, 0, 0, 0, 0, 1.0, 0, 20, 50.0, 1]])
    test_bad = np.array([[1, 5, 1, 10, 1, 0.2, 5, 2, 0.1, 0]])
    
    prob_good = model.predict_proba(test_good)[0][1] * 100
    prob_bad = model.predict_proba(test_bad)[0][1] * 100
    
    print(f"📊 Тест надежного: риск {prob_good:.0f}%")
    print(f"📊 Тест рискового: риск {prob_bad:.0f}%")

if __name__ == '__main__':
    train_model()