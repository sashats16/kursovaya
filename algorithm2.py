import json
import requests
from config import DADATA_API_KEY, DADATA_URL

def get_data_from_dadata(inn):
    """Получает данные из DaData API"""
    try:
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Authorization": f"Token {DADATA_API_KEY}"
        }
        
        payload = {"query": inn}
        response = requests.post(DADATA_URL, json=payload, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get('suggestions') and len(data['suggestions']) > 0:
                suggestion = data['suggestions'][0]['data']
                
                status_raw = suggestion.get('state', {}).get('status', 'ACTIVE')
                
                ogrn_date = suggestion.get('ogrn_date')
                if ogrn_date and isinstance(ogrn_date, (int, float)):
                    from datetime import datetime
                    registration_date = datetime.fromtimestamp(ogrn_date / 1000).strftime('%Y-%m-%d')
                else:
                    registration_date = 'Нет данных'
                
                return {
                    'name': suggestion.get('name', {}).get('full_with_opf', 'Неизвестно'),
                    'status': status_raw,
                    'registration_date': registration_date
                }
        return None
    except Exception as e:
        print(f"Ошибка DaData: {e}")
        return None

def collect_external_data(db, request_id, inn):
    """Сбор внешних данных из всех источников"""
    print(f"\n📡 Сбор внешних данных для ИНН {inn}...")
    
    # 1. Данные из ЕГРЮЛ (DaData)
    egru_data = get_data_from_dadata(inn)
    
    if egru_data:
        source_id = db.get_source_id('ФНС')
        if source_id:
            db.save_external_data(request_id, source_id, json.dumps(egru_data, ensure_ascii=False))
        print(f"   ✅ ЕГРЮЛ: {egru_data['name']}")
    
    # 2. Данные ФССП (из БД)
    fssp_data = db.get_fssp_data(inn)
    source_id = db.get_source_id('ФССП')
    if source_id:
        db.save_external_data(request_id, source_id, json.dumps(fssp_data, ensure_ascii=False))
    print(f"   ✅ ФССП: производств={fssp_data['proceedings_count']}, долг={fssp_data['debt_amount']}")
    
    # 3. Данные КАД (из БД)
    kad_data = db.get_kad_data(inn)
    source_id = db.get_source_id('КАД')
    if source_id:
        db.save_external_data(request_id, source_id, json.dumps(kad_data, ensure_ascii=False))
    print(f"   ✅ КАД: дел={kad_data['total_cases']}, ответчик={kad_data['defendant_cases']}")
    
    return egru_data, fssp_data, kad_data