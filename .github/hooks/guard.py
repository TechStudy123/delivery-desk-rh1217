"""エージェントが道具を使う直前に呼ばれる、検査のプログラム"""
import json
import sys

# 止める言葉の一覧
STOP = ["git push", ".env"]


def deny(reason):
    """「止める」という答えを、理由をつけて返す"""
    print(json.dumps({"permissionDecision": "deny", "permissionDecisionReason": reason}))
    sys.exit(0)


# エージェントがしようとしていること（道具の名前と、その中身）
request = sys.stdin.buffer.read().decode("utf-8", "replace")

for word in STOP:
    if word in request:
        deny("チームの決まりで止めました")
