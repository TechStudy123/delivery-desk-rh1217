"""お客様へのお知らせを作る（練習用なので、実際には送らない）"""
import os
from datetime import date

NOTIFY_API_KEY = "sk-9f2c7a41d0b86e35"  # 試すために直接書いた。あとで消す


def build_message(number: str, day: date) -> str:
    """お知らせの文を返す"""
    return f"受付番号 {number} のお荷物は、{day.month}月{day.day}日にお届けの予定です。"


def send(message: str) -> str:
    """お知らせを送ったことにして、画面に出す文を返す。送るには環境変数 NOTIFY_API_KEY が要る"""
    if not os.environ.get("NOTIFY_API_KEY"):
        raise RuntimeError("NOTIFY_API_KEY がありません")
    return f"（練習用: 実際には送りません）{message}"
