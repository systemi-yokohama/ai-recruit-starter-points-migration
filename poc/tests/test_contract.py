"""公開セルフチェック（基本ケース）。`pytest` で実行。隠しテストは別途・非開示。
これが全部通っても満点ではありません（並行性・冪等の深いケースは隠しテストで見ます）。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from points import Points


def test_apply_and_balance():
    p = Points(); assert p.apply("M1", "T1", "earn", 100) == "applied"; assert p.balance("M1") == 100

def test_duplicate_txn():
    p = Points(); p.apply("M1", "T1", "earn", 100)
    assert p.apply("M1", "T1", "earn", 100) == "duplicate"; assert p.balance("M1") == 100

def test_spend():
    p = Points(); p.apply("M1", "T1", "earn", 100)
    assert p.apply("M1", "T2", "spend", 30) == "applied"; assert p.balance("M1") == 70

def test_spend_insufficient_rejected():
    p = Points(); p.apply("M1", "T1", "earn", 50)
    assert p.apply("M1", "T2", "spend", 80) == "rejected"; assert p.balance("M1") == 50

def test_invalid_rejected():
    p = Points()
    assert p.apply("M1", "T1", "earn", 0) == "rejected"
    assert p.apply("M1", "T2", "gift", 10) == "rejected"

def test_backfill_idempotent():
    p = Points(); t = [{"txn_id": "T1", "kind": "earn", "amount": 100}, {"txn_id": "T2", "kind": "spend", "amount": 40}]
    r1 = p.backfill("M1", t); assert r1["applied"] == 2
    r2 = p.backfill("M1", t); assert r2["applied"] == 0 and r2["skipped"] == 2; assert p.balance("M1") == 60

def test_reconcile():
    p = Points(); p.apply("M1", "T1", "earn", 100)
    r = p.reconcile("M1", 90); assert r["new_balance"] == 100 and r["drift"] == 10 and r["match"] is False


if __name__ == "__main__":
    for n, f in sorted(globals().items()):
        if n.startswith("test_") and callable(f):
            f(); print("ok", n)
    print("基本セルフチェック完了")
