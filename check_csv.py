import pandas as pd
import os

# Переходим в папку со скриптом
os.chdir(os.path.dirname(os.path.abspath(__file__)))

csv_files = [
    'counterparty_data.csv',
    'verification_requests.csv',
    'risk_reports.csv',
    'accreditation_decisions.csv'
]

for file in csv_files:
    if os.path.exists(file):
        df = pd.read_csv(file)
        print(f"\n{'='*60}")
        print(f"📄 Файл: {file}")
        print(f" Строк: {len(df)}, Колонок: {len(df.columns)}")
        print(f"📋 Колонки: {list(df.columns)}")
        print(f"\nПервые 2 строки:")
        print(df.head(2))
    else:
        print(f"\n❌ Файл {file} НЕ НАЙДЕН!")