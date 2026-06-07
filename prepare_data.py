import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import pickle

# Загружаем данные
counterparty_df = pd.read_csv('counterparty_data.csv')
risk_df = pd.read_csv('risk_reports.csv')
accreditation_df = pd.read_csv('accreditation_decisions.csv')

# Объединяем данные
df = counterparty_df.merge(risk_df, on='inn', how='left')
df = df.merge(accreditation_df, on='inn', how='left')

# Создаем целевую переменную (0 - надежный, 1 - рисковый)
# Например, если решение "Rejected" или "Blacklisted" — рисковый
df['is_risky'] = df['decision_type'].isin(['Rejected', 'Blacklisted']).astype(int)

# Выбираем признаки для обучения
# (замените на реальные названия колонок из ваших CSV)
features = ['risk_score', 'category_id']  # добавьте другие признаки
X = df[features].fillna(0)
y = df['is_risky']

# Масштабируем данные
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Разделяем на обучающую и тестовую выборки
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# Сохраняем scaler для будущего использования
with open('scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)

# Сохраняем подготовленные данные
np.save('X_train.npy', X_train)
np.save('X_test.npy', X_test)
np.save('y_train.npy', y_train)
np.save('y_test.npy', y_test)

print(f"✅ Данные подготовлены!")
print(f"Обучающая выборка: {X_train.shape[0]} записей")
print(f"Тестовая выборка: {X_test.shape[0]} записей")
print(f"Доля рисковых контрагентов: {y.mean()*100:.1f}%")