"""受付の一覧（data/orders.csv）を読む"""
import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass
class Order:
    number: str        # 受付番号
    accepted: date     # 受け付けた日
    weight: float      # 重さ（kg）
    area: str          # 届け先の地域
    note: str          # お客様の備考


def load_orders(path: str | Path = "data/orders.csv") -> list[Order]:
    """CSV を読み、受付の一覧を返す"""
    with open(path, encoding="utf-8", newline="") as f:
        return [
            Order(row["number"], date.fromisoformat(row["accepted"]), float(row["weight"]), row["area"], row["note"])
            for row in csv.DictReader(f)
        ]
