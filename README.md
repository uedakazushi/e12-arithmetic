# E12 K3の算術ミラー対称性と整保型形式環

2026-12-11 / v0.6

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 現在の内容

[主原稿](papers/e12-arithmetic.tex) は日本語の公開研究草稿。B=Z[1/6]上で、full Γ=O⁺(2U⊥E8(-1))の幾何学的整保型形式環を、自明characterではR=S^Ga、両characterではR[s252]/(s252²+3Δ504)と同定した。Δ504はDisc(4f³+27g²)/Res(f,g)³そのものであり、係数−3は有理K3点のGalois作用で決まる。さらに正規化差の一般階数3と判別式上の局所自由基底を証明し、A7≠Rとなる重み90の明示的反例を得た。論証と有限格子算法を独立点検し、三つの追加コードを厳密実行した。形式証明器と網羅的新規性調査は未実施。

| 結果 | 状態・所在 |
| --- | --- |
| 両characterの整保型環 R[s252]/(s252²+3Δ504) | determinant直線・平方自明化・原始性を指定した証明、§4,11。標数2,3は未完 |
| 格子標識付きK3への開埋込みと十次元整周期 | D≠0、全p≥5。MP/HMP等の既知結果と新しい復元・付値の論証、§11 |
| Rの有限生成・正規・平坦、Q(R)_20=B/(49) | 証明と厳密検算、§5–6。Rは非Cohen–Macaulay、§7 |
| C/Aの被約支持Z=Spec F7[P196,Disc(g)252] | 二次元・余次元9。wild平面→Zは次数49のFrobenius、§7 |
| C/Aの一般階数3、Δg≠0上の自由基底と大域分解 | 自由三方向と有限個のT0/(Δg^n)(−d)に分解。残余ブロックは未決定、§7 |
| K0,K1,K2の完全な飽和核とA3の49生成元 | K2は46式。49は最小生成元数ではない、§8 |
| 二つのsliceで第七段階に到達するが、大域的A7≠R | H90=Σ(ri−rj)³(ri−rk)¹²はA8\A7。pure-gの重み90までを完全計算、§8 |
| Q(R^g)_90=B/(49)⊕(B/7)² | H90の位数49。全Q(R)_90の直和因子、厳密格子計算による証明、§8 |
| Δg≠0上の四次Veroneseとcoarse Projの正規性 | 全域で残るcoarse Projの候補はwild像の一点[P:Δg]=[1:0]、§7 |
| WのHodge環R、特殊ファイバー環C、全H¹=C/A | 7H^i(W,λ^k)=0（1≤i≤7、全k）、§10 |
| 全域W→DMでλ^mが引戻しなら385がmを割る | 標数5,7,11の安定化群から証明。開部分での環比較と両立、§10 |
| 算術HMSと標数2,3,7のHasse係数 | 既知定理の適用範囲と留保を明記、§1–3,9 |

全生成元・関係式、A8以後の停止段数、残余加群の指数・重み、標数2,3、全整数族HMS、全域のcoarse Proj正規性は未完成。pure-g部分は既存のA6根格子のWeyl不変式環・PGL7のadjoint quotientに等しく、VistoliのBPGL7のChow環へsplit injectionを持つ。中心化・分母消去と平方1240のE10 Weylベクトルを新規とはしない。詳細は [研究ノート](01_research_notes.md)。

## 再現

Python 3とSymPy 1.14.0を用いる。v0.6では下の末尾の三つのコードを追加し、全て厳密演算で実行成功。既存の検証結果も保持する。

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
python scripts/verify_e12_determinant.py
python scripts/verify_e12_discriminant_module.py
python scripts/verify_e12_eighth_stage.py
```

determinantコードは判別式の符号・原始性・有理特殊化・wild像の式を検算する。discriminant moduleコードは根の差、補間式の作用、transfer係数、Koszulの次数を検算する。eighth stageコードは標準ライブラリだけで全てのpure-g次数≤15を積で閉じながら計算し、A7の非所属と非分解元商を約2秒で検証する。証明ではこの有限範囲が算法の正確な制限であることを示している。幾何・Galois作用・全次数のコホモロジーの論証を有限計算で代用してはいない。

標準ライブラリだけによる有限体のcoaction線形代数は重み140まで実行済み。

```bash
python scripts/explore_e12_modular_dimensions.py 140
```

この範囲でdim(C/A)_w=1となるのはw=6,34,38だけだった。全Hilbert級数やcoarse Projの正規性を意味しない。実装の適用範囲は重み294未満。

LuaLaTeX・LuaTeX-ja・mathrsfs・latexmkを用意し、ルートで次を実行する。

```bash
latexmk
```

PDFとSyncTeXは build/ に出力する。v0.6はLuaLaTeXで56頁に組版し、相互参照・文献参照、全56頁の概観と新設節の主要頁の拡大表示を確認済み。未定義参照・文字欠落・Overfull/Underfull・font警告はない。VS Code LaTeX Workshopの設定とレシピ相当の組版を用い、VS Code UIは未操作。PDF・中間物・キャッシュはGit追跡しない。この実行環境の隔離したTeX format・font map設定は収録せず、通常のTeX Liveで再生成する。
