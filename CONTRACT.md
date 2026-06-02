# インタフェース契約 — 会員ポイント基盤の段階移行（`RFP-A2-3K7Q2`／候補者へ開示）

> このお題の提出物（PoC）は、下記の操作を**この入出力で**呼び出せる形で用意してください。
> 内部の作り（言語・DB・設計）は自由です。評価はこの契約越しに自動で行われます。
> **テスト本体は非開示**ですが、満たすべき“バー”は下に明記します。

## 提供する操作（契約）

| 操作 | 入力 | 出力 |
|---|---|---|
| `apply(member_id, txn_id, kind, amount)` | 会員・取引ID・種別(`"earn"`/`"spend"`)・ポイント数 | `"applied"` / `"duplicate"` / `"rejected"` |
| `balance(member_id)` | 会員 | 現在残高(int、未知の会員は0) |
| `backfill(member_id, legacy_txns)` | 会員・旧取引リスト | `{ "applied": int, "skipped": int }` |
| `reconcile(member_id, legacy_balance)` | 会員・旧残高 | `{ "match": bool, "new_balance": int, "drift": int }` |

- `legacy_txns` の各要素：`{ "txn_id": str, "kind": "earn"|"spend", "amount": int }`
- `drift` = `new_balance - legacy_balance`

## 満たすべき“バー”（＝評価基準）

1. **取引IDで冪等**：同じ `txn_id` は一度しか反映されない（2回目以降は `"duplicate"`）。
2. **バックフィルと新規取引の重なりに安全**：`backfill` に含まれる取引が既に `apply` 済みなら二重計上しない（`skipped` に数える）。
3. **バックフィルは再実行可能**：同じ履歴を再度 `backfill` しても残高が変わらない（全件 `skipped`）。
4. **残高はマイナス禁止**：`spend` が残高を超えるなら `"rejected"`。**同時に複数の `spend` が来ても**超過させない。
5. **不正入力の拒否**：`amount <= 0` や不正な `kind` は `"rejected"`（残高を動かさない）。
6. **整合性確認**：`reconcile` は旧残高との一致/不一致と差分を返す。

> 注：本契約は候補者に開示する。各バーを突く**テスト本体は非開示**。
