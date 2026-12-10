# E12 K3の算術ミラー対称性と整不変式

2026-12-11 / v0.2

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 現在の内容

[主原稿](papers/e12-arithmetic.tex) は日本語の公開研究草稿で、LuaLaTeXで13頁。完全な整保型形式環の分類や整周期比較を得たとはしていない。今回の初等的な結果の網羅的先行性は未確認。

| 結果 | 状態・所在 |
| --- | --- |
| 複素保型環・算術HMSの適用範囲 | 既知結果と留保を整理、§1–4 |
| B=Z[1/6]のWeierstrass不変式R、S7有限表示、正規・平坦、Q(R)_20=B/(49) | 証明と厳密恒等式検算、§5–6 |
| 整slice、標数7の有限正規化、導手J12、普遍的同相、穿孔coneの非正規性 | 証明と恒等式検算、§7 |
| 全生成元・関係式への有限停止7飽和算法 | 終了の証明あり、全実行は未完、§8 |
| p=2,3,7のHasse係数と非持上げ | weighted ProjのH²(O)に対する証明、K3解釈は仮定付き、§9 |
| 整周期写像と垂直DVR比較 | 既知定理と比較基準、適用条件は未証明、§10 |

詳細な着手方法・障害・文献比較は [研究ノート](01_research_notes.md) を読む。非正規性の主張はgraded coneと商stackについてであり、coarse Projや標準的整保型環との不一致を結論しない。

## 再現

Python 3とSymPy 1.14.0で次を確認した。三角形細分のコードは標準ライブラリのみを使う。

```bash
python scripts/verify_e12_invariants.py
python scripts/verify_e12_integral_charts.py
python scripts/verify_e12_hasse.py
python scripts/verify_e12_triangulation.py
```

4本とも実行成功。本文の論証、厳密な恒等式検算、形式証明器での検証は別であり、形式証明器は使用していない。

LuaLaTeX・LuaTeX-ja・mathrsfs・latexmkを用意し、ルートで次を実行する。

```bash
latexmk
```

PDFとSyncTeXは `build/` に出力する。VS Code LaTeX Workshop用の設定を収録し、レシピ相当のLuaLaTeX組版を確認したが、VS Code UIは未操作。生成PDF・組版中間物・キャッシュはGitで追跡しない。この実行環境で使用したTeX format・font map等の隔離設定は収録せず、通常のTeX Liveで再生成する。
