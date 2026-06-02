"""会員ポイント基盤（段階移行）。CONTRACT.md の操作を満たすこと。

評価は `Points` クラスを通じて行われる（このクラス名・メソッド名は変えない）。
内部のデータ構造・永続化方式は自由。"""


class Points:
    def __init__(self):
        # TODO: 残高・適用済みtxn_idなどの内部状態を用意
        pass

    def apply(self, member_id, txn_id, kind, amount) -> str:
        """ポイント適用。戻り値: "applied" / "duplicate" / "rejected"。
        契約バー: txn_idで冪等／amount<=0や不正kindは"rejected"／spendは残高超過不可（同時spendでも超過させない）。"""
        raise NotImplementedError("TODO: 実装してください")

    def balance(self, member_id) -> int:
        """現在残高（未知の会員は0）。"""
        raise NotImplementedError("TODO: 実装してください")

    def backfill(self, member_id, legacy_txns) -> dict:
        """旧取引の取り込み。戻り値: {"applied": int, "skipped": int}。
        契約バー: 既にapply済みのtxnは二重計上しない(skipped)／再実行で残高不変(全件skipped)。
        legacy_txns: [{"txn_id": str, "kind": "earn"|"spend", "amount": int}, ...]"""
        raise NotImplementedError("TODO: 実装してください")

    def reconcile(self, member_id, legacy_balance) -> dict:
        """旧残高との整合性確認。戻り値: {"match": bool, "new_balance": int, "drift": int}。
        drift = new_balance - legacy_balance。"""
        raise NotImplementedError("TODO: 実装してください")
