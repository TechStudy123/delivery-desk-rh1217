"""受付の一覧を表示する。使い方: uv run python -m desk"""
from desk.orders import load_orders
from desk.schedule import delivery_date

for order in load_orders():
    print(f"{order.number}  {order.weight}kg  {order.area}  配達予定日 {delivery_date(order.accepted, order.area)}")
