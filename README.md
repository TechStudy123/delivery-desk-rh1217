# delivery-desk

架空の運送会社の、配送の受付のプログラムです。練習のために作った、小さなプログラムです。

| ファイル | すること |
|---|---|
| `desk/orders.py` | 受付の一覧（`data/orders.csv`）を読む |
| `desk/schedule.py` | 配達予定日を決める |
| `desk/fee.py` | 送料を計算する |
| `desk/notify.py` | お客様へのお知らせの文を作る（実際には送らない） |

## 動かし方

```
uv sync
uv run python -m desk
uv run pytest
```

## 送料の決まり（料金表）

| 重さ | 送料 |
|---|---|
| 2kg まで（ちょうど 2kg を含む） | 600円 |
| 5kg まで（ちょうど 5kg を含む） | 900円 |
| それより重い | 1,400円 |

重さが 0kg 以下のときは、エラーにします。
