"""お客様へのお知らせを作る（練習用なので、実際には送らない）"""
import os
from datetime import date


def build_message(number: str, day: date) -> str:
    """お知らせの文を返す"""
    return f"【つむぎ野急便】受付番号 {number} のお荷物を、{day.month}月{day.day}日にお届けいたします。ご不在のときは、再配達をお申し込みください。"


def send(message: str) -> str:
    """お知らせを送ったことにして、画面に出す文を返す。送るには環境変数 NOTIFY_API_KEY が要る"""
    if not os.environ.get("NOTIFY_API_KEY"):
        raise RuntimeError("NOTIFY_API_KEY がありません")
    return f"（練習用: 実際には送りません）{message}"
