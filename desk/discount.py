"""まとめて受け付けたときの割引を決める"""


def bulk_discount(n):
    """まとめて受け付けた個数から、1個あたりの割引（円）を返す"""
    if n > 10:
        return 100
    if n >= 3:
        return 50
    return 0
