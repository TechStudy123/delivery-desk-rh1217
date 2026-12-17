from datetime import date

import pytest

from desk.notify import build_message, send


def test_お知らせの文に日付が入る():
    assert build_message("A-001", date(2027, 3, 2)) == "受付番号 A-001 のお荷物は、3月2日にお届けの予定です。"


def test_キーが無いときは送らない(monkeypatch):
    monkeypatch.delenv("NOTIFY_API_KEY", raising=False)
    with pytest.raises(RuntimeError):
        send("テスト")
