import csv
import random
from datetime import datetime, timedelta

# Установка seed для воспроизводимости
random.seed(42)

# ==================== 1. Генерация данных контрагентов ====================
counterparties = [
    ('7707083893', 'ПАО Сбербанк', '770701001', '1991-06-20', 'Active'),
    ('7728168971', 'ООО "ТехноПром"', '772801001', '2015-03-15', 'Active'),
    ('5024102782', 'ООО "СтройМонтаж"', '502401001', '2018-11-22', 'Liquidated'),
    ('7701234567', 'ООО "МеталлСервис"', '770101001', '2010-05-10', 'Active'),
    ('7728765432', 'АО "УралСталь"', '772801002', '2005-08-20', 'Active'),
    ('5024987654', 'ООО "ЛогистикПлюс"', '502401002', '2019-02-14', 'Active'),
    ('7707654321', 'ООО "ЭнергоСбыт"', '770701002', '2012-07-30', 'Bankrupt'),
    ('7728123456', 'ООО "ПромАвтоматика"', '772801003', '2016-09-05', 'Active'),
    ('5024567890', 'ООО "СибирскийУголь"', '502401003', '2020-01-20', 'Active'),
    ('7701987654', 'АО "СеверСталь"', '770101002', '2008-04-15', 'Active'),
]

with open('counterparty_data.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(['inn', 'name', 'kpp', 'registration_date', 'status'])
    writer.writerows(counterparties)

print("✅ Файл counterparty_data.csv создан")

# ==================== 2. Генерация заявок на проверку ====================
requests_data = [
    (1, '7707083893', '2024-01-15 10:30:00', 'Completed', 'Иванов И.И.'),
    (2, '7728168971', '2024-01-16 14:20:00', 'Completed', 'Петров П.П.'),
    (3, '5024102782', '2024-01-17 09:15:00', 'Completed', 'Сидоров С.С.'),
    (4, '7701234567', '2024-01-18 11:00:00', 'Completed', 'Иванов И.И.'),
    (5, '7728765432', '2024-01-19 15:45:00', 'Completed', 'Петров П.П.'),
]

with open('verification_requests.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(['request_id', 'inn', 'request_date', 'status', 'initiated_by'])
    writer.writerows(requests_data)

print("✅ Файл verification_requests.csv создан")

# ==================== 3. Генерация отчетов о рисках ====================
risk_reports = [
    (1, 1, 15, 1, '2024-01-15 11:00:00'),   # Низкий риск
    (2, 2, 45, 2, '2024-01-16 15:00:00'),   # Средний риск
    (3, 3, 95, 4, '2024-01-17 10:00:00'),   # Критический риск
    (4, 4, 35, 2, '2024-01-18 12:00:00'),   # Средний риск
    (5, 5, 20, 1, '2024-01-19 16:30:00'),   # Низкий риск
]

with open('risk_reports.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(['report_id', 'request_id', 'risk_score', 'category_id', 'generated_at'])
    writer.writerows(risk_reports)

print("✅ Файл risk_reports.csv создан")

# ==================== 4. Генерация решений об аккредитации ====================
decisions = [
    (1, '7707083893', '2024-01-15', 'Accredited', 'Сидоров С.С.'),
    (2, '7728168971', '2024-01-16', 'Accredited', 'Сидоров С.С.'),
    (3, '5024102782', '2024-01-17', 'Blacklisted', 'Сидоров С.С.'),
    (4, '7701234567', '2024-01-18', 'Accredited', 'Сидоров С.С.'),
    (5, '7728765432', '2024-01-19', 'Accredited', 'Сидоров С.С.'),
]

with open('accreditation_decisions.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(['decision_id', 'inn', 'decision_date', 'decision_type', 'committee_member'])
    writer.writerows(decisions)

print("✅ Файл accreditation_decisions.csv создан")

print("\n Все тестовые данные успешно сгенерированы!")