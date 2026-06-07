import psycopg2
from config import DB_CONFIG

class Database:
    def __init__(self):
        self.conn = psycopg2.connect(**DB_CONFIG)
        self.conn.autocommit = True
        self.cursor = self.conn.cursor()
    
    def close(self):
        self.cursor.close()
        self.conn.close()
    
    def create_request(self, inn, name):
        """Создаёт заявку на проверку"""
        self.cursor.execute("""
            INSERT INTO Counterparty (inn, name, status) 
            VALUES (%s, %s, 'Active')
            ON CONFLICT (inn) DO NOTHING
        """, (inn, name))
        
        self.cursor.execute("""
            INSERT INTO VerificationRequest (inn, initiated_by, status) 
            VALUES (%s, 'Система', 'New') 
            RETURNING request_id
        """, (inn,))
        return self.cursor.fetchone()[0]
    
    def get_source_id(self, source_name):
        """Получает ID источника данных"""
        self.cursor.execute("""
            SELECT source_id FROM DataSource WHERE source_name = %s
        """, (source_name,))
        result = self.cursor.fetchone()
        return result[0] if result else None
    
    def save_external_data(self, request_id, source_id, data_json):
        """Сохраняет внешние данные"""
        self.cursor.execute("""
            INSERT INTO ExternalDataRecord (request_id, source_id, data_json)
            VALUES (%s, %s, %s)
        """, (request_id, source_id, data_json))
    
    def get_internal_history(self, inn):
        """Получает историю из InternalHistoryRecord"""
        self.cursor.execute("""
            SELECT COUNT(*) as N_contracts,
                   SUM(CASE WHEN delay_fact = TRUE THEN 1 ELSE 0 END) as N_delays
            FROM InternalHistoryRecord
            WHERE inn = %s
        """, (inn,))
        result = self.cursor.fetchone()
        return (result[0], result[1]) if result else (0, 0)
    
    def save_risk_report(self, request_id, risk_score, category_id):
        """Сохраняет отчёт о рисках"""
        self.cursor.execute("""
            INSERT INTO RiskReport (request_id, risk_score, category_id)
            VALUES (%s, %s, %s)
            ON CONFLICT (request_id) DO UPDATE 
            SET risk_score = %s, category_id = %s
            RETURNING report_id
        """, (request_id, risk_score, category_id, risk_score, category_id))
        return self.cursor.fetchone()[0]
    
    def get_category_by_score(self, risk_score):
        """Получает категорию по индексу риска"""
        self.cursor.execute("""
            SELECT category_name FROM RiskCategory
            WHERE %s BETWEEN threshold_min AND threshold_max
        """, (risk_score,))
        result = self.cursor.fetchone()
        return result[0] if result else 'Низкий'
    
    def get_category_id(self, category_name):
        """Получает ID категории по названию"""
        self.cursor.execute("""
            SELECT category_id FROM RiskCategory WHERE category_name = %s
        """, (category_name,))
        result = self.cursor.fetchone()
        return result[0] if result else 1
    
    def get_fssp_data(self, inn):
        """Получает данные ФССП из БД"""
        try:
            self.cursor.execute("""
                SELECT proceedings_count, debt_amount 
                FROM FSSPData WHERE inn = %s
            """, (inn,))
            result = self.cursor.fetchone()
            if result:
                return {'proceedings_count': result[0], 'debt_amount': result[1]}
            return {'proceedings_count': 0, 'debt_amount': 0}
        except:
            return {'proceedings_count': 0, 'debt_amount': 0}
    
    def get_kad_data(self, inn):
        """Получает данные КАД из БД"""
        try:
            self.cursor.execute("""
                SELECT total_cases, defendant_cases, claim_amount 
                FROM KADData WHERE inn = %s
            """, (inn,))
            result = self.cursor.fetchone()
            if result:
                return {
                    'total_cases': result[0],
                    'defendant_cases': result[1],
                    'claim_amount': result[2]
                }
            return {'total_cases': 0, 'defendant_cases': 0, 'claim_amount': 0}
        except:
            return {'total_cases': 0, 'defendant_cases': 0, 'claim_amount': 0}