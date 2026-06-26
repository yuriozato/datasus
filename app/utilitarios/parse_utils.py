from datetime import datetime

def parse_int(val):
    try:
        return int(val)
    except (TypeError, ValueError):
        return None
    
def parse_ano(data_str):
    try:
        return datetime.strptime(data_str, '%Y').date()
    except:
        return None