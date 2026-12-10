# E12 K3の算術ミラー対称性と整Hodge環

2026-12-11 / v0.3

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 現在の内容

[主原稿](papers/e12-arithmetic.tex) は日本語の公開研究草稿で、LuaLaTeXで22頁。B=Z[1/6]上のRDP WeierstrassスタックのHodge環を不変式環Rと同定し、標数7での基底変換の失敗を具体化する。整Shimura模型の保型環との比較と全生成元・関係式の決定は未完成。今回の初等的結果の網羅的先行性は未確認。

| 結果 | 状態・所在 |
| --- | --- |
| 複素保型環・算術HMSの適用範囲 | 既知結果と留保を整理、§1–4 |
| Rの有限生成性・正規性・平坦性、Q(R)_20=B/(49) | 証明と厳密検算、§5–6 |
| 標数7の有限正規化C、導手、H34の横断的厚み、C≠(R/7)[b6] | 証明と明示的持上げの検算、§7 |
| 有限停止7飽和算法と最初の二つの核K0,K1 | 完全な核と商を計算、A1に15元・A2に20元の表示。A2≠Rも証明、§8 |
| 標数2・3・7のHasse係数 | weighted ProjのH²(O)上の証明、§9 |
| K3 locusの補集合は余次元9、Hodge環Rと特殊ファイバーHodge環C | RDP Weierstrassスタック上で証明、§10 |
| H¹(W,λᵏ)=B/(7)（k=6,34,38）、ordinaryなtame DM chart、α7作用の解消への非持上げ、全域Hodge保存DM射の障害 | 論証を点検、§10 |
| 整周期写像と垂直DVR比較 | 既知入力と比較基準。全体への適用は未証明、§11 |

詳細な障害・着手方法・計算的観察は [研究ノート](01_research_notes.md)。Weierstrassスタックと滑らかなK3のモジュライを区別する。A1・A2の生成元数は中間環の明示生成系の大きさで、Rの最小生成元数ではない。coarse Projの正規性は未決定。

## 再現

Python 3とSymPy 1.14.0で、次の8本を実行して確認した。

```bash
python scripts/verify_e12_invariants.py
python scripts/verify_e12_integral_charts.py
python scripts/verify_e12_hasse.py
python scripts/verify_e12_triangulation.py
python scripts/verify_e12_saturation.py
python scripts/verify_e12_normalization_classes.py
python scripts/verify_e12_k3_geometry.py
python scripts/verify_e12_hodge_34_38.py
```

二つの単項式核は、本文の標準形による証明に加え、独立の消去計算で比較する。Hodge環・コホモロジー・K3性の証明全体を有限計算で代用してはいない。形式証明器は未使用。

標準ライブラリだけによる有限体のcoaction線形代数も重み140まで実行した。

```bash
python scripts/explore_e12_modular_dimensions.py 140
```

この範囲でdim(C/A)_w=1となるのはw=6,34,38だけだった。全Hilbert級数やcoarse Projの正規性を意味しない。実装の適用範囲は重み294未満。

LuaLaTeX・LuaTeX-ja・mathrsfs・latexmkを用意し、ルートで次を実行する。

```bash
latexmk
```

PDFとSyncTeXは build/ に出力する。22頁すべての表示と参照・引用を確認済み。VS Code LaTeX Workshop用設定とレシピ相当の組版を確認したが、VS Code UIは未操作。生成PDF・中間物・キャッシュはGit追跡しない。この実行環境の隔離したTeX format・font map設定は収録せず、通常のTeX Liveで再生成する。
