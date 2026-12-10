# E12 K3の算術ミラー対称性と整不変式

2026-12-11 / v0.1

最初に [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md) を読む。

- [主原稿](papers/e12-arithmetic.tex)：日本語の研究覚書。完全な不変式の証明、既知HMSの適用、未証明の比較を収録。
- [研究ノート](01_research_notes.md)：着手方法、障害、資料の参照先。
- PDF：LuaLaTeXで build/e12-arithmetic.pdf を再生成する。生成物はGitで追跡しない。
- 厳密検算：python scripts/verify_e12_invariants.py（SymPy 1.14.0で確認）、python scripts/verify_e12_triangulation.py（標準ライブラリのみ）。
- 組版：LuaLaTeX・LuaTeX-ja・latexmkを用い、ルートで latexmk。出力は build/、SyncTeX有効。VS Code UIは未検証。

正本は本リポジトリのmain。新規性未確認の研究草稿であり、整保型形式環との比較と全生成元・全関係式の決定は未完成である。現行資料だけから研究を再開できる構成を維持する。

## 検証状態

本文の有限生成性と重み20の整格子の証明を論理点検し、二つの検算コードを実行して成功した。形式証明器は使用していない。LuaLaTeXで7ページのPDFを組版し、全ページの表示、参照と数式の欠落がないことを確認した。全生成元・関係式の探索、整周期写像の比較、整数上の全族HMSは未完成。VS Codeからの実行は未確認。

この実行環境ではTeX Liveの隔離した設定とLuaLaTeXのformat・フォントmapを用いて組版した。利用者側ではLuaTeX-ja・mathrsfsを含む通常のTeX Liveとlatexmkを用意すればよい。実行環境固有のキャッシュ・format・組版中間物は収録していない。

