# E12 K3の算術ミラー対称性と整保型形式環

2026-12-11 / v0.5

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 現在の内容

[主原稿](papers/e12-arithmetic.tex) は日本語の公開研究草稿。B=Z[1/6]上で、full Γ=O⁺(2U⊥E8(-1))の自明characterの幾何学的整保型形式環をWeierstrass不変式環R=S^Gaと同定した。D≠0上の格子標識付きK3・十次元整周期開埋込みと、全垂直付値の比較による。新しい論証を独立点検し、関連する代数恒等式を厳密検算した。形式証明器と網羅的新規性調査は未実施。

| 結果 | 状態・所在 |
| --- | --- |
| 自明characterの整保型環 Mgeom(B)=R | Hodge作用・群・levelを指定した証明、§4,11。標数2,3とdet-characterは未完 |
| 格子標識付きK3への開埋込みと十次元整周期 | D≠0、全p≥5。MP/HMP等の既知結果と新しい復元・付値の論証、§11 |
| Rの有限生成・正規・平坦、Q(R)_20=B/(49) | 証明と厳密検算、§5–6。Rは非Cohen–Macaulay、§7 |
| C/Aの被約支持Z=Spec F7[P196,Disc(g)252] | 二次元・余次元9。wild平面→Zは次数49のFrobenius、§7 |
| C/AはT0上有限、階数≥3、一様conductor pbar^6 | C7コホモロジー・次数六cocycleによる証明、§7。全加群表示は未決定 |
| K0,K1,K2の完全な飽和核とA3の49生成元 | K2は46式。49は最小生成元数ではない、§8 |
| 二つのsliceで第七段階に到達、Rは両局所環の交叉 | 全段階n≤7の像の分数体も決定。大域的A7=Rは未証明、§8 |
| WのHodge環R、特殊ファイバー環C、全H¹=C/A | 7H^i(W,λ^k)=0（1≤i≤7、全k）、§10 |
| 全域W→DMでλ^mが引戻しなら385がmを割る | 標数5,7,11の安定化群から証明。開部分での環比較と両立、§10 |
| 算術HMSと標数2,3,7のHasse係数 | 既知定理の適用範囲と留保を明記、§1–3,9 |

全生成元・関係式、determinant characterを含む整表示、標数2,3、全整数族HMS、coarse Proj正規性は未完成。H30²=1240の格子類は既知のE10 Weylベクトルであり、その新規性を主張しない。詳細な着手方法と有限範囲の計算的観察は [研究ノート](01_research_notes.md)。

## 再現

Python 3とSymPy 1.14.0を用いる。v0.5では七段階slice・正規化差の二つのコードを追加し、偏極コードをH_nへ一般化した。いずれも今回厳密演算で実行成功。既存の検証結果も保持する。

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
python scripts/verify_e12_saturation_slices.py
python scripts/verify_e12_module_structure.py
```

sliceコードは係数の7進予算と二つのchartの全recentring恒等式を検算する。正規化差のコードは線形slice、双対数の変形、三つのC7-cocycleと非境界汎関数、monic norm因子を検算する。幾何・群の降下・全次数のコホモロジーの証明を有限計算で代用してはいない。

標準ライブラリだけによる有限体のcoaction線形代数は重み140まで実行済み。

```bash
python scripts/explore_e12_modular_dimensions.py 140
```

この範囲でdim(C/A)_w=1となるのはw=6,34,38だけだった。全Hilbert級数やcoarse Projの正規性を意味しない。実装の適用範囲は重み294未満。

LuaLaTeX・LuaTeX-ja・mathrsfs・latexmkを用意し、ルートで次を実行する。

```bash
latexmk
```

PDFとSyncTeXは build/ に出力する。v0.5はLuaLaTeXで46頁に組版し、相互参照・文献参照と全頁表示を確認済み。未定義参照・文字欠落・Overfull/Underfull・font警告はない。VS Code LaTeX Workshopの設定とレシピ相当の組版を用い、VS Code UIは未操作。PDF・中間物・キャッシュはGit追跡しない。この実行環境の隔離したTeX format・font map設定は収録せず、通常のTeX Liveで再生成する。
