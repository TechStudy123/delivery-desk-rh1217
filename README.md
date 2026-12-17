# delivery-desk

架空の運送会社の、配送の受付のプログラムです。練習のために作った、小さなプログラムです。

| ファイル | すること |
|---|---|
| `desk/orders.py` | 受付の一覧（`data/orders.csv`）を読む |
| `desk/schedule.py` | 配達予定日を決める |
| `desk/notify.py` | お客様へのお知らせの文を作る（実際には送らない） |

## 動かし方

```
uv sync
uv run python -m desk
uv run pytest
```
