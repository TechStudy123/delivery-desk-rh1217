"""送料を計算する"""


def shipping_fee(weight):
    """重さ（kg）から、送料（円）を返す"""
    if weight <= 0:
        raise ValueError(f"重さが正しくありません: {weight}")
    if weight <= 2:
        return 600
    if weight <= 5:
        return 900
    return 1400


def fee_with_tax(weight):
    """重さ（kg）から、税込みの送料（円）を返す"""
    return shipping_fee(weight) * 1.1
