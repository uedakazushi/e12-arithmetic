# E12 K3の算術ミラー対称性と整保型形式環

2026-12-11 / v0.10

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 現在の内容

[主原稿](papers/e12-arithmetic.tex) は日本語の公開研究草稿。B=Z[1/6]上で、full Γ=O⁺(2U⊥E8(-1))の幾何学的整保型形式環は、自明characterでR=S^Ga、両characterでR[s252]/(s252²+3Δ504)となる。全混合環の生成を有限なtrace源と一回の標数7の核計算へ帰着し、全生成重みと飽和停止段階の具体的な上界を得た。pure-gには1013個の明示的生成候補があり、二係数平面への像は7元15関係で完全に表示した。全環の生成元数は156以上で、重み330以上の斉次生成元が必要となる。正規化差は全重みでf次数48まで、transfer商の乗法と関係はf次数6まで決定した。巨大な全核の実計算、最小生成系・関係式リスト、全整数族HMSは未完成。

| 結果 | 状態・所在 |
| --- | --- |
| 両characterの整環 R[s252]/(s252²+3Δ504) | Δ504=Disc(4f³+27g²)/Res(f,g)³、実際のdeterminant直線・平方自明化・全p≥5の原始性を指定した証明、§4,11 |
| 格子標識付きK3への開埋込みと十次元整周期 | D≠0、全p≥5。MP/HMP等と標識の復元・Hodge束・付値の論証、§11 |
| Rは有限生成・正規・平坦・非Cohen–Macaulay | R[1/7]は十一変数多項式環。Q(R)_20=B/(49)、Q(R^g)_36=B⊕B/(343)、§5–8 |
| 正規化差M=C/(R/7)の一般階数3と大域分解 | T0=F7[P196,Δg252]上の自由三方向と有限個のT0/(Δg^n)(−d)。残余はf次数49以上で、全リストは未決定、§7 |
| Mの低f次数を全重みで決定 | m=7q+r<49ではM^[m]=P^q M^[r]。r=0,1,2は既知自由方向、r=3–6は零。七次Cartan核と整偏極による構造証明、§7 |
| transfer商の判別式上の完全表示 | T[Δg⁻¹]=T0[Δg⁻¹][α,ι]/(α²,αι,ι²)、α=a4、ι=I32。Δgを零としたm≤6はα7不変式との評価により15元・3本の正f次数関係で表示（f>6は切捨て）。Δgの作用も決定、§7–8 |
| pure-gの全有限生成系 | 一根固定環の1008元自由基底から1013個の明示候補、最大根次数75・重み450。消去入力を指定、関係基底は未計算、§8 |
| pure-gの停止段数は10以上75以下 | H90∈A8\\A7、H108∈A9\\A8、H144∈A10\\A9が下界を与え、全生成族の分母評価が上界を与える、§8 |
| 全混合環の一回飽和と有限表示への帰着 | 197589候補のtrace源A_trについて7R⊂A_tr、R=(A_tr∩7E)/7。標数7の核の全生成関係を一度7で割れば全Rを生成する、§8 |
| 全混合環の生成重み・飽和停止上界 | 下記のDについて重み776D以下で生成、A_(120D)=R。理論的な上界であり巨大な消去計算は未実行、§8 |
| 判別式上の追加生成元はa4,I32 | 多重対称式像A_msは非全射だが、R[Δg⁻¹]=A_ms[Δg⁻¹][a4,I32]。小さいtrace源との差R/A_trはV(7,Δg)に支持される、§8 |
| Rの生成元数≥156、両character環では≥157、pure-gでは≥53 | 完全な有限窓・wild像・六つのpure-g高重み方向・七つの混合transfer方向から証明。最小性は未決定、§7–8 |
| 二係数平面の完全表示と必須の高重み生成元 | 像はF7[a⁶,…,a¹¹,D]、D=3a⁶b²−b⁷。7元15関係・正規化・導手を決定。重み180,210,240,270,300,330の非分解方向が必要、§8 |
| 六つの純冪を用いる箱の最適性 | 軸への全像から先頭冪(2,2,2,3,6,7)が成分ごとに最小。この方法では箱1008個・最大根次数75が下界。1013候補の最小性とは別、§8 |
| 一根被覆・conductor・高次コホモロジー | 全H¹=M、7H^i=0（1≤i≤7）、一様conductorと全Wの385指標障害を保持、§7,10 |
| 算術HMSと標数2,3 | 標数7の境界μ7商と局所McKay比較を明記。局所比較の大域貼合・全射性・族上の適合、全整数族の全圏比較は未完、§1–3,9 |

全混合環の上界で用いる数は

\[
N=197589,\qquad D=2\cdot9112^{\,2^{N+10}}.
\]

trace源の候補の重み776は全Rの生成重み上界ではない。全Rの上界776Dには、源の標数7の関係を持ち上げて7で割る追加生成元も含む。この上界はDubéの消去次数評価によるもので、実用的な計算量を意味しない。

pure-gは既存のA6根格子のWeyl不変式・PGL7 adjoint quotient・BPU7のtorsion-freeコホモロジーに対応する。中心化、分母消去、多重対称式・tilting加群・消去次数の既知定理を新しい一般原理とはしない。具体的な整環比較・生成族・計算の網羅的新規性確認は未完。詳細は [研究ノート](01_research_notes.md)。

## 再現

現行版では `python scripts/verify_e12_f9.py` により、全0≤m<49の整偏極係数、49次の境界、低次数characterとnormの重みを検算した。全重みの正規化差の決定は主稿の構造証明による。


Python 3とSymPy 1.14.0を用いる。格子算法の共通実装は `scripts/e12_lattice.py`。pure-gと混合環は同じ厳密な算術実装を使う。H90の検証は saturation_windows に含まれる。

現行の構造証明を支える有限恒等式と上界の検算は次による。

```bash
python scripts/verify_e12_trace_parameters.py
python scripts/verify_e12_mixed_source.py
python scripts/verify_e12_tilting.py
python scripts/verify_e12_pure_g_plane.py
python scripts/verify_e12_f7.py
python scripts/verify_e12_transfer_low_degree.py
```

v0.9では後半3本を実行し、二係数平面の特性多項式・Newton trace・15関係の全105組のS-pair、七次・八次Cartan核の全Gram blockとtilting character、transfer商の低次数核・生成・全関係・整代表を厳密演算で確認した。最大Gram blockは32次である。先頭3本の既存検算は、pure-gの完全な先頭項・符号・1008元の箱と1013候補、混合源の197568元の箱・197589候補・補助次数120・重み776・通常次数134、tilting characterとm3–6のHilbert多項式を支える。全生成の完全性、評価同型と全重みでの欠損の主張は本文の証明による。197589候補の全展開、標数7の全核、Dubé上界までの行列・全関係式の消去は実行していない。

既存の証明・有限窓・明示式の検証資産も保持する。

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
python scripts/verify_e12_pure_g_family.py
python scripts/verify_e12_saturation_windows.py --limit 24
python scripts/verify_e12_mixed_window.py 84
python scripts/verify_e12_low_f_defect.py
```

既存の完了済み有限窓は、pure-gの根次数24（重み144）までの全格子・Smith型、混合環の重み84までの全格子・二重次数別Smith型、f次数3,4,5の理論上必要な全重みでのcoactionである。これらは厳密計算による証明資産として保持し、v0.9では再実行していない。pure-gの大窓は約16分、混合窓は約7分、低f次数は数分を要する。短い再現には `--limit 18`、mixed_window の引数 `60`、low_f_defect の `--max-f 4` が使えるが、省略した上位窓の検証にはならない。

pure_g_family はRydhの定理による独立な生成族の添字・重み・分母を検査し、各候補の厳密式を必要時に生成する。現行の小さい1013候補は trace_parameters の箱と主稿のtrace公式で指定する。いずれについても、全候補の最小化と関係基底の消去計算は行っていない。

既存の独立した有限体coaction観察は次で再現できる。

```bash
python scripts/explore_e12_modular_dimensions.py 140
```

この範囲ではdim(C/A)_w=1となるのはw=6,34,38のみ。全Hilbert級数を意味しない。実装は重み294未満に限定される。低f次数の既存有限計算は理論上界40m−36を用いていたが、現行のm3–6の消滅証明は整tilting加群を用い、大行列の追加計算に依存しない。

LuaLaTeX・LuaTeX-ja・mathrsfs・latexmkを用意し、ルートで次を実行する。

```bash
latexmk
```

PDFとSyncTeXは build/ に出力する。v0.9は日本語93頁で、latexmkとLuaLaTeXによる組版が成功した。未解決参照・未解決引用・組版警告・はみ出しはない。全93頁の縮小表示と、評価同型・整代表・Cartan核・二係数平面・生成元下界の主要頁の拡大表示を確認した。この実行環境では不足したTeX資産・formatを既存runtimeで補ったが、repo設定は変更していない。通常の完全なTeX Live環境では同梱設定で再生成できる。論証と一次文献の適用、厳密計算、組版・参照・表示確認は別々に扱う。形式証明器とVS Code UIは未使用。PDF・中間物・キャッシュはGit追跡しない。
