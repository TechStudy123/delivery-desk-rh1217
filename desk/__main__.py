"""受付の一覧を表示する。使い方: uv run python -m desk"""
from desk.fee import shipping_fee
from desk.orders import load_orders
from desk.schedule import delivery_date

for order in load_orders():
    print(f"{order.number}  {order.weight}kg  {order.area}  送料 {shipping_fee(order.weight)}円  配達予定日 {delivery_date(order.accepted, order.area)}")
