# E12 K3の算術ミラー対称性と整Hodge環

2026-12-11 / v0.4

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 現在の内容

[主原稿](papers/e12-arithmetic.tex) は日本語の公開研究草稿で、LuaLaTeXで33頁。B=Z[1/6]上のRDP Weierstrassスタックの整Hodge環R、その標数7の正規化C、wildな基底変換障害を研究する。D≠0上では同時解消・豊富偏極・整周期写像への具体的入力を構成済み。十次元整Shimura模型の保型環との一致、全生成元・関係式、全整数族HMSは未完成。網羅的新規性確認は未了。

| 結果 | 状態・所在 |
| --- | --- |
| 複素保型環、算術HMSの適用範囲 | 既知結果と留保、§1–4 |
| Rの有限生成・正規・平坦、次数7の一根被覆、Q(R)_20=B/(49) | 証明と厳密検算、§5–6 |
| C/Aの支持Zは二次元、余次元9。Z一般点でdepth A=1、depth R=2 | 証明。Rは非Cohen–Macaulay、§7 |
| C/AはF7[P196,Disc(g)252]上有限、二つの自由方向。H34の厚みとC≠A[b6] | 証明、§7。全加群表示・Hilbert分子は未決定 |
| 三つの飽和核K0,K1,K2を全計算 | K2は46式。A3に49元の生成系、A3≠R。最小性は未主張、§8 |
| 標数2・3・7のHasse係数 | weighted ProjのH²(O)上の証明、§9 |
| WのHodge環R、特殊ファイバー環C、7H^i(W,λ^k)=0（1≤i≤7、全k） | 一根被覆とトレースで証明、§10。全H¹=C/A |
| 全域W→DMでλ^mが引戻しなら385がmを割る | 標数5,7,11の安定化群から証明、§10 |
| D≠0上の同変同時解消、原始豊富H²=1240、smooth DMなW_D | 明示的証明。wild Z/7点では非tame、§11 |
| 整周期写像への適用、追加格子rank9・disc1240 | MPの既知定理を適用。十次元special cycleとL-Shimura模型の照合は未完、§11 |

平方1240の格子類は既知のE10 Weylベクトルである（Shimada §3.1）。本稿では楕円曲面上の豊富性を直接示して用いる。中間環の15・20・49元を最終環Rの最小生成元数と解釈しない。coarse Projの正規性も未決定。詳細な着手方法と計算的観察は [研究ノート](01_research_notes.md)。

## 再現

Python 3とSymPy 1.14.0を用いる。既存8本の検証に加え、新しい4本を実行して確認した。

```bash
python scripts/verify_e12_invariants.py
python scripts/verify_e12_integral_charts.py
python scripts/verify_e12_hasse.py
python scripts/verify_e12_triangulation.py
python scripts/verify_e12_saturation.py
python scripts/verify_e12_normalization_classes.py
python scripts/verify_e12_k3_geometry.py
python scripts/verify_e12_hodge_34_38.py
python scripts/verify_e12_root_atlas.py
python scripts/verify_e12_saturation_third.py
python scripts/verify_e12_boundary_charts.py
python scripts/verify_e12_polarization.py
```

第三段階のコードは既存の飽和コードを読み込み、座標変更、完全な単項式核との独立の消去比較、46個の商、49可除性、新しい二つの還元を検算する。幾何・支持・深さ・全次数のコホモロジーの証明を有限計算で代用してはいない。形式証明器は未使用。

標準ライブラリだけによる有限体のcoaction線形代数も重み140まで実行済み。

```bash
python scripts/explore_e12_modular_dimensions.py 140
```

この範囲でdim(C/A)_w=1となるのはw=6,34,38だけだった。全Hilbert級数やcoarse Projの正規性を意味しない。実装の適用範囲は重み294未満。

LuaLaTeX・LuaTeX-ja・mathrsfs・latexmkを用意し、ルートで次を実行する。

```bash
latexmk
```

PDFとSyncTeXは build/ に出力する。v0.4はLuaLaTeXで33頁に組版し、相互参照・文献参照と全頁表示を確認済み。未定義参照・文字欠落・Overfull/Underfull警告はない。VS Code LaTeX Workshop用設定とレシピ相当の組版は確認済みだが、VS Code UIは未操作。PDF・中間物・キャッシュはGit追跡しない。この実行環境の隔離したTeX format・font map設定は収録せず、通常のTeX Liveで再生成する。
