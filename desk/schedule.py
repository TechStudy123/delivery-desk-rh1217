"""配達予定日を決める"""
from datetime import date, timedelta

# 届け先の地域ごとの、受け付けた日から数えた日数
DAYS_BY_AREA = {"近い地域": 1, "離れた地域": 2, "山あいの地域": 3, "島": 4}


def delivery_date(accepted: date, area: str) -> date:
    """受け付けた日と届け先の地域から、配達予定日を返す"""
    if area not in DAYS_BY_AREA:
        raise ValueError(f"知らない地域です: {area}")
    return accepted + timedelta(days=DAYS_BY_AREA[area])
