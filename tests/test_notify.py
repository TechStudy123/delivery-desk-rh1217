from datetime import date

import pytest

from desk.notify import build_message, send


def test_お知らせの文に日付が入る():
    assert build_message("A-001", date(2027, 3, 2)) == "【つむぎ野急便】受付番号 A-001 のお荷物を、3月2日にお届けいたします。ご不在のときは、再配達をお申し込みください。"


def test_キーが無いときは送らない(monkeypatch):
    monkeypatch.delenv("NOTIFY_API_KEY", raising=False)
    with pytest.raises(RuntimeError):
        send("テスト")
