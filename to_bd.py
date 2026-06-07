import psycopg2
import csv

# Подключение к БД
conn = psycopg2.connect(
    database="counterparty_check",
    user='postgres',
    password='Al726538',  
    host='127.0.0.1',
    port='5432'
)
conn.autocommit = True
cursor = conn.cursor()

print("🔌 Подключение к базе данных установлено")

# ==================== Загрузка справочников ====================

# 1. Категории риска
risk_categories = [
    (1, 'Низкий', 0, 25),
    (2, 'Средний', 26, 50),
    (3, 'Высокий', 51, 75),
    (4, 'Критический', 76, 100)
]

for cat in risk_categories:
    cursor.execute("""
        INSERT INTO RiskCategory (category_id, category_name, threshold_min, threshold_max) 
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (category_id) DO NOTHING
    """, cat)
    print(f"✓ Категория '{cat[1]}' добавлена")

# 2. Источники данных
data_sources = [
    (1, 'ФНС (ЕГРЮЛ)'),
    (2, 'ФССП'),
    (3, 'КАД (Арбитражные дела)')
]

for source in data_sources:
    cursor.execute("""
        INSERT INTO DataSource (source_id, source_name) 
        VALUES (%s, %s)
        ON CONFLICT (source_id) DO NOTHING
    """, source)
    print(f"✓ Источник '{source[1]}' добавлен")

# ==================== Загрузка контрагентов ====================

with open('counterparty_data.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter=';')
    for row in reader:
        cursor.execute("""
            INSERT INTO Counterparty (inn, name, kpp, registration_date, status) 
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (inn) DO NOTHING
        """, (row['inn'], row['name'], row['kpp'], row['registration_date'], row['status']))
        print(f"✓ Контрагент {row['inn']} добавлен")

# ==================== Загрузка заявок на проверку ====================

with open('verification_requests.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter=';')
    for row in reader:
        cursor.execute("""
            INSERT INTO VerificationRequest (request_id, inn, request_date, status, initiated_by) 
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (request_id) DO NOTHING
        """, (int(row['request_id']), row['inn'], row['request_date'], row['status'], row['initiated_by']))
        print(f"✓ Заявка {row['request_id']} добавлена")

# ==================== Загрузка отчетов о рисках ====================

with open('risk_reports.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter=';')
    for row in reader:
        cursor.execute("""
            INSERT INTO RiskReport (report_id, request_id, risk_score, category_id, generated_at) 
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (report_id) DO NOTHING
        """, (int(row['report_id']), int(row['request_id']), int(row['risk_score']), 
              int(row['category_id']), row['generated_at']))
        print(f"✓ Отчет {row['report_id']} добавлен")

# ==================== Загрузка решений об аккредитации ====================

with open('accreditation_decisions.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter=';')
    for row in reader:
        cursor.execute("""
            INSERT INTO AccreditationDecision (decision_id, inn, decision_date, decision_type, committee_member) 
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (decision_id) DO NOTHING
        """, (int(row['decision_id']), row['inn'], row['decision_date'], row['decision_type'], row['committee_member']))
        print(f"✓ Решение {row['decision_id']} добавлено")

cursor.close()
conn.close()

print("\n✅ Все данные успешно загружены в базу данных!")